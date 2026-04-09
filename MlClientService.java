package com.ipl.prediction.service;

import com.ipl.prediction.dto.PredictionRequest;
import com.ipl.prediction.dto.PredictionResponse;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.*;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClientException;
import org.springframework.web.client.RestTemplate;

import java.util.Map;

@Slf4j
@Service
public class MlClientService {

    private final RestTemplate restTemplate;

    @Value("${ml.service.url:http://localhost:5001}")
    private String mlServiceUrl;

    public MlClientService() {
        this.restTemplate = new RestTemplate();
    }

    /**
     * Send match details to Python ML service and return the prediction.
     */
    public PredictionResponse predict(PredictionRequest req) {
        String url = mlServiceUrl + "/predict";
        log.info("Calling ML service: POST {}", url);

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        HttpEntity<PredictionRequest> entity = new HttpEntity<>(req, headers);

        try {
            ResponseEntity<PredictionResponse> resp =
                    restTemplate.exchange(url, HttpMethod.POST, entity, PredictionResponse.class);
            log.info("ML service responded: {}", resp.getStatusCode());
            return resp.getBody();
        } catch (RestClientException ex) {
            log.error("ML service call failed: {}", ex.getMessage());
            throw new RuntimeException("ML service unavailable. Please ensure Python service is running.", ex);
        }
    }

    /**
     * Fetch model accuracy comparison from Python service.
     */
    @SuppressWarnings("unchecked")
    public Map<String, Object> getModelAccuracies() {
        String url = mlServiceUrl + "/models/accuracy";
        try {
            return restTemplate.getForObject(url, Map.class);
        } catch (RestClientException ex) {
            log.error("Could not fetch accuracies: {}", ex.getMessage());
            throw new RuntimeException("ML service unavailable.", ex);
        }
    }

    /**
     * Fetch available teams & venues from Python service.
     */
    @SuppressWarnings("unchecked")
    public Map<String, Object> getMetadata() {
        String url = mlServiceUrl + "/metadata";
        try {
            return restTemplate.getForObject(url, Map.class);
        } catch (RestClientException ex) {
            log.error("Could not fetch metadata: {}", ex.getMessage());
            throw new RuntimeException("ML service unavailable.", ex);
        }
    }

    /**
     * Simple health-check ping.
     */
    public boolean isHealthy() {
        try {
            ResponseEntity<Map> resp = restTemplate.getForEntity(mlServiceUrl + "/health", Map.class);
            return resp.getStatusCode().is2xxSuccessful();
        } catch (Exception ex) {
            return false;
        }
    }
}
