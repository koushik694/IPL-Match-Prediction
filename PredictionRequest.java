package com.ipl.prediction.dto;

import jakarta.validation.constraints.NotBlank;
import lombok.*;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class PredictionRequest {

    @NotBlank(message = "team1 is required")
    private String team1;

    @NotBlank(message = "team2 is required")
    private String team2;

    @NotBlank(message = "venue is required")
    private String venue;

    @NotBlank(message = "tossWinner is required")
    private String tossWinner;

    private String tossDecision = "bat";
}
