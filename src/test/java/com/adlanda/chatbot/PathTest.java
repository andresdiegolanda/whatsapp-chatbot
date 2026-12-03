package com.adlanda.chatbot;

import static com.github.tomakehurst.wiremock.client.WireMock.aResponse;
import static com.github.tomakehurst.wiremock.client.WireMock.equalTo;
import static com.github.tomakehurst.wiremock.client.WireMock.matchingJsonPath;
import static com.github.tomakehurst.wiremock.client.WireMock.okJson;
import static com.github.tomakehurst.wiremock.client.WireMock.post;
import static com.github.tomakehurst.wiremock.client.WireMock.postRequestedFor;
import static com.github.tomakehurst.wiremock.client.WireMock.urlPathEqualTo;
import static com.github.tomakehurst.wiremock.core.WireMockConfiguration.options;
import static org.assertj.core.api.Assertions.assertThat;
import static org.awaitility.Awaitility.await;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.List;

import com.adlanda.chatbot.webhook.Signature;
import com.github.tomakehurst.wiremock.WireMockServer;
import com.github.tomakehurst.wiremock.stubbing.Scenario;

import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.context.TestConfiguration;
import org.springframework.boot.testcontainers.service.connection.ServiceConnection;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Import;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import org.testcontainers.postgresql.PostgreSQLContainer;
import org.testcontainers.utility.DockerImageName;

/**
 * The tests of the path (docs/adr/0010-how-an-answer-is-judged-right.md): each one enters by the door of Meta.
 * It sends to the webhook the notification that Meta sends, signed with the secret of the test, and a fake Cloud API
 * takes what the service sends. The service is the whole service, with PostgreSQL in a container.
 * Every identifier here is made up.
 */
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@Import(PathTest.Containers.class)
class PathTest {

    static final String SECRET = "the-secret-of-the-test";
    static final String VERIFY_TOKEN = "the-verify-token-of-the-test";
    static final String TOKEN = "the-token-of-the-test";
    static final String VERSION = "v0.0";
    static final String PHONE_NUMBER_ID = "100000000000001";
    static final String PERSON = "10000000001";
    static final String SEND = "/" + VERSION + "/" + PHONE_NUMBER_ID + "/messages";
    static final String TAKEN = "{\"messaging_product\":\"whatsapp\",\"messages\":[{\"id\":\"wamid.OUT.{{randomValue type='UUID'}}\"}]}";

    /** PostgreSQL with pgvector, started and stopped with the service, so the service never sees it gone. */
    @TestConfiguration(proxyBeanMethods = false)
    static class Containers {

        @Bean
        @ServiceConnection
        PostgreSQLContainer postgres() {
            return new PostgreSQLContainer(
                    DockerImageName.parse("pgvector/pgvector:pg17").asCompatibleSubstituteFor("postgres"));
        }
    }

    static WireMockServer cloudApi = new WireMockServer(options().dynamicPort().globalTemplating(true));

    static {
        cloudApi.start();
    }

    @DynamicPropertySource
    static void settings(DynamicPropertyRegistry registry) {
        registry.add("chatbot.meta.api-base", cloudApi::baseUrl);
        registry.add("chatbot.meta.api-version", () -> VERSION);
        registry.add("chatbot.meta.verify-token", () -> VERIFY_TOKEN);
        registry.add("chatbot.meta.app-secret", () -> SECRET);
        registry.add("chatbot.meta.token", () -> TOKEN);
        registry.add("chatbot.poll-ms", () -> "50");
        registry.add("chatbot.retry-ms", () -> "100");
    }

    @AfterAll
    static void stop() {
        cloudApi.stop();
    }

    @Value("${local.server.port}")
    int port;

    @Autowired
    JdbcClient jdbc;

    @Autowired
    Settings settings;

    final HttpClient http = HttpClient.newHttpClient();

    @BeforeEach
    void startClean() {
        jdbc.sql("truncate table statuses, outgoing, incoming restart identity cascade").update();
        cloudApi.resetAll();
        cloudApi.stubFor(post(urlPathEqualTo(SEND)).willReturn(okJson(TAKEN)));
    }

    @Test
    void metaChecksTheWebhookWithTheTokenThatTheProjectChose() throws Exception {
        HttpResponse<String> right = get("/webhook?hub.mode=subscribe&hub.verify_token=" + VERIFY_TOKEN + "&hub.challenge=1158201444");
        assertThat(right.statusCode()).isEqualTo(200);
        assertThat(right.body()).isEqualTo("1158201444");

        HttpResponse<String> wrong = get("/webhook?hub.mode=subscribe&hub.verify_token=another&hub.challenge=1158201444");
        assertThat(wrong.statusCode()).isEqualTo(403);
    }

