package com.ipl.prediction.service;

import com.ipl.prediction.dto.PredictionRequest;
import com.ipl.prediction.dto.PredictionResponse;
import com.ipl.prediction.model.Match;
import com.ipl.prediction.repository.MatchRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
@RequiredArgsConstructor
public class MatchService {

    private final MatchRepository matchRepository;
    private final MlClientService mlClientService;

    public List<Match> getAllMatches() {
        return matchRepository.findAll();
    }

    public Match getMatchById(Long id) {
        return matchRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Match not found: " + id));
    }

    public Match createMatch(Match match) {
        return matchRepository.save(match);
    }

    public void deleteMatch(Long id) {
        matchRepository.deleteById(id);
    }

    /**
     * Send match info to ML service, store prediction, return response.
     */
    public PredictionResponse predictAndSave(PredictionRequest req) {
        PredictionResponse response = mlClientService.predict(req);

        // Persist prediction to DB
        PredictionResponse.ModelResult ensemble =
                response.getPredictions().get("ensemble");

        Match match = Match.builder()
                .team1(req.getTeam1())
                .team2(req.getTeam2())
                .venue(req.getVenue())
                .tossWinner(req.getTossWinner())
                .tossDecision(req.getTossDecision())
                .predictedWinner(ensemble != null ? ensemble.getWinner() : null)
                .predictedConfidence(ensemble != null ? ensemble.getConfidence() : null)
                .build();
        matchRepository.save(match);

        return response;
    }
}
