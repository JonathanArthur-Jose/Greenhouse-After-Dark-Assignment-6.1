"""Step 16. Mock the service so tests work without an internet connection."""
from unittest.mock import patch, Mock
import pytest
import requests
import game_logic as game
from weather_api import process_weather


@pytest.mark.parametrize("temp,points", [(-1,-3),(0,0),(18,5),(27,5),(32,0),(33,-3)])
def test_boundaries(temp, points):
    assert process_weather({"current": {"temperature_2m": temp}})["points"] == points


@pytest.mark.parametrize("value", [None, True, "22", float("nan")])
def test_invalid(value):
    with pytest.raises(ValueError):
        process_weather({"current": {"temperature_2m": value}})


@patch("weather_api.requests.get")
def test_success_and_reload(get, tmp_path):
    # A real HTTP response has a json() method. Simulate its return value.
    get.return_value.json.return_value = {"current": {"temperature_2m": 22}}
    player, report = game.start_shift("Alex")
    assert player["garden_points"] == 55
    assert "22 C" in report
    path = tmp_path / "save.json"
    game.save_game(player, path)
    assert game.load_game(path) == player
    get.assert_called_once()


@pytest.mark.parametrize("problem", ["timeout", "missing", "http", "json"])
def test_offline(problem):
    with patch("weather_api.requests.get") as get:
        response = get.return_value
        if problem == "timeout":
            get.side_effect = requests.Timeout()
        elif problem == "http":
            response.raise_for_status.side_effect = requests.HTTPError()
        elif problem == "json":
            response.json.side_effect = ValueError()
        else:
            response.json.return_value = {}
        player, report = game.start_shift("Alex")
        assert player["garden_points"] == 50 and "Offline" in report


def test_event_only_after_five(tmp_path):
    player = game.new_player("Alex")
    player["equipped"] = True
    rng = Mock()
    rng.choice.return_value = ("Fan", 0, 2)
    for key in "ABCA":
        game.make_decision(player, key, rng)
    rng.choice.assert_not_called()
    assert game.make_decision(player, "Z", rng) is None
    game.make_decision(player, "B", rng)
    assert player["noise_marks"] == 1  # The damper removed one noise mark.
    path = tmp_path / "save.json"
    game.save_game(player, path)
    game.make_decision(game.load_game(path), "A", rng)
    rng.choice.assert_called_once()


@pytest.mark.parametrize("points,noise", [(4,22),(113,0)])
def test_extended_save_limits(tmp_path, points, noise):
    player = game.new_player("Alex")
    player.update(garden_points=points, noise_marks=noise, next_scene=11)
    path = tmp_path / "save.json"
    game.save_game(player, path)
    assert game.load_game(path) == player

