package com.adlanda.chatbot.webhook;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;

import com.adlanda.chatbot.Settings;

import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import tools.jackson.databind.json.JsonMapper;

/** The door for Meta: it answers the check of Meta, verifies the signature of each notification and keeps what it brings. */
@RestController
@RequestMapping("/webhook")
public class WebhookController {

    private final Settings settings;
    private final Incoming incoming;
    private final JsonMapper json;

    public WebhookController(Settings settings, Incoming incoming, JsonMapper json) {
        this.settings = settings;
        this.incoming = incoming;
        this.json = json;
    }

    /** The check of Meta: it sends a token that the project chose, and gets its challenge back. */
    @GetMapping
    public ResponseEntity<String> check(@RequestParam(name = "hub.mode", required = false) String mode,
                                        @RequestParam(name = "hub.verify_token", required = false) String token,
                                        @RequestParam(name = "hub.challenge", required = false) String challenge) {
        boolean right = "subscribe".equals(mode) && token != null && challenge != null
                && MessageDigest.isEqual(token.getBytes(StandardCharsets.UTF_8),
                settings.meta().verifyToken().getBytes(StandardCharsets.UTF_8));
        if (!right) {
            return ResponseEntity.status(HttpStatus.FORBIDDEN).build();
        }
        return ResponseEntity.ok().contentType(MediaType.TEXT_PLAIN).body(challenge);
    }

    /** A notification. It is kept and answered at once: the answer to the person is made later, from the queue. */
    @PostMapping
    public ResponseEntity<Void> notification(@RequestBody byte[] body,
                                             @RequestHeader(name = "X-Hub-Signature-256", required = false) String signature) {
        if (!Signature.matches(signature, body, settings.meta().appSecret())) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).build();
        }
        Notification notification;
        try {
            notification = json.readValue(body, Notification.class);
        } catch (RuntimeException e) {
            return ResponseEntity.badRequest().build();
        }
        incoming.keep(notification);
        return ResponseEntity.ok().build();
    }
}
