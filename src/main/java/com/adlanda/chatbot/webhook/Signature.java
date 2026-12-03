package com.adlanda.chatbot.webhook;

import java.nio.charset.StandardCharsets;
import java.security.GeneralSecurityException;
import java.security.MessageDigest;
import java.util.HexFormat;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

/** The signature that Meta puts on each notification: an HMAC-SHA256 of its body, with the App Secret as the key. */
public final class Signature {

    private static final String PREFIX = "sha256=";

    private Signature() {
    }

    /** The value of the header X-Hub-Signature-256 for a body. */
    public static String of(byte[] body, String appSecret) {
        try {
            Mac mac = Mac.getInstance("HmacSHA256");
            mac.init(new SecretKeySpec(appSecret.getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
            return PREFIX + HexFormat.of().formatHex(mac.doFinal(body));
        } catch (GeneralSecurityException e) {
            throw new IllegalStateException("HmacSHA256 is part of every Java", e);
        }
    }

    /** Whether a header is the signature of a body. The comparison takes the same time whatever the header says. */
    public static boolean matches(String header, byte[] body, String appSecret) {
        if (header == null) {
            return false;
        }
        byte[] expected = of(body, appSecret).getBytes(StandardCharsets.UTF_8);
        return MessageDigest.isEqual(expected, header.getBytes(StandardCharsets.UTF_8));
    }
}