    @Test
    void aNotificationWithABadSignatureIsRefusedAndNothingIsKept() throws Exception {
        String notification = text("wamid.IN.1", "Hola");
        int status = send(notification, Signature.of(notification.getBytes(StandardCharsets.UTF_8), "another secret"));

        assertThat(status).isEqualTo(401);
        assertThat(send(notification, null)).isEqualTo(401);
        assertThat(count("incoming")).isZero();
    }

    @Test
    void aMessageGetsTheFixedAnswer() throws Exception {
        assertThat(send(text("wamid.IN.1", "Hola"))).isEqualTo(200);

        await().atMost(Duration.ofSeconds(10)).untilAsserted(() -> assertThat(sent()).isEqualTo(1));
        cloudApi.verify(1, postRequestedFor(urlPathEqualTo(SEND))
                .withHeader("Authorization", equalTo("Bearer " + TOKEN))
                .withRequestBody(matchingJsonPath("$.messaging_product", equalTo("whatsapp")))
                .withRequestBody(matchingJsonPath("$.to", equalTo(PERSON)))
                .withRequestBody(matchingJsonPath("$.type", equalTo("text")))
                .withRequestBody(matchingJsonPath("$.text.body", equalTo(settings.fixedAnswer()))));
        assertThat(settings.fixedAnswer()).contains("asistente automático");
        assertThat(one("select kind from outgoing")).isEqualTo("fixed");
        assertThat(one("select meta_message_id from outgoing")).startsWith("wamid.OUT.");
        assertThat(one("select status from statuses")).isEqualTo("accepted");
        assertThat(one("select profile_name from incoming")).isEqualTo("Persona de Prueba");
    }

    @Test
    void theSameNotificationTwiceIsAnsweredOnce() throws Exception {
        String notification = text("wamid.IN.1", "Hola");
        assertThat(send(notification)).isEqualTo(200);
        assertThat(send(notification)).isEqualTo(200);

        await().atMost(Duration.ofSeconds(10)).untilAsserted(() -> assertThat(sent()).isEqualTo(1));
        await().during(Duration.ofSeconds(1)).atMost(Duration.ofSeconds(5)).until(() -> count("outgoing") == 1);
        assertThat(count("incoming")).isEqualTo(1);
        cloudApi.verify(1, postRequestedFor(urlPathEqualTo(SEND)));
    }

    @Test
    void twoMessagesAreAnsweredInTheOrderInWhichTheyCame() throws Exception {
        send(text("wamid.IN.1", "Primero"));
        send(text("wamid.IN.2", "Segundo"));

        await().atMost(Duration.ofSeconds(10)).untilAsserted(() -> assertThat(sent()).isEqualTo(2));
        List<String> order = jdbc.sql("""
                        select i.meta_message_id from outgoing o join incoming i on i.id = o.incoming_id
                        order by o.sent_at, o.id
                        """)
                .query(String.class).list();
        assertThat(order).containsExactly("wamid.IN.1", "wamid.IN.2");
    }

    @Test
    void aStatusIsKeptAndStartsNoAnswer() throws Exception {
        assertThat(send(status("wamid.OUT.1", "delivered"))).isEqualTo(200);
        assertThat(send(status("wamid.OUT.1", "read"))).isEqualTo(200);
        assertThat(send(status("wamid.OUT.1", "read"))).isEqualTo(200);

        assertThat(count("statuses")).isEqualTo(2);
        await().during(Duration.ofSeconds(1)).atMost(Duration.ofSeconds(5)).until(() -> count("outgoing") == 0);
        cloudApi.verify(0, postRequestedFor(urlPathEqualTo(SEND)));
    }

    @Test
    void aMessageThatIsNotTextGetsTheAnswerThatSaysSo() throws Exception {
        assertThat(send(image("wamid.IN.1"))).isEqualTo(200);

        await().atMost(Duration.ofSeconds(10)).untilAsserted(() -> assertThat(sent()).isEqualTo(1));
        cloudApi.verify(1, postRequestedFor(urlPathEqualTo(SEND))
                .withRequestBody(matchingJsonPath("$.text.body", equalTo(settings.notTextAnswer()))));
    }

