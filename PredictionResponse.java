package com.ipl.prediction.dto;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import lombok.*;
import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties(ignoreUnknown = true)
public class PredictionResponse {

    private String team1;
    private String team2;
    private String venue;
    private String tossWinner;
    private String tossDecision;

    /* predictions map returned by Python:
       {
         "logistic_regression": { winner, confidence, accuracy },
         "random_forest":       { winner, confidence, accuracy },
         "ensemble":            { winner, confidence }
       }
    */
    private Map<String, ModelResult> predictions;

    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class ModelResult {
        private String winner;
        private Double confidence;
        private Double accuracy;
    }
}
