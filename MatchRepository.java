package com.ipl.prediction.repository;

import com.ipl.prediction.model.Match;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface MatchRepository extends JpaRepository<Match, Long> {
    List<Match> findByTeam1OrTeam2(String team1, String team2);
    List<Match> findBySeason(Integer season);
}
