from unittest.mock import patch
import pytest
import game_logic as g
import main


@pytest.mark.parametrize("scene,item,key,before,after", [
    (2, "kit", "garden_points", 50, 60),
    (3, "suppressor", "noise_marks", 1, 0),
    (5, "canister", "oxygen", 90, 100),
])
def test_pickup_once(tmp_path, scene, item, key, before, after):
    s = g.new_player("Alex")
    s["next_scene"] = scene
    s[key] = before
    assert g.collect(s) and not g.collect(s)
    assert g.use_item(s, item) and s[key] == after
    path = tmp_path / "slot.json"
    g.save_game(s, path)
    assert not g.collect(g.load_game(path))


@pytest.mark.parametrize("scene,item", [(3, "suppressor"), (5, "canister")])
def test_no_waste(scene, item):
    s = g.new_player("Alex")
    s["next_scene"] = scene
    assert g.collect(s) and not g.use_item(s, item)
    assert item in s["inventory"]


@pytest.mark.parametrize("letter,expected", [("A",(90,4,50)), ("B",(60,1,50)), ("C",(60,4,54))])
def test_detour(tmp_path, letter, expected):
    s = g.new_player("Alex")
    s.update(next_scene=6, oxygen=60, noise_marks=4)
    assert g.collect(s) and g.use_item(s,"card")
    path = tmp_path / "slot.json"
    g.save_game(s,path)
    s = g.load_game(path)
    assert g.current_room(s) is g.SERVICE
    assert g.make_decision(s,"Z") is None
    g.make_decision(s,letter)
    assert (s["oxygen"],s["noise_marks"],s["garden_points"]) == expected
    assert s["next_scene"] == 6 and not s["in_service"] and not g.collect(s)


def test_terminal(tmp_path):
    s = g.new_player("Alex")
    with patch("builtins.input",side_effect=["","A","take","kit","save"]):
        main.play(s,tmp_path / "slot.json")
    assert s["garden_points"] == 65
