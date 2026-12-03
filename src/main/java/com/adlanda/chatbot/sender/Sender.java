package com.adlanda.chatbot.sender;

import java.net.ConnectException;
import java.net.http.HttpConnectTimeoutException;
import java.sql.Timestamp;
import java.time.Clock;
import java.time.Duration;
import java.util.Optional;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.context.event.ApplicationReadyEvent;
import org.springframework.context.event.EventListener;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.support.TransactionTemplate;
import org.springframework.web.client.HttpClientErrorException;
import org.springframework.web.client.HttpServerErrorException;
import org.springframework.web.client.ResourceAccessException;

/**
 * Takes each answer out: it sends it through the Cloud API and records the id that Meta gave it.
 * An answer is ready, then sending, and it ends as sent, failed or uncertain.
 */
@Component
public class Sender {

    /** How many times a send that Meta did not take is tried before it is given up. */
    static final int TRIES = 5;

    private static final Logger log = LoggerFactory.getLogger(Sender.class);

    private final JdbcClient jdbc;
    private final TransactionTemplate transaction;
    private final CloudApi cloudApi;
    private final Clock clock;
    private final Duration retry;

    public Sender(JdbcClient jdbc, PlatformTransactionManager transactions, CloudApi cloudApi, Clock clock,
                  @Value("${chatbot.retry-ms:30000}") long retryMs) {
        this.jdbc = jdbc;
        this.transaction = new TransactionTemplate(transactions);
        this.cloudApi = cloudApi;
        this.clock = clock;
        this.retry = Duration.ofMillis(retryMs);
    }

    /**
     * An answer that a stop left half sent is uncertain: Meta may have taken it or not.
     * It is not sent again by itself, so that a person never gets the same answer twice.
     */
    @EventListener(ApplicationReadyEvent.class)
    public void afterAStart() {
        int left = jdbc.sql("update outgoing set state = 'uncertain', error = 'the service stopped while it was sending' where state = 'sending'")
                .update();
        if (left > 0) {
            log.warn("{} answers were being sent when the service stopped. They are marked as uncertain.", left);
        }
    }

    @Scheduled(fixedDelayString = "${chatbot.poll-ms:500}")
    public void run() {
        while (sendNext()) {
            // one answer at a time, until none is ready
        }
    }

    boolean sendNext() {
        Optional<Ready> claimed = transaction.execute(status -> {
            Optional<Ready> next = jdbc.sql("""
                            select id, phone_number_id, to_wa_id, body, attempts
                            from outgoing
                            where state = 'ready' and (next_try_at is null or next_try_at <= :now)
                            order by id limit 1 for update skip locked
                            """)
                    .param("now", Timestamp.from(clock.instant()))
                    .query((rs, row) -> new Ready(rs.getLong("id"), rs.getString("phone_number_id"),
                            rs.getString("to_wa_id"), rs.getString("body"), rs.getInt("attempts") + 1))
                    .optional();
            next.ifPresent(ready -> jdbc.sql("update outgoing set state = 'sending', attempts = :attempts where id = :id")
                    .param("attempts", ready.attempt())
                    .param("id", ready.id())
                    .update());
            return next;
        });
        if (claimed == null || claimed.isEmpty()) {
            return false;
        }
        send(claimed.get());
        return true;
    }

    private void send(Ready ready) {
        if (ready.to() == null) {
            end(ready, "failed", "Meta gave no phone number for the person");
            return;
        }
        try {
            String metaId = cloudApi.sendText(ready.phoneNumberId(), ready.to(), ready.body());
            sent(ready, metaId);
        } catch (HttpClientErrorException e) {
            // Meta refused it. Trying again would be refused again.
            end(ready, "failed", e.getStatusCode() + " " + cut(e.getResponseBodyAsString()));
        } catch (HttpServerErrorException e) {
            again(ready, e.getStatusCode() + " " + cut(e.getResponseBodyAsString()));
        } catch (ResourceAccessException e) {
            if (neverLeft(e)) {
                again(ready, "no connection: " + cut(e.getMessage()));
            } else {
                end(ready, "uncertain", "no answer from Meta: " + cut(e.getMessage()));
            }
        } catch (RuntimeException e) {
            end(ready, "uncertain", cut(e.toString()));
        }
    }

    private void sent(Ready ready, String metaId) {
        Timestamp now = Timestamp.from(clock.instant());
        transaction.executeWithoutResult(status -> {
            jdbc.sql("update outgoing set state = 'sent', meta_message_id = :metaId, sent_at = :now, error = null where id = :id")
                    .param("metaId", metaId)
                    .param("now", now)
                    .param("id", ready.id())
                    .update();
            jdbc.sql("""
                            insert into statuses (meta_message_id, status, at, received_at)
                            values (:metaId, 'accepted', :now, :now)
                            on conflict (meta_message_id, status) do nothing
                            """)
                    .param("metaId", metaId)
                    .param("now", now)
                    .update();
        });
    }

    /** Meta did not take it, so it can be sent again without the person getting it twice. */
    private void again(Ready ready, String error) {
        if (ready.attempt() >= TRIES) {
            end(ready, "failed", error);
            return;
        }
        jdbc.sql("update outgoing set state = 'ready', next_try_at = :next, error = :error where id = :id")
                .param("next", Timestamp.from(clock.instant().plus(retry.multipliedBy(ready.attempt()))))
                .param("error", error)
                .param("id", ready.id())
                .update();
    }

    private void end(Ready ready, String state, String error) {
        log.warn("The answer {} ends as {}: {}", ready.id(), state, error);
        jdbc.sql("update outgoing set state = :state, error = :error where id = :id")
                .param("state", state)
                .param("error", error)
                .param("id", ready.id())
                .update();
    }

    /** Whether the request never reached Meta: the connection itself failed. */
    private static boolean neverLeft(Throwable e) {
        for (Throwable cause = e; cause != null; cause = cause.getCause()) {
            if (cause instanceof ConnectException || cause instanceof HttpConnectTimeoutException) {
                return true;
            }
        }
        return false;
    }

    private static String cut(String text) {
        return text == null ? "" : text.length() <= 500 ? text : text.substring(0, 500);
    }

    private record Ready(long id, String phoneNumberId, String to, String body, int attempt) {
    }
}
