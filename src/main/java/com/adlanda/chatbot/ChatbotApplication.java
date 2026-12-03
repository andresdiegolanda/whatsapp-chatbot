package com.adlanda.chatbot;

import java.time.Clock;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.context.properties.ConfigurationPropertiesScan;
import org.springframework.context.annotation.Bean;
import org.springframework.scheduling.annotation.EnableScheduling;

/** The service: one program that takes the messages of WhatsApp, answers them and sends the answers. */
@SpringBootApplication
@ConfigurationPropertiesScan
@EnableScheduling
public class ChatbotApplication {

    public static void main(String[] args) {
        SpringApplication.run(ChatbotApplication.class, args);
    }

    /** The one clock of the service. A test puts another in its place to move the time. */
    @Bean
    Clock clock() {
        return Clock.systemUTC();
    }
}
