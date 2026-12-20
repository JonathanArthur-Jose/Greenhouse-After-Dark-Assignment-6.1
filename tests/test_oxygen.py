"""Check the oxygen rules independently of live weather."""
from unittest.mock import Mock, patch
import pytest
import game_logic as game
import main


def test_tank():
    state = game.new_player("Alex")
    assert state["oxygen"] == 100
    game.make_decision(state, "Z")
    assert state["oxygen"] == 100
    game.make_decision(state, "B")
    assert state["oxygen"] == 95
    game.make_decision(state, "B")
    assert state["oxygen"] == 100
    game.make_decision(state, "C")
    assert state["oxygen"] == 100


def test_early_evacuation(capsys):
    state = game.new_player("Alex")
    # Five damaging turns should end the game without a sixth input.
    answers = [answer for key in "CABBA" for answer in ("", key)]
    with patch("builtins.input", side_effect=answers):
        main.play(state)
    assert "Oxygen depleted" in capsys.readouterr().out
    assert state["oxygen"] == 0 and game.finished(state)
    assert game.make_decision(state, "A") is None
    assert not game.won(100, 0, 0)


def test_leak():
    state = game.new_player("Alex")
    rng = Mock()
    rng.choice.side_effect = lambda events: events[1]
    for key in "ABCAB":
        game.make_decision(state, key, rng)
    assert state["oxygen"] == 80


def test_checkpoint_and_legacy(tmp_path):
    path = tmp_path / "test.json"
    state = game.new_player("Alex")
    game.make_decision(state, "C")
    game.add_item(state, "damper")
    game.use_item(state, "damper")
    game.save_game(state, path)
    assert game.load_game(path)["oxygen"] == 80
    del state["oxygen"]
    game.save_game(state, path)
    assert game.load_game(path)["oxygen"] == 100


@pytest.mark.parametrize("bad", [-1, 101, True, "50"])
def test_invalid_tank(tmp_path, bad):
    path = tmp_path / "test.json"
    state = game.new_player("Alex")
    state["oxygen"] = bad
    game.save_game(state, path)
    assert game.load_game(path) is None
