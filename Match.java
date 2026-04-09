package com.ipl.prediction.model;

import jakarta.persistence.*;
import lombok.*;
import java.time.LocalDate;

@Entity
@Table(name = "matches")
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class Match {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String team1;

    @Column(nullable = false)
    private String team2;

    @Column(nullable = false)
    private String venue;

    private String tossWinner;
    private String tossDecision;
    private String winner;
    private LocalDate matchDate;
    private Integer season;

    // Prediction result stored after calling ML service
    private String predictedWinner;
    private Double predictedConfidence;
}
