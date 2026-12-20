# Greenhouse After Dark | MS539 Assignment 7.1

https://github.com/JonathanArthur-Jose/Greenhouse-After-Dark-Assignment-6.1/tree/assignment-7.1


Keep the oxygen garden aboard Eden’s Wake alive through ten decisions. Finish with at least 50 garden points and at most 5 noise marks.

## Windows setup

Use Python 3.14 with Tkinter (the version used for development). From the directory containing main.py, run each PowerShell command separately.

~~~powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
~~~

For the graphical version run `.\.venv\Scripts\python.exe gui.py`. Run one interface at a time. Tkinter is included with typical Windows Python installations. Check it with `py -m tkinter`.

## Play

In the terminal choose N, enter your name and press Enter through the introduction. At each supply prompt enter fertilizer, damper, save or press Enter to see the choices. Choose A, B or C. Save exits the terminal shift. Restart and choose Y to resume. Rich displays the title, score thresholds and noise warnings.

In Tkinter enter a name and click New shift. Read the location, use supplies and click a choice. Save and Load share the terminal's save.json in the current working directory. Saving overwrites one checkpoint. New shift or Load replaces unsaved progress. The GUI uses a shorter introduction and ending. Fertilizer adds five points once. The damper reduces each incoming noise increase by one. A random event follows decision five.

## External integration

[Weather data by Open-Meteo](https://open-meteo.com/) supplies Cincinnati's current temperature in Celsius to simulate the greenhouse climate. No key or credentials are required. Requests retrieves current.temperature_2m once per new shift. Below 0 or above 32 costs three points. From 18 through 27 earns five. Other temperatures have no effect. These are fictional game rules. A five-second request timeout, HTTP error, bad JSON or missing reading results in a neutral fallback. Loading never reapplies weather. Live scores vary with temperature and random events.

## Design and testing

Both interfaces call game_logic.py. models.py defines Player, Item, Fertilizer, Damper and Location. scenes.py contains ten locations. events.py picks a random effect. The GUI keeps network work off the Tkinter thread.

Run `.\.venv\Scripts\python.exe -m pytest -v`. The route tests hold the random event neutral. Integration tests mock the network and separately verify event timing, item effects, API failures and checkpoint limits. Manually verify live weather, window layout and cross-interface loading. The reference tests do not contact the real API.
