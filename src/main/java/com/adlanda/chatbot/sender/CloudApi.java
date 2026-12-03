package com.adlanda.chatbot.sender;

import java.net.http.HttpClient;
import java.time.Duration;
import java.util.List;
import java.util.Map;

import com.adlanda.chatbot.Settings;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;

import org.springframework.http.MediaType;
import org.springframework.http.client.JdkClientHttpRequestFactory;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

/** The one place that calls the Cloud API of Meta to send a message. */
@Component
public class CloudApi {

    private final RestClient client;
    private final Settings.Meta meta;

    public CloudApi(RestClient.Builder builder, Settings settings) {
        this.meta = settings.meta();
        HttpClient http = HttpClient.newBuilder()
                .version(HttpClient.Version.HTTP_1_1)
                .connectTimeout(Duration.ofSeconds(5))
                .build();
        JdkClientHttpRequestFactory factory = new JdkClientHttpRequestFactory(http);
        factory.setReadTimeout(Duration.ofSeconds(20));
        this.client = builder.requestFactory(factory).baseUrl(meta.apiBase()).build();
    }

    /** Sends a text from a business number to a person, and gives back the id that Meta gave to the message. */
    public String sendText(String phoneNumberId, String to, String body) {
        Sent sent = client.post()
                .uri("/{version}/{phoneNumberId}/messages", meta.apiVersion(), phoneNumberId)
                .header("Authorization", "Bearer " + meta.token())
                .contentType(MediaType.APPLICATION_JSON)
                .body(Map.of(
                        "messaging_product", "whatsapp",
                        "recipient_type", "individual",
                        "to", to,
                        "type", "text",
                        "text", Map.of("body", body)))
                .retrieve()
                .body(Sent.class);
        if (sent == null || sent.messages() == null || sent.messages().isEmpty() || sent.messages().get(0).id() == null) {
            throw new IllegalStateException("Meta took the message and gave no id for it");
        }
        return sent.messages().get(0).id();
    }

    @JsonIgnoreProperties(ignoreUnknown = true)
    record Sent(List<Message> messages) {

        @JsonIgnoreProperties(ignoreUnknown = true)
        record Message(String id) {
        }
    }
}
