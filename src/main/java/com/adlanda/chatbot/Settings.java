package com.adlanda.chatbot;

import org.springframework.boot.context.properties.ConfigurationProperties;

/** The settings of the service, read from application.yml and from the environment. */
@ConfigurationProperties(prefix = "chatbot")
public record Settings(Meta meta, String fixedAnswer, String notTextAnswer) {

    /** What the service needs to talk with the Cloud API of Meta. */
    public record Meta(String verifyToken, String appSecret, String token, String apiBase, String apiVersion) {
    }
}