    @Test
    void aSendThatMetaDidNotTakeIsTriedAgainAndTheAnswerGoesOutOnce() throws Exception {
        cloudApi.resetAll();
        cloudApi.stubFor(post(urlPathEqualTo(SEND)).inScenario("down, then up")
                .whenScenarioStateIs(Scenario.STARTED)
                .willReturn(aResponse().withStatus(503))
                .willSetStateTo("up"));
        cloudApi.stubFor(post(urlPathEqualTo(SEND)).inScenario("down, then up")
                .whenScenarioStateIs("up")
                .willReturn(okJson(TAKEN)));

        send(text("wamid.IN.1", "Hola"));

        await().atMost(Duration.ofSeconds(10)).untilAsserted(() -> assertThat(sent()).isEqualTo(1));
        assertThat(jdbc.sql("select attempts from outgoing").query(Integer.class).single()).isEqualTo(2);
        cloudApi.verify(2, postRequestedFor(urlPathEqualTo(SEND)));
    }

    @Test
    void aSendThatMetaRefusesIsNotTriedAgain() throws Exception {
        cloudApi.resetAll();
        cloudApi.stubFor(post(urlPathEqualTo(SEND)).willReturn(aResponse().withStatus(400)
                .withHeader("Content-Type", "application/json")
                .withBody("{\"error\":{\"message\":\"made up for the test\",\"code\":100}}")));

        send(text("wamid.IN.1", "Hola"));

        await().atMost(Duration.ofSeconds(10)).untilAsserted(() ->
                assertThat(one("select state from outgoing")).isEqualTo("failed"));
        await().during(Duration.ofSeconds(1)).atMost(Duration.ofSeconds(5))
                .until(() -> cloudApi.countRequestsMatching(postRequestedFor(urlPathEqualTo(SEND)).build()).getCount() == 1);
        assertThat(one("select error from outgoing")).contains("made up for the test");
    }

    // What follows writes the notifications of Meta, with made-up identifiers, and sends them as Meta does.

    static String text(String id, String body) {
        return message("{\"from\":\"" + PERSON + "\",\"id\":\"" + id + "\",\"timestamp\":\"1796300000\",\"type\":\"text\","
                + "\"text\":{\"body\":\"" + body + "\"}}");
    }

    static String image(String id) {
        return message("{\"from\":\"" + PERSON + "\",\"id\":\"" + id + "\",\"timestamp\":\"1796300000\",\"type\":\"image\","
                + "\"image\":{\"id\":\"900000000000009\",\"mime_type\":\"image/jpeg\",\"sha256\":\"made-up\"}}");
    }

    static String message(String message) {
        return value("\"contacts\":[{\"profile\":{\"name\":\"Persona de Prueba\"},\"wa_id\":\"" + PERSON
                + "\",\"user_id\":\"XX.1000000000000000001\"}],\"messages\":[" + message + "]");
    }

    static String status(String id, String status) {
        return value("\"statuses\":[{\"id\":\"" + id + "\",\"status\":\"" + status
                + "\",\"timestamp\":\"1796300001\",\"recipient_id\":\"" + PERSON + "\"}]");
    }

    static String value(String content) {
        return "{\"object\":\"whatsapp_business_account\",\"entry\":[{\"id\":\"200000000000002\",\"changes\":[{\"field\":\"messages\","
                + "\"value\":{\"messaging_product\":\"whatsapp\",\"metadata\":{\"display_phone_number\":\"10000000000\","
                + "\"phone_number_id\":\"" + PHONE_NUMBER_ID + "\"}," + content + "}}]}]}";
    }

    int send(String notification) throws Exception {
        return send(notification, Signature.of(notification.getBytes(StandardCharsets.UTF_8), SECRET));
    }

    int send(String notification, String signature) throws Exception {
        HttpRequest.Builder request = HttpRequest.newBuilder(URI.create("http://localhost:" + port + "/webhook"))
                .header("Content-Type", "application/json")
                .POST(HttpRequest.BodyPublishers.ofString(notification, StandardCharsets.UTF_8));
        if (signature != null) {
            request.header("X-Hub-Signature-256", signature);
        }
        return http.send(request.build(), HttpResponse.BodyHandlers.discarding()).statusCode();
    }

    HttpResponse<String> get(String path) throws Exception {
        return http.send(HttpRequest.newBuilder(URI.create("http://localhost:" + port + path)).GET().build(),
                HttpResponse.BodyHandlers.ofString());
    }

    int sent() {
        return jdbc.sql("select count(*) from outgoing where state = 'sent'").query(Integer.class).single();
    }

    int count(String table) {
        return jdbc.sql("select count(*) from " + table).query(Integer.class).single();
    }

    String one(String sql) {
        return jdbc.sql(sql).query(String.class).single();
    }
}
