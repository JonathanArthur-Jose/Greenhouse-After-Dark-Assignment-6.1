"""Optional trips should never duplicate an event or a supply."""
import pytest
import game_logic as game
import main
from unittest.mock import patch


def at(scene):
    state = game.new_player("Jo")
    state.update(next_scene=scene, oxygen=60, noise_marks=2)
    return state


@pytest.mark.parametrize("scene,key,expected", [
    (3,"A",(75,3,50)), (3,"B",(55,0,50)), (3,"C",(55,2,50)),
    (7,"A",(50,2,58)), (7,"B",(70,2,50)), (7,"C",(55,2,50))])
def test_round_trip(tmp_path, scene, key, expected):
    state = at(scene)
    assert game.travel(state)
    path = tmp_path / "checkpoint.json"
    game.save_game(state,path)
    restored = game.load_game(path)
    assert game.current_room(restored) is game.ROUTES[scene]
    assert not game.collect(restored)
    assert not game.travel(restored)
    assert game.make_decision(restored, "Z") is None
    game.make_decision(restored, key)
    assert (restored["oxygen"],restored["noise_marks"],restored["garden_points"]) == expected
    assert restored["next_scene"] == scene
    game.save_game(restored,path)
    assert not game.travel(game.load_game(path))


def test_no_double_pickup():
    state = at(3)
    assert game.collect(state)
    assert game.use_item(state,"suppressor")
    assert game.travel(state)
    game.make_decision(state,"A")
    assert not game.collect(state)


def test_reject_fatal_trip():
    state = at(7)
    state["oxygen"] = 5
    assert not game.travel(state)
    assert state["oxygen"] == 5


def test_next_junction():
    state = at(3)
    game.travel(state)
    game.make_decision(state,"C")
    for letter in "CABA":
        game.make_decision(state,letter)
    assert game.travel(state)


def test_invalid_save(tmp_path):
    state = at(4)
    state["detour"] = "inside"
    path = tmp_path / "bad.json"
    game.save_game(state,path)
    assert game.load_game(path) is None


def test_cli(tmp_path):
    state = at(7)
    with patch("builtins.input",side_effect=["go","","A","save"]):
        main.play(state,tmp_path / "save.json")
    assert state["garden_points"] == 58



def test_gui_navigation():
    import gui
    try:
        root = gui.tk.Tk()
    except gui.tk.TclError:
        pytest.skip("Tk display unavailable")
    try:
        root.withdraw()
        app = gui.GreenhouseGUI(root)
        app.state = at(3)
        app.refresh("Ready")
        app.go.invoke()
        assert app.location["text"] == "Airlock workshop"
        app.buttons["B"].invoke()
        assert app.state["noise_marks"] == 0
        assert app.state["next_scene"] == 3
        assert str(app.go["state"]) == "disabled"
    finally:
        root.destroy()


def test_workshop_damper():
    state = at(3)
    state["equipped"] = True
    assert game.travel(state)
    game.make_decision(state, "A")
    assert state["noise_marks"] == 2


def test_impossible_collection_flag(tmp_path):
    state = at(4)
    state["collected"] = True
    path = tmp_path / "invalid.json"
    game.save_game(state, path)
    assert game.load_game(path) is None
