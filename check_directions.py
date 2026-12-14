from unittest import TestCase
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
from demo.before import display_game_directions


class BeforeFix(TestCase):
    def test_start(self):
        output = StringIO()
        with patch("builtins.input", return_value=""), redirect_stdout(output):
            display_game_directions()
        self.assertIn("Start with 50 Garden Points", output.getvalue())
