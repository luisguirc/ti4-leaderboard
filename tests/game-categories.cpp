#include "Game.hpp"

#include <cassert>
#include <iostream>

using namespace TI4Echelon;

Game individual_game(const std::string& header) {
  return Game{{header, "1st Alice 10 Empyrean", "2nd Bob 8 Clan of Saar"}};
}

void rejects_header(const std::string& header) {
  bool rejected = false;
  try {
    individual_game(header);
  } catch (const std::runtime_error&) {
    rejected = true;
  }
  assert(rejected);
}

int main() {
  const std::vector<std::pair<std::string, GameCategory>> categories{
      {"prophecy-of-kings", GameCategory::ProphecyOfKings},
      {"thunders-edge", GameCategory::ThundersEdge},
      {"twilights-fall", GameCategory::TwilightsFall},
  };
  for (const auto& category : categories) {
    const Game with_duration = individual_game(
        "2026-06-05 free-for-all 10 8h10m category=" + category.first);
    assert(with_duration.mode() == GameMode::FreeForAll);
    assert(with_duration.category() == category.second);
    assert(with_duration.duration()->hours() > 8.0);
    const Game without_duration = individual_game(
        "2026-06-05 free-for-all 10 category=" + category.first);
    assert(without_duration.category() == category.second);
    assert(!without_duration.duration().has_value());
    const Game alliance{{
        "2026-06-05 alliance 10 category=" + category.first,
        "1st Alice 10 Empyrean", "1st Bob 8 Clan of Saar",
        "2nd Carol 7 Arborec", "2nd David 6 Nomad"}};
    assert(alliance.mode() == GameMode::Teams);
    assert(alliance.category() == category.second);
    assert(alliance.number_of_players_on_team(Place{1}) == 2);
  }

  assert(individual_game("2025-01-01 free-for-all 10").category()
         == GameCategory::ProphecyOfKings);
  assert(individual_game("2025-01-01 free-for-all 10 8h10m").category()
         == GameCategory::ProphecyOfKings);
  const Game legacy_teams{{"2025-01-01 teams 10", "1st Alice 10 Empyrean",
                           "1st Bob 9 Clan of Saar"}};
  assert(legacy_teams.mode() == GameMode::Teams);
  assert(label(GameMode::Teams) == "Alliance");

  rejects_header("2026-06-05 free-for-all 10 category=unknown");
  rejects_header("2026-06-05 free-for-all 10 category=");
  rejects_header("2026-06-05 free-for-all 10 8h10m category=unknown");
  rejects_header("2026-06-05 free-for-all 10 category=twilights-fall extra");
  rejects_header("2026-06-05 free-for-all 10 8h10m extra");
  std::cout << "Category parsing and independent alliance-mode tests passed.\n";
}
