package com.adlanda.chatbot.handler;

import java.sql.Timestamp;
import java.time.Clock;
import java.util.Optional;

import com.adlanda.chatbot.Settings;

import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.support.TransactionTemplate;

/**
 * Takes each message that came in, in the order in which it came, and writes its answer.
 * In slice 1 the answer is fixed: one for a text, and one for anything else.
 */
@Component
public class Handler {

    /** The kind of an answer that no search and no model made (docs/adr/0010-how-an-answer-is-judged-right.md). */
    static final String KIND_FIXED = "fixed";

    private final JdbcClient jdbc;
    private final TransactionTemplate transaction;
    private final Settings settings;
    private final Clock clock;

    public Handler(JdbcClient jdbc, PlatformTransactionManager transactions, Settings settings, Clock clock) {
        this.jdbc = jdbc;
        this.transaction = new TransactionTemplate(transactions);
        this.settings = settings;
        this.clock = clock;
    }

    @Scheduled(fixedDelayString = "${chatbot.poll-ms:500}")
    public void run() {
        while (handleNext()) {
            // one message at a time, until none waits
        }
    }

    /** The answer and the mark on the message are one transaction: a restart neither loses an answer nor writes it twice. */
    boolean handleNext() {
        return Boolean.TRUE.equals(transaction.execute(status -> {
            Optional<Waiting> next = jdbc.sql("""
                            select id, phone_number_id, from_wa_id, from_user_id, type
                            from incoming where handled_at is null
                            order by id limit 1 for update skip locked
                            """)
                    .query((rs, row) -> new Waiting(rs.getLong("id"), rs.getString("phone_number_id"),
                            rs.getString("from_wa_id"), rs.getString("from_user_id"), rs.getString("type")))
                    .optional();
            if (next.isEmpty()) {
                return false;
            }
            Waiting message = next.get();
            Timestamp now = Timestamp.from(clock.instant());
            String body = "text".equals(message.type()) ? settings.fixedAnswer() : settings.notTextAnswer();
            jdbc.sql("""
                            insert into outgoing (incoming_id, phone_number_id, to_wa_id, to_user_id, body, kind, state, created_at)
                            values (:incomingId, :phoneNumberId, :waId, :userId, :body, :kind, 'ready', :now)
                            on conflict (incoming_id) do nothing
                            """)
                    .param("incomingId", message.id())
                    .param("phoneNumberId", message.phoneNumberId())
                    .param("waId", message.waId())
                    .param("userId", message.userId())
                    .param("body", body)
                    .param("kind", KIND_FIXED)
                    .param("now", now)
                    .update();
            jdbc.sql("update incoming set handled_at = :now where id = :id")
                    .param("now", now)
                    .param("id", message.id())
                    .update();
            return true;
        }));
    }

    private record Waiting(long id, String phoneNumberId, String waId, String userId, String type) {
    }
}
