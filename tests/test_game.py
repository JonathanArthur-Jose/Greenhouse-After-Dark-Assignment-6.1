"""Run with pytest or Python's unittest discovery."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import main as game


class GardenTests(TestCase):
    def setUp(self):
        # Make a fresh player and disposable checkpoint before every test.
        self.player = game.new_player("Alex")
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "test.json"
        self.out = StringIO()
        capture = redirect_stdout(self.out)
        capture.__enter__()
        self.addCleanup(capture.__exit__, None, None, None)

    def test_directions_regression(self):
        game.display_game_directions()
        self.assertIn("Start with 50 Garden Points", self.out.getvalue())
        self.assertIn("at least 50 Garden Points and no more than 5 Noise Marks",
                      self.out.getvalue())
        self.assertEqual(self.player["garden_points"], 50)

    def test_normal_repair(self):
        game.apply_choice(self.player, 5, 0)
        self.assertEqual(self.player["garden_points"], 55)
        self.assertEqual(self.player["noise_marks"], 0)

    def test_boundary_exact_win(self):
        self.assertTrue(game.won(50, 5))

    def test_below_minimum(self):
        self.assertFalse(game.won(49, 5))

    def test_above_maximum(self):
        self.assertFalse(game.won(50, 6))

    def test_invalid_input_retries(self):
        with patch("builtins.input", side_effect=["", "D", " b "]) as ask:
            self.assertEqual(game.get_player_choice(), "B")
            self.assertEqual(ask.call_count, 3)

    def test_missing_item(self):
        self.assertFalse(game.use_item(self.player, "fertilizer"))
        self.assertEqual(self.player, game.new_player("Alex"))

    def test_fertilizer_consumed_once(self):
        self.assertTrue(game.add_item(self.player, "fertilizer"))
        self.assertFalse(game.add_item(self.player, "fertilizer"))
        self.assertTrue(game.use_item(self.player, "fertilizer"))
        self.assertEqual(self.player["inventory"], [])
        self.assertFalse(game.use_item(self.player, "fertilizer"))
        self.assertEqual(self.player["garden_points"], 55)

    def test_noise_floor(self):
        game.apply_choice(self.player, -4, 2)
        game.add_item(self.player, "damper")
        game.use_item(self.player, "damper")
        game.apply_choice(self.player, 5, 0)
        self.assertEqual(self.player["noise_marks"], 2)

    def test_missing_save(self):
        self.assertIsNone(game.load_game(self.path))

    def test_bad_json(self):
        self.path.write_text("{broken", encoding="utf-8")
        self.assertIsNone(game.load_game(self.path))

    def test_invalid_scene(self):
        self.player["next_scene"] = 0
        game.save_game(self.player, self.path)
        self.assertIsNone(game.load_game(self.path))

    def test_checkpoint_integration(self):
        # Equip, play C, save, reload, then verify the next scene and both items.
        for item in game.SUPPLIES:
            game.add_item(self.player, item)
        with patch("builtins.input", side_effect=["damper", "", "C", "save"]):
            game.play(self.player, self.path)
        restored = game.load_game(self.path)
        self.assertEqual(restored, self.player)
        self.assertEqual(restored["next_scene"], 2)
        self.assertEqual(restored["inventory"], ["fertilizer"])
        self.assertEqual(restored["garden_points"], 46)
        self.assertEqual(restored["noise_marks"], 1)
        game.apply_choice(restored, -4, 2)
        self.assertEqual(restored["noise_marks"], 2)

    def run_route(self, choices, ending, points, noise):
        answers = [answer for choice in choices for answer in ("", choice)]
        with patch("builtins.input", side_effect=answers):
            # Isolate the original route scores from the random bonus or penalty.
            with patch("game_logic.random_event", return_value="Stable"):
                game.play(self.player, self.path)
        self.assertEqual(self.player["next_scene"], 11)
        self.assertEqual(self.player["garden_points"], points)
        self.assertEqual(self.player["noise_marks"], noise)
        self.assertIn(ending, self.out.getvalue())

    def test_full_win(self):
        self.run_route("ABCABACBAC", "YOU WIN!", 100, 0)

    def test_full_loss(self):
        # Isolate the original ten-scene loss from the new early oxygen ending.
        with patch("models.Player.change_oxygen"):
            self.run_route("CABBABBACB", "GAME OVER", 10, 20)
