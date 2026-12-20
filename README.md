# Greenhouse After Dark · MS539 Assignment 7.1

A ten-decision oxygen garden adventure aboard Eden’s Wake. This function-based edition adapts main_backup.py. The game uses Python alone. Open the extracted folder containing main.py in VS Code. In a Windows PowerShell terminal run these commands one at a time.

~~~powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
~~~

Choose N for a new shift. Press Enter through the introduction. At each supply prompt, type fertilizer for five extra points, damper for permanent noise reduction, save to checkpoint and quit, or Enter to begin the scene. Choose A, B or C. To resume, restart and enter Y. Saving replaces save.json in the current folder. A new game leaves the old checkpoint intact until you save again.

## Testing

Run pytest from the folder containing main.py. The first command runs the graded suite. The second deliberately runs the old directions separately and should fail once.

~~~powershell
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe -m pytest -v demo/check_directions.py
~~~

The 15 unittest-compatible tests in tests/test_game.py use assertions, mocked keyboard input and temporary folders. They cover player scores, exact win limits, invalid choices, consumable and wearable items, bad saves, a checkpoint across systems and both ten-scene endings. The before-fix demonstration has a separate filename so normal pytest discovery skips it. To run without pytest use py -m unittest discover -s tests -v.

Limitations include incomplete coverage of middle choices, real terminal appearance, disk permission failures and the narrative introduction. Save validation checks structure and ranges but cannot prove that a particular sequence produced a score. One checkpoint per working folder. See WALKTHROUGH.md for debugging notes and recording steps.

## Debugging and Regression Testing

### Defect Identified
The original game instructions displayed incorrect starting
Garden Points and winning conditions.

### Expected Behavior
Players should begin with 50 Garden Points and 0 Noise Marks.
Winning requires at least 50 Garden Points and no more than
5 Noise Marks.

### Actual Behavior
The original instructions displayed 100 starting Garden Points,
a minimum winning score of 24, and a maximum of 2 Noise Marks.

### Root Cause
Game rules were hardcoded in multiple locations, resulting
in inconsistent instructions and game logic.

### Correction
Shared constants were implemented to maintain consistent
starting values and winning conditions throughout the game.

### Regression Testing
An automated regression test was added to verify that the
displayed instructions match the actual game rules.

### Testing Techniques
- Unit testing
- Boundary testing
- Invalid input testing
- Regression testing
- Integration testing
- Mocking
- Temporary file testing
