# Greenhouse After Dark
**MS539 Final Project · Advanced Developer Track**

https://github.com/JonathanArthur-Jose/Greenhouse-After-Dark-Assignment-6.1/tree/final-project
https://youtu.be/9wGLrHXQUmg # YouTube video of my demo

Aboard Eden’s Wake, the crew depends on a greenhouse that reacts to noise. Guide the night gardener through ten decisions. Keep oxygen above zero, finish with at least 50 garden points and accumulate no more than five noise marks. Running out of oxygen ends the shift immediately.

## Start on Windows

Use Python 3.14 with Tkinter. Open PowerShell in a parent folder for a fresh checkout. If you already have the project, open the final-project branch in its own folder and skip the first two lines.

~~~powershell
git clone --branch final-project https://github.com/JonathanArthur-Jose/Greenhouse-After-Dark-Assignment-6.1.git GreenhouseFinal
Set-Location GreenhouseFinal
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe gui.py
~~~

For the terminal edition, run `.\.venv\Scripts\python.exe main.py`. Rich formats the title, status table and warnings. Run one interface at a time from the same directory. If Tkinter is missing, check the Python installation with `py -3.14 -m tkinter`.

## Play a shift

In Tkinter, enter a name and select **New shift**. Read the current room and select A, B or C. In the terminal, enter N, give your name, then press Enter through the introduction. At the supplies prompt, enter an item name, type `take`, `go` or `save`, or press Enter to choose A, B or C. Invalid choices cost no turn.

- Start with 100 oxygen and zero noise. Each main decision consumes five oxygen. A +5 repair restores ten oxygen and a damaging choice costs another 15. Oxygen is capped at 100. A random event follows the fifth decision if the player survives.
- Start with fertilizer (+5 garden) and a damper (reduces incoming noise). Collect the kit (+10 garden) in scene 2, suppressor (remove up to two noise) in 3, canister (restore up to 25 oxygen) in 5 and card in 6. Select Collect or type `take` before leaving a scene. Use the item button or type its short name.
- Choose Visit or type `go` at the Airlock Workshop in scene 3 or Seed Vault in scene 7. Each side trip costs five oxygen and requires more than five remaining. Choose one action to return. Using the card opens a separate service room. A detour does not advance the ten main decisions.

## Checkpoints

Save writes a temporary file and replaces save.json in the working directory. Terminal save exits the shift. In the GUI choose Load or restart the terminal and enter Y. Points, oxygen, noise, items, damper and room progress are restored. Missing or invalid checkpoints are rejected. Older checkpoints without oxygen start with a full tank. Loading never requests another weather adjustment.

## Weather

[Weather data by Open-Meteo](https://open-meteo.com/) supplies Cincinnati’s current temperature as the station’s simulated climate. Requests calls the forecast endpoint once per new shift. No account, key or environment variable is needed. The game reads current.temperature_2m in Celsius. Below 0 or above 32 deducts three points. From 18 through 27 adds five. Other readings leave the starting 50 unchanged. A timeout, HTTP error, malformed response or missing reading triggers a visible offline message and zero adjustment. Tkinter fetches weather off the UI thread.

## Test and inspect

~~~powershell
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe -c "from weather_api import get_weather; print(get_weather())"
~~~

The suite covers routes, win and loss thresholds, API failures, oxygen, collectibles, persistence and Tkinter navigation. HTTP tests simulate responses. The second command checks live connectivity separately. A numeric temperature is a live result. None indicates fallback. A Tkinter test can skip when a display is unavailable.

## Project structure

| File | Responsibility |
| --- | --- |
| main.py / gui.py | Terminal prompts and Tkinter controls |
| game_logic.py | Decisions, movement, inventory, weather effects and JSON checkpoints |
| models.py | Player, Location and Item subclasses |
| scenes.py / events.py | Ten story locations and random events |
| weather_api.py | HTTP requests, response validation and fallback |
| tests/ | Automated tests run from the project root |
| requirements.txt | Rich, requests and pytest dependencies |

## Known limitations

One checkpoint is shared per working directory. Saving replaces the previous checkpoint. A new shift or load replaces unsaved progress. The main story has a fixed order with optional rooms. Current weather can vary or be unavailable. Checkpoint validation checks structure and ranges without reconstructing the entire play history.
