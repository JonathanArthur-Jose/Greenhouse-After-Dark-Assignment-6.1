"""Terminal version of Greenhouse After Dark."""
from game_logic import (START, MIN_POINTS, MAX_NOISE, SAVE, SUPPLIES, new_player,
    add_item, use_item, apply_choice, won, save_game, load_game, start_shift, make_decision, finished)
from game_logic import route, travel, available, collect, current_room, ITEMS
# Import external libraries to improve the game's appearance
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Create a console object to display formatted game information
console = Console()

print("_" * 50)

def display_stats(garden_points, noise_marks, oxygen):

    # Create a table to organize the player's current statistics
    table = Table(title="Greenhouse Status")

    # Create the headings for each column
    table.add_column("Statistic", style="cyan")
    table.add_column("Current Value", justify="center")
    table.add_column("Status", justify="center")

    # Determine whether the player has enough garden points
    if garden_points >= MIN_POINTS:
        garden_status = "[green]Healthy[/green]"
    else:
        garden_status = "[red]Needs Improvement[/red]"

    # Determine whether the player is making too much noise
    if noise_marks <= MAX_NOISE:
        noise_status = "[green]Safe[/green]"
    else:
        noise_status = "[red]Danger[/red]"

    # Add the player's garden points to the table
    table.add_row(
        "Garden Points",
        str(garden_points),
        garden_status
    )

    # Add the player's noise marks to the table
    table.add_row(
        "Noise Marks",
        str(noise_marks),
        noise_status
    )

    status = "Empty" if oxygen == 0 else "Low" if oxygen <= 25 else "Stable"
    table.add_row("Oxygen", f"{oxygen}%", status)
    # Display the completed table
    console.print(table)

    # Warn the player if their garden points are too low
    if garden_points < MIN_POINTS:
        console.print(
            f"[yellow]Reach {MIN_POINTS} points by the end.[/yellow]"
        )

    # Warn the player if they are making too much noise
    if noise_marks > MAX_NOISE:
        console.print(
            "[bold red]YOU MIGHT WANT TO BE MORE QUIET![/bold red]"
        )

print("_" * 50)

def display_title():

    # Create a formatted title screen using the Rich library
    title = Panel(
        "[bold green]GREENHOUSE AFTER DARK[/bold green]\n\n"
        "[cyan]Space Station: Eden's Wake[/cyan]\n"
        "[yellow]Oxygen Garden Survival Adventure[/yellow]\n\n"
        "[white]Let the Adventure Begin![/white]",

        title="MS539 - Assignment 7.1",
        border_style="green",
        expand=False
    )

    # Display the title panel
    console.print(title)

    
def display_introduction():
    print("") #THIS PROVIDES A BLANK LINE BETWEEN EACH "PRINT" 
    print("INTRODUCTION: Greenhouse After Dark")# LETS PRINT THE OUT THE INTRODUCTION TO THE SIM
    print("") 
    print("DATE: 11/18/2189")

    print("TIME: 2:15 AM")

    print("")
    print("LOCATION: The Greenhouse")
    print("")
    input("\nPress Enter to continue...")
    print("_" * 50)
    print("""
You are halfway through your first overnight maintenance shift when your wrist monitor vibrates.
""")# i am making a print statement that will print out the text in the triple quotes.  
    input("\nPress Enter to continue...")

    print("_" * 50)
    print("""
"OXYGEN OUTPUT FALLING. GREENHOUSE SECTOR 7 REQUIRES IMMEDIATE ATTENTION!"
""")

    input("\nPress Enter to continue...")
    print("_" * 50)
    print("""
The crew is asleep. Beneath the station, Vespara turns slowly past the observation windows.
There is nothing breathable down there. 
Until morning, everyone aboard Eden’s Wake depends on what grows behind one greenhouse door.
""")

    input("\nPress Enter to continue...")
    print("_" * 50)
    print("""
Condensation streaks the inside of the glass. Through it, you see overturned pots, wilted flowers, and the corner of a fertilizer bag disappearing beneath a workbench. You wait for whatever took it to come out. It doesn’t.
""")

    input("\nPress Enter to continue...")
    print("_" * 50)
    print("""
The night-shift botanist is missing. Her coat still hangs beside the entrance. On the greenhouse computer, the instruction KEEP ALL GROW LIGHTS ON has been crossed out in grease pencil. Beneath it, in the botanist’s handwriting, are six words.
""")

    input("\nPress Enter to continue...")
    print("_" * 50)
    print("""

THAT IS WHAT STARTED THE WHOLE THING!
""")

    input("\nPress Enter to continue...")
    print("_" * 50)
    print("""
Under the lamps, a black vine has wound itself around an irrigation pipe. Pale flowers lean out of their bed. Broad silver leaves hang across the walkway, their undersides lined with tiny hooked spines. Fresh soil lies in a neat pile beneath a ventilation grate. Someone has left handwritten notes at the workstations. The last one is taped over the intercom.

Keep your footsteps soft. Silence your wrist monitor. If a flower turns toward you, stop moving. Whatever you hear from the ventilation shaft, do not answer.

The door seals behind you. Somewhere among the plants, the fertilizer bag rustles again.

Then your wrist monitor begins to beep.

""")

    input("\nPress Enter to continue...")
    print("_" * 50)

    print("\n\n THIS IS THE END OF THE INTRODUCTION TO THE SIM. MORE CONTENT TO FOLLOW. \n\n")

    input("\nPress Enter to END SIMULATION INTRODUCTION...")
    print("_" * 50)

