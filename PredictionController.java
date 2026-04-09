package com.ipl.prediction.controller;

import com.ipl.prediction.dto.PredictionRequest;
import com.ipl.prediction.dto.PredictionResponse;
import com.ipl.prediction.service.MatchService;
import com.ipl.prediction.service.MlClientService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/predict")
@RequiredArgsConstructor
@CrossOrigin(origins = "*")
public class PredictionController {

    private final MatchService matchService;
    private final MlClientService mlClientService;

    /**
     * POST /api/predict
     * Body: { team1, team2, venue, tossWinner, tossDecision }
     */
    @PostMapping
    public ResponseEntity<PredictionResponse> predict(@Valid @RequestBody PredictionRequest req) {
        PredictionResponse result = matchService.predictAndSave(req);
        return ResponseEntity.ok(result);
    }

    /**
     * GET /api/predict/accuracy
     * Returns accuracy of each model.
     */
    @GetMapping("/accuracy")
    public ResponseEntity<Map<String, Object>> getAccuracy() {
        return ResponseEntity.ok(mlClientService.getModelAccuracies());
    }

    /**
     * GET /api/predict/metadata
     * Returns available teams and venues.
     */
    @GetMapping("/metadata")
    public ResponseEntity<Map<String, Object>> getMetadata() {
        return ResponseEntity.ok(mlClientService.getMetadata());
    }

    /**
     * GET /api/predict/health
     * Checks whether ML service is reachable.
     */
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> health() {
        boolean up = mlClientService.isHealthy();
        return ResponseEntity.ok(Map.of(
                "mlServiceStatus", up ? "UP" : "DOWN",
                "springBootStatus", "UP"
        ));
    }
}
