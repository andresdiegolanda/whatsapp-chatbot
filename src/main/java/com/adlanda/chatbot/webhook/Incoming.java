package com.adlanda.chatbot.webhook;

import java.sql.Timestamp;
import java.time.Clock;
import java.time.Instant;
import java.util.List;

import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

/** Keeps what a notification brings: each message once, under the id of Meta, and each status. */
@Repository
public class Incoming {

    private final JdbcClient jdbc;
    private final Clock clock;

    public Incoming(JdbcClient jdbc, Clock clock) {
        this.jdbc = jdbc;
        this.clock = clock;
    }

    @Transactional
    public void keep(Notification notification) {
        Timestamp now = Timestamp.from(clock.instant());
        for (Notification.Entry entry : orEmpty(notification.entry())) {
            for (Notification.Change change : orEmpty(entry.changes())) {
                Notification.Value value = change.value();
                if (value == null) {
                    continue;
                }
                String phoneNumberId = value.metadata() == null ? null : value.metadata().phoneNumberId();
                for (Notification.Message message : orEmpty(value.messages())) {
                    keepMessage(message, contactOf(value), phoneNumberId, now);
                }
                for (Notification.Status status : orEmpty(value.statuses())) {
                    keepStatus(status, now);
                }
            }
        }
    }

    private void keepMessage(Notification.Message message, Notification.Contact contact, String phoneNumberId, Timestamp now) {
        if (message.id() == null || phoneNumberId == null) {
            return;
        }
        String userId = message.fromUserId() != null ? message.fromUserId() : contact == null ? null : contact.userId();
        String waId = message.from() != null ? message.from() : contact == null ? null : contact.waId();
        String name = contact == null || contact.profile() == null ? null : contact.profile().name();
        String body = message.text() == null ? null : message.text().body();
        jdbc.sql("""
                insert into incoming (meta_message_id, phone_number_id, from_user_id, from_wa_id, profile_name, type, body, sent_at, received_at)
                values (:metaId, :phoneNumberId, :userId, :waId, :name, :type, :body, :sentAt, :now)
                on conflict (meta_message_id) do nothing
                """)
                .param("metaId", message.id())
                .param("phoneNumberId", phoneNumberId)
                .param("userId", userId)
                .param("waId", waId)
                .param("name", name)
                .param("type", message.type() == null ? "unknown" : message.type())
                .param("body", body)
                .param("sentAt", at(message.timestamp()))
                .param("now", now)
                .update();
    }

    private void keepStatus(Notification.Status status, Timestamp now) {
        if (status.id() == null || status.status() == null) {
            return;
        }
        jdbc.sql("""
                insert into statuses (meta_message_id, status, at, received_at)
                values (:metaId, :status, :at, :now)
                on conflict (meta_message_id, status) do nothing
                """)
                .param("metaId", status.id())
                .param("status", status.status())
                .param("at", at(status.timestamp()))
                .param("now", now)
                .update();
    }

    private static Notification.Contact contactOf(Notification.Value value) {
        List<Notification.Contact> contacts = value.contacts();
        return contacts == null || contacts.isEmpty() ? null : contacts.get(0);
    }

    /** Meta writes a time as the seconds since 1970, in a string. */
    private static Timestamp at(String seconds) {
        try {
            return seconds == null ? null : Timestamp.from(Instant.ofEpochSecond(Long.parseLong(seconds)));
        } catch (NumberFormatException e) {
            return null;
        }
    }

    private static <T> List<T> orEmpty(List<T> list) {
        return list == null ? List.of() : list;
    }
}