def display_game_directions():
    print("Oxygen starts at 100%. Each turn costs 5. Best repairs add 10, damage costs 15 more. Zero ends the shift.")
    print(f"Start with {START} Garden Points and 0 Noise Marks.")
    print(f"Win with at least {MIN_POINTS} Garden Points and no more than {MAX_NOISE} Noise Marks.")
    print("Choose A, B or C for each of ten scenes. Repairs score +5 or +3. Damage costs 4.")
    print("Each choice adds 0 to 2 noise. Fertilizer gives +5 once. A damper reduces each new noise by 1.")
    print("_" * 50)
def get_player_choice():
    # Keep asking until the player enters one of the three choices.
    while True:
        user_choice = input("Please enter your choice (A, B, or C): ").strip().upper()

        if user_choice in ("A", "B", "C"):
            return user_choice

        print("Invalid choice. Please enter A, B, or C.")
        print("_" * 100)
def display_ending(state):
    garden_points, noise_marks = state["garden_points"], state["noise_marks"]
    display_stats(garden_points, noise_marks, state["oxygen"])
    if state["oxygen"] == 0:
        print("GAME OVER - Oxygen depleted. Emergency evacuation ordered.")
        return
    if won(garden_points, noise_marks):
        print("YOU WIN! The Morning Handoff")
        print("""
    At 6:04 a.m., the needle on the crew-side oxygen gauge climbs above
    the grease-pencil mark. For the first time tonight, you see clear
    glass where someone wiped away the condensation hours ago. Beyond
    it, a crew member walks past carrying coffee, unaware that the air
    reaching her bunk nearly stopped.

    The botanist joins you at the observation window. She has a strip
    of black vine caught in her bootlace and a maintenance report to
    fill out. She writes "oxygen delivery restored," then pauses at
    the line for missing supplies.

    At your feet, the smallest digger backs out of the tunnel, tugging
    the empty scoop behind it. The scoop is too wide for the grate.
    It turns the scoop sideways, pulls it through, and heads back
    underground.

    You take the pencil and write, "One scoop returned. Leave it by
    the grate."
    """)

    else:
        print("\nGAME OVER")
        print("One Bed Left")
        print("""
        At 6:04 a.m., your wrist monitor vibrates with the evacuation order.
        """)

        # Explain each reason the player lost.
        if garden_points < MIN_POINTS:
            print("The surviving beds can't produce enough oxygen for the crew.")

        if noise_marks > MAX_NOISE:
            print("""
        The sound-seeking flowers have stretched across the delivery grille,
        dragging hooked silver leaves with them. Clearing those hooks will
        take longer than the reserve allows.
        """)



        print("""
        Emergency lights guide everyone to the shuttle. Its cabin has
        enough oxygen to hold the crew while Eden's Wake shuts down the
        failing sector. From the shuttle window, you watch the greenhouse
        lamps go out one row at a time.

        The botanist straps a small planter into the seat beside yours.
        A single pale flower grows on top. Below it, inside an opaque
        sample box, a black vine has already put down one white root.

        Something under the seat scratches twice. A chewed fertilizer
        pellet rolls against your boot.

        You pick it up, find the little hole beside the root, and quietly
        put it where it belongs.
        """)


def play(state, path=SAVE, rng=None):
    while not finished(state):
        print("Next scene", state["next_scene"], "| Supplies", state["inventory"])
        print(current_room(state).name, "| Oxygen", state["oxygen"], "%")
        destination = route(state)
        if destination:
            print("Type go to visit", destination.name, "once (-5 oxygen), or Enter to stay.")
        pickup = available(state)
        if pickup:
            print("Found", pickup, "-", ITEMS[pickup].description, "Type take to collect.")
        action = input("Enter to play, take, item name, or save: ").strip().lower()
        if action == "go":
            if not travel(state):
                print("No available route or insufficient oxygen.")
            continue
        if action == "take":
            print("Collected." if collect(state) else "Nothing to collect.")
            continue
        if action == "save":
            try:
                save_game(state, path)
            except OSError as error:
                print("Could not save.", error)
                continue
            print("Saved.")
            return
        if action:
            print("Used." if use_item(state, action) else "Unavailable.")
            continue
        # Display the same data used by the GUI. Only make_decision advances the scene.
        room = current_room(state)
        print(room.name, room.description, sep="\n")
        display_stats(state["garden_points"], state["noise_marks"], state["oxygen"])
        for key, option in room.choices.items():
            print(key, option["text"])
        print(make_decision(state, get_player_choice(), rng))
    display_ending(state)


def main():
    display_title()
    if input("Load checkpoint? (y/N) ").strip().lower() == "y":
        state = load_game()
        if state is not None:
            play(state)
            return
        print("Missing or invalid checkpoint. Starting a new game.")
    state, report = start_shift(input("Enter your name: ").strip() or "Gardener")
    print(report)
    display_introduction()
    display_game_directions()
    play(state)


# Importing this module for testing must never launch the interactive game.
if __name__ == "__main__":
    main()
