package com.ipl.prediction.service;

import com.ipl.prediction.model.Team;
import com.ipl.prediction.repository.TeamRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
@RequiredArgsConstructor
public class TeamService {

    private final TeamRepository teamRepository;

    public List<Team> getAllTeams() {
        return teamRepository.findAll();
    }

    public Team getTeamById(Long id) {
        return teamRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Team not found: " + id));
    }

    public Team createTeam(Team team) {
        if (teamRepository.existsByName(team.getName())) {
            throw new RuntimeException("Team already exists: " + team.getName());
        }
        return teamRepository.save(team);
    }

    public Team updateTeam(Long id, Team updated) {
        Team existing = getTeamById(id);
        existing.setName(updated.getName());
        existing.setShortName(updated.getShortName());
        existing.setCity(updated.getCity());
        existing.setHomeVenue(updated.getHomeVenue());
        existing.setLogoUrl(updated.getLogoUrl());
        return teamRepository.save(existing);
    }

    public void deleteTeam(Long id) {
        teamRepository.deleteById(id);
    }
}
