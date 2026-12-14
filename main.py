"""Greenhouse After Dark • function-based edition."""
# Convert Python data to JSON text and back for checkpoints.
import json
# Path lets us read and write files without building paths by hand.
from pathlib import Path

# Set the starting score, minimum winning score and maximum allowed noise in that order.
START, MIN_POINTS, MAX_NOISE = 50, 50, 5
# A relative path puts the checkpoint in the folder where you run the game.
SAVE = Path("save.json")
# This tuple lists the two item names the game accepts.
SUPPLIES = ("fertilizer", "damper")


# Build a new player dictionary. Other functions call this dictionary state.
def new_player(name):
    # Store the name, starting totals and empty bag. Start at scene 1 without equipment.
    return dict(name=name, garden_points=START, noise_marks=0, inventory=[],
                equipped=False, next_scene=1)


# Try to put one supply in the bag and report whether it worked.
def add_item(state, item):
    # Reject unknown names and items already in the bag.
    if item not in SUPPLIES or item in state["inventory"]:
        # False tells the caller that nothing was added.
        return False
    # An equipped damper is already owned even though it left the bag.
    if item == "damper" and state["equipped"]:
        # Stop before adding a second damper.
        return False
    # append adds one item to the end of the player's list.
    state["inventory"].append(item)
    # True tells the caller that the transfer succeeded.
    return True


# Spend one item from the bag and apply its effect to the same player.
def use_item(state, item):
    # Both ownership and a recognized name are required.
    if item not in state["inventory"] or item not in SUPPLIES:
        # Leave the player unchanged if either check failed.
        return False
    # Remove the item once so it cannot be used twice.
    state["inventory"].remove(item)
    # Fertilizer works immediately.
    if item == "fertilizer":
        # += adds five to the existing score and stores the result.
        state["garden_points"] += 5
    # The only other allowed item is the damper.
    else:
        # Remember that the damper is active for future choices.
        state["equipped"] = True
    # Both successful paths return True.
    return True


# Update the player's totals in place after one decision.
def apply_choice(state, points, noise):
    # Negative points subtract from the score. Positive points increase it.
    state["garden_points"] += points
    # int turns True into 1 and False into 0. max keeps the new noise at or above zero.
    added = max(0, noise - int(state["equipped"]))
    # Add only the noise that gets past the damper.
    state["noise_marks"] += added
    # The f-string inserts the actual penalty into the message.
    print(f"Noise +{added}")


# Check the two winning conditions without changing the player.
def won(points, noise):
    # Both comparisons must pass. Exactly 50 points and 5 noise counts as a win.
    return points >= MIN_POINTS and noise <= MAX_NOISE


# Write a checkpoint. Tests can supply their own path instead of using save.json.
def save_game(state, path=SAVE):
    # Accept a filename string or a Path object.
    path = Path(path)
    # Change only the extension so the temporary file sits beside the checkpoint.
    temp = path.with_suffix(".tmp")
    # dumps formats the dictionary as readable JSON. UTF-8 preserves names with accents.
    temp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    # Move the completed temporary file into the checkpoint's place.
    temp.replace(path)


# Return a validated player dictionary or None if the save cannot be used.
def load_game(path=SAVE):
    # Try reading the file and decoding its contents together.
    try:
        # read_text gets the file contents. loads converts the JSON into Python values.
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    # Handle file access errors and invalid text or JSON.
    except (OSError, ValueError):
        # None signals that there is no usable checkpoint.
        return None
    # Compare the saved field names with a fresh player to catch missing or extra keys.
    if not isinstance(data, dict) or data.keys() != new_player("").keys():
        # Reject the wrong structure before looking up individual fields.
        return None
    # Require text for the name and a real True or False value for equipment.
    if not isinstance(data["name"], str) or type(data["equipped"]) is not bool:
        # Stop if either field has the wrong type.
        return None
    # Check each inclusive range. Ten decisions allow 10 to 105 points, including fertilizer.
    for key, low, high in [("garden_points", 10, 105), ("noise_marks", 0, 20),
                           ("next_scene", 1, 11)]:
        # Require integers within the limits. Scene 11 means all ten decisions are complete.
        if type(data[key]) is not int or not low <= data[key] <= high:
            # Reject corrupted scores or an impossible scene number.
            return None
    # Give the inventory a shorter local name for the remaining checks.
    items = data["inventory"]
    # Check for a list first. any stops at the first unrecognized supply.
    if not isinstance(items, list) or any(i not in SUPPLIES for i in items):
        # Refuse invalid inventory data.
        return None
    # A set drops duplicates. Also reject a damper stored in two places at once.
    if len(items) != len(set(items)) or (data["equipped"] and "damper" in items):
        # Do not resume a game with conflicting item ownership.
        return None
    # All checks passed. Give the caller the restored state.
    return data


# Show the live totals and warn about either condition that could cause a loss.
def display_stats(garden_points, noise_marks):
    # Insert the current score into the status line.
    print(f"Current Garden Points: {garden_points}")
    # Check whether the score is below the winning minimum.
    if garden_points < MIN_POINTS:
        # Tell the player the target while they still have the score in view.
        print(f"Reach {MIN_POINTS} points by the end.")
    # Show accumulated noise, including previous scenes.
    print(f"Current Noise Marks: {noise_marks}")
    # Exactly five is allowed, so warn only above the limit.
    if noise_marks > MAX_NOISE:
            # Display the warning inside the noise check.
            print("YOU MIGHT WANT TO BE MORE QUIET!")
  
# Print the opening banner before the load prompt.
def display_title():
    # Draw the top border.
    print("=====================================================")
    # Display the title between the borders.
    print("             LET THE ADVENTURE BEGIN                 ")
    # Finish the banner.
    print("=====================================================")
# Present the story in sections so the player controls the reading pace.
def display_introduction():
    # Leave a blank line for readability.
    print("") 
    # Label the introduction.
    print("INTRODUCTION: Greenhouse After Dark")
    # Leave a blank line for readability.
    print("") 
    # Establish the fictional date.
    print("DATE: 11/18/2189")

    # Show the time of the night shift.
    print("TIME: 2:15 AM")

    # Leave a blank line for readability.
    print("")
    # Identify the starting location.
    print("LOCATION: The Greenhouse")
    # Leave a blank line for readability.
    print("")
    # Pause until the player presses Enter.
    input("\nPress Enter to continue...")
    # Repeat the underscore 100 times to separate story pages.
    print("_" * 100)
    # Print this story page with its original line breaks.
    print("""
You are halfway through your first overnight maintenance shift when your wrist monitor vibrates.
""")# i am making a print statement that will print out the text in the triple quotes.  
    # Pause until the player presses Enter.
    input("\nPress Enter to continue...")

    # Repeat the underscore 100 times to separate story pages.
    print("_" * 100)
    # Print this story page with its original line breaks.
    print("""
"OXYGEN OUTPUT FALLING. GREENHOUSE SECTOR 7 REQUIRES IMMEDIATE ATTENTION!"
""")

    # Pause until the player presses Enter.
    input("\nPress Enter to continue...")
    # Repeat the underscore 100 times to separate story pages.
    print("_" * 100)
    # Print this story page with its original line breaks.
    print("""
The crew is asleep. Beneath the station, Vespara turns slowly past the observation windows.
There is nothing breathable down there. 
Until morning, everyone aboard Eden’s Wake depends on what grows behind one greenhouse door.
""")

    # Pause until the player presses Enter.
    input("\nPress Enter to continue...")
    # Repeat the underscore 100 times to separate story pages.
    print("_" * 100)
    # Print this story page with its original line breaks.
    print("""
Condensation streaks the inside of the glass. Through it, you see overturned pots, wilted flowers, and the corner of a fertilizer bag disappearing beneath a workbench. You wait for whatever took it to come out. It doesn’t.
""")

    # Pause until the player presses Enter.
    input("\nPress Enter to continue...")
    # Repeat the underscore 100 times to separate story pages.
    print("_" * 100)
    # Print this story page with its original line breaks.
    print("""
The night-shift botanist is missing. Her coat still hangs beside the entrance. On the greenhouse computer, the instruction KEEP ALL GROW LIGHTS ON has been crossed out in grease pencil. Beneath it, in the botanist’s handwriting, are six words.
""")

    # Pause until the player presses Enter.
    input("\nPress Enter to continue...")
    # Repeat the underscore 100 times to separate story pages.
    print("_" * 100)
    # Print this story page with its original line breaks.
    print("""

THAT IS WHAT STARTED THE WHOLE THING!
""")

    # Pause until the player presses Enter.
    input("\nPress Enter to continue...")
    # Repeat the underscore 100 times to separate story pages.
    print("_" * 100)
    # Print this story page with its original line breaks.
    print("""
Under the lamps, a black vine has wound itself around an irrigation pipe. Pale flowers lean out of their bed. Broad silver leaves hang across the walkway, their undersides lined with tiny hooked spines. Fresh soil lies in a neat pile beneath a ventilation grate. Someone has left handwritten notes at the workstations. The last one is taped over the intercom.

Keep your footsteps soft. Silence your wrist monitor. If a flower turns toward you, stop moving. Whatever you hear from the ventilation shaft, do not answer.

The door seals behind you. Somewhere among the plants, the fertilizer bag rustles again.

Then your wrist monitor begins to beep.

""")

    # Pause until the player presses Enter.
    input("\nPress Enter to continue...")
    # Repeat the underscore 100 times to separate story pages.
    print("_" * 100)

    # Separate the final story page from the rules.
    print("\n\n THIS IS THE END OF THE INTRODUCTION TO THE SIM. MORE CONTENT TO FOLLOW. \n\n")

    # Pause until the player presses Enter.
    input("\nPress Enter to END SIMULATION INTRODUCTION...")
    # Repeat the underscore 100 times to separate story pages.
    print("_" * 100)
# Explain the rules using the same values the game checks.
def display_game_directions():
    # Read START directly so the displayed score matches a new player.
    print(f"Start with {START} Garden Points and 0 Noise Marks.")
    # Use both winning limits in the instructions.
    print(f"Win with at least {MIN_POINTS} Garden Points and no more than {MAX_NOISE} Noise Marks.")
    # Explain the three possible score changes.
    print("Choose A, B or C for each of ten scenes. Repairs score +5 or +3. Damage costs 4.")
    # Explain how supplies affect points and noise.
    print("Each choice adds 0 to 2 noise. Fertilizer gives +5 once. A damper reduces each new noise by 1.")


# Return one validated uppercase letter for any scene.
def get_player_choice():
    # Repeat until a valid answer reaches return.
    while True:
        # strip removes surrounding spaces. upper turns a lowercase answer into a capital.
        user_choice = input("Please enter your choice (A, B, or C): ").strip().upper()

        # Check the whole answer against the three allowed strings.
        if user_choice in ("A", "B", "C"):
            # Return the valid letter and immediately leave the loop.
            return user_choice

        # Invalid answers reach this message before the loop asks again.
        print("Invalid choice. Please enter A, B, or C.")

# Run scene 1 and update the same player dictionary.
def display_Scenario_1(state):
    # Identify the current scene.
    print("Scenario 1 — Something Heard You")
    # Display the situation and clue.
    print("""
    The pale flower nearest the entrance turns toward your wrist. Its stem lengthens with each beep, slowly lifting itself over the edge of the planter.
    A much larger shadow shifts behind it.
    Your monitor has a silent-alert setting. Reaching it will take a few seconds.
    Night-shift note — “Movement is easiest to hide when nothing can hear where it starts.”
    """)
    
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])
    
    # Show option A before asking for input.
    print("A. Hold still and carefully switch the monitor to silent alerts.")
    # Show option B before asking for input.
    print("B. Press the monitor into your sleeve until the alert finishes.")
    # Show option C before asking for input.
    print("C. Shout for the botanist and run toward the computer.")

    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option A. +5 Garden Points!
        The beeping stops. The flower searches the empty air, then settles. The larger shadow remains behind the planting bed.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by +3 and request 1 noise before any damper reduction.
        apply_choice(state, 3, 1)
        # Describe the result of this decision.
        print("""
        You chose option B. +3 Garden Points!
        The sound becomes faint enough to slow the flower. You slip past, but its stem has already pulled several seedlings from their tray.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option C. −4 Garden Points!
        Flowers stretch across the aisle toward your voice. Something heavy moves with them, striking a shelf and blocking your easiest route back.
        """)




# Run scene 2 and update the same player dictionary.
def display_Scenario_2(state):
    # Identify the current scene.
    print("Scenario 2 — The Wrong Instructions")
    # Display the situation and clue.
    print("""
    The computer recommends increasing the light over the black vine. Beneath the brightest lamp, its coils are crushing a water pipe. In a shadow behind the planter, another section grows loose and healthy.
    A small opaque cover sits beside the bed.
    Night-shift note — “Blackvine grows in darkness. Light makes it grip whatever supports it. Shade the entire runner before touching the pipe.”
    """)
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])
    
    # Show option A before asking for input.
    print("A. Increase the lamp brightness, following the computer’s recommendation.")
    # Show option B before asking for input.
    print("B. Fit the opaque cover over the vine and its exposed runners.")
    # Show option C before asking for input.
    print("C. Wrap a dark cloth around the most tightly wound section.")

    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option A. -4 Garden Points!
        The vine contracts sharply. A pipe connection splits, sending water across the floor and reducing irrigation pressure.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option B. +5 Garden Points!
        The coils gradually loosen. Water moves through the pipe again, and the vine begins opening its folded leaves.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by +3 and request 1 noise before any damper reduction.
        apply_choice(state, 3, 1)
        # Describe the result of this decision.
        print("""
        You chose option C. +3 Garden Points!
        That section releases enough pressure for a trickle of water, but the uncovered runners keep gripping the equipment.
        """)


# Run scene 3 and update the same player dictionary.
def display_Scenario_3(state):
    # Identify the current scene.
    print("Scenario 3 — The Silver Passage")
    # Display the situation and clue.
    print("""
    The shortest route to the supply cabinet passes beneath broad silver leaves. Your light catches tiny hooks along their undersides. A scrap of the botanist’s sleeve hangs from one.
    You spot a long planting tool beside the walkway.
    Night-shift note — “Silverhook catches anything dragged against its spines. Support the stem from above and lift slowly. Never pull caught fabric straight back.”
    """)
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])

    # Show option A before asking for input.
    print("A. Take the narrow maintenance route around the bed.")
    # Show option B before asking for input.
    print("B. Push through and pull free if anything catches.")
    # Show option C before asking for input.
    print("C. Use the planting tool to lift the stems into their overhead supports.")

    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by +3 and request 0 noise before any damper reduction.
        apply_choice(state, 3, 0)
        # Describe the result of this decision.
        print("""
        You chose option A. +3 Garden Points!
        You reach the cabinet safely, though the detour delays work on the failing plants. The main walkway remains blocked.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option B. -4 Garden Points!
        A hook catches your sleeve. Your struggle shakes the whole bed, tears several leaves, and draws a pale flower toward your breathing.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option C. +5 Garden Points!
        You clear the passage without touching the hooked undersides. The route stays open for the rest of your work.
        """)


# Run scene 4 and update the same player dictionary.
def display_Scenario_4(state):
    # Identify the current scene.
    print("Scenario 4 — The Fertilizer Thief")
    # Display the situation and clue.
    print("""
    Behind the supply cabinet, you find the missing fertilizer bag.
    A small six-legged creature is chewing a pellet. It deposits fine, dark material beside a root, then reaches for another. Several smaller creatures wait inside a service tunnel.
    The creature notices you and freezes.
    Night-shift note — “Soil diggers process the fertilizer before the plants can use it safely. Leave measured portions. They will carry away everything you give them.”
    """)
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])

    # Show option A before asking for input.
    print("A. Leave one measured portion at the tunnel and secure the remaining bag.")
    # Show option B before asking for input.
    print("B. Chase the creatures away and pour raw fertilizer into the beds.")
    # Show option C before asking for input.
    print("C. Collect some processed soil and place it around the weakest plant.")

    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option A. +5 Garden Points!
        The diggers resume their work, spreading processed nutrients around the roots while the main supply stays protected.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option B. -4 Garden Points!
        Concentrated pellets damage the delicate roots. The diggers retreat, leaving the remaining fertilizer unprocessed.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by +3 and request 0 noise before any damper reduction.
        apply_choice(state, 3, 0)
        # Describe the result of this decision.
        print("""
        You chose option C. +3 Garden Points!
        That plant improves, but the other beds still need a reliable supply of nutrients.
        """)


# Run scene 5 and update the same player dictionary.
def display_Scenario_5(state):
    # Identify the current scene.
    print("Scenario 5 — The Voice in the Shaft")
    # Display the situation and clue.
    print("""
    “Please. I’m hurt.”
    The voice comes through the ventilation grille beside your head.
    “Come closer.”
    It sounds like the botanist, but the words repeat with exactly the same pauses. Beneath the grille, you find a second note pressed into damp soil.
    Night-shift note — “The hollowstalk copies voices. Its hunting tendril follows a reply through the duct. It carries the same sweet smell as the unopened flowers. Stay away from the opening.”
    """)
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])
    # Show option A before asking for input.
    print("A. Whisper that you are coming and look inside.")
    # Show option B before asking for input.
    print("B. Remain silent and close the local duct shutter using the lever beside the wall.")
    # Show option C before asking for input.
    print("C. Keep silent and retreat around the far side of the planting beds.")
    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option A. -4 Garden Points!
        A dark tendril snaps through the grille toward your voice. You stumble back, knocking over a nutrient container as it sweeps the floor.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option B. +5 Garden Points!
        The shutter isolates the side duct while leaving the main ventilation route open. Something presses against the metal, then withdraws.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by +3 and request 0 noise before any damper reduction.
        apply_choice(state, 3, 0)
        # Describe the result of this decision.
        print("""
        You chose option C. +3 Garden Points!
        You avoid the tendril, but the open duct remains a hazard near the control station.
        """)


# Run scene 6 and update the same player dictionary.
def display_Scenario_6(state):
    # Identify the current scene.
    print("Scenario 6 — A Hand Behind the Glass")
    # Display the situation and clue.
    print("""
    A hand moves behind the irrigation-room window.
    The botanist is inside, wearing an emergency breathing mask. A blackvine runner has grown around the sliding door mechanism. She points toward a blackout curtain hanging beside the frame.
    You draw a circle on the fogged glass. She draws a square beside it and points at the curtain again.
    Night-shift note — “The irrigation door has a manual release. Shade the runner first. The motor will damage the pipe if it pulls against a tightened vine.”
    """)
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])
    
    # Show option A before asking for input.
    print("A. Cover the whole runner, wait for it to loosen, and use the manual release.")
    # Show option B before asking for input.
    print("B. Activate the powered emergency opening.")
    # Show option C before asking for input.
    print("C. Shade one section and ease the door open just far enough for her to pass.")

    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option A. +5 Garden Points!
        The door opens. The botanist steps out and shows you which pipe supplies the shared root beds before retreating to the protected service alcove.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option B. -4 Garden Points!
        The motor tears the runner from its support, damaging a nearby water connection. The botanist squeezes through the gap, but irrigation pressure drops further.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by +3 and request 0 noise before any damper reduction.
        apply_choice(state, 3, 0)
        # Describe the result of this decision.
        print("""
        You chose option C. +3 Garden Points!
        You free the botanist, though the remaining runner keeps the door mechanism partly trapped. She moves to the service alcove to recover.
        """)


# Run scene 7 and update the same player dictionary.
def display_Scenario_7(state):
    # Identify the current scene.
    print("Scenario 7 — Choosing the Right Neighbors")
    # Display the situation and clue.
    print("""
    At the central planting bench, you find a field sketch and a failed experiment.
    In the failed bed, silverhook leaves have caught the pale flowers’ stems. Beside it, a healthy sample has pale flowers above an enclosed blackvine root chamber.
    Night-shift note — “Pale flowers need upper light and shed nutrient-rich husks. Blackvine uses those husks in a dark lower bed. Keep silverhook separate. Leave a passage for the soil diggers.”
    """)
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])
    # Show option A before asking for input.
    print("A. Keep the flowers and vine in separate beds and transfer a handful of husks.")
    # Show option B before asking for input.
    print("B. Put silverhook between the flowers and vine to provide shade.")
    # Show option C before asking for input.
    print("C. Place the flowers above a fully shaded vine chamber, with a husk channel and access for the diggers.")

    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by +3 and request 0 noise before any damper reduction.
        apply_choice(state, 3, 0)
        # Describe the result of this decision.
        print("""
        You chose option A. +3 Garden Points!
        The vine receives a small feeding, but continued care will require someone to transfer the nutrients manually.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option B. -4 Garden Points!
        The flowers turn toward a distant pump, dragging their stems across the hooks. Several blossoms tear away.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option C. +5 Garden Points!
        Light reaches the flowers, nutrients reach the vine, and the diggers maintain the shared soil. Oxygen output begins recovering.
        """)


# Run scene 8 and update the same player dictionary.
def display_Scenario_8(state):
    # Identify the current scene.
    print("Scenario 8 — The Sweet Smell")
    # Display the situation and clue.
    print("""
    The air beside the central bed smells increasingly sweet.
    Behind a hanging screen, a tall hollowstalk has wrapped itself around a nutrient return line. Its open mouth resembles a flower until the inside contracts.
    In the planter below it, the soil is almost dry. A disconnected drip hose lies just out of reach.
    Night-shift note — “A dry hollowstalk searches beyond its enclosure. Restore the marked drip line from behind the barrier. When the scent fades and the mouth closes, lower the containment screen.”
    """)
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])
    # Show option A before asking for input.
    print("A. Strike the stalk with a tool until it releases the pipe.")
    # Show option B before asking for input.
    print("B. Reconnect the marked hose with the long tool, wait behind the barrier, and lower the screen when the mouth closes.")
    # Show option C before asking for input.
    print("C. Lower the screen immediately and keep your distance.")

    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option A. -4 Garden Points!
        The impact brings its tendril around toward you. You escape behind the screen, but it tears the return line loose as it follows.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option B. +5 Garden Points!
        Water reaches the dry roots. The tendril withdraws, the smell fades, and the screen keeps the plant inside its enclosure.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by +3 and request 0 noise before any damper reduction.
        apply_choice(state, 3, 0)
        # Describe the result of this decision.
        print("""
        You chose option C. +3 Garden Points!
        The barrier limits the plant’s reach, but the thirsty stalk continues pulling against the nutrient line.
        """)


# Run scene 9 and update the same player dictionary.
def display_Scenario_9(state):
    # Identify the current scene.
    print("Scenario 9 — Air for the Crew")
    # Display the situation and clue.
    print("""
    The greenhouse oxygen gauge climbs, but your wrist monitor still reports a shortage in the sleeping quarters.
    The delivery damper is nearly closed.
    Its powered test lever would open it instantly. Beside it is a manual wheel with a padded grip.
    Night-shift note — “Open gradually. A sudden draft bends the pale flowers into the grille. Watch the greenhouse and crew-side gauges together.”
    """)
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])
    # Show option A before asking for input.
    print("A. Slowly turn the manual wheel until both gauges begin rising.")
    # Show option B before asking for input.
    print("B. Open the damper a little and leave it there.")
    # Show option C before asking for input.
    print("C. Pull the powered test lever.")

    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option A. +5 Garden Points!
        Fresh air moves into the station without disturbing the plants. The crew-side warning changes from critical to recovering.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by +3 and request 0 noise before any damper reduction.
        apply_choice(state, 3, 0)
        # Describe the result of this decision.
        print("""
        You chose option B. +3 Garden Points!
        Some oxygen reaches the crew, but the restricted opening prevents full delivery.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option C. -4 Garden Points!
        The damper slams open. A sudden draft bends flowers against the grille, obstructing the airflow you were trying to restore.
        """)


# Run scene 10 and update the same player dictionary.
def display_Scenario_10(state):
    # Identify the current scene.
    print("Scenario 10 — The Morning Cycle")
    # Display the situation and clue.
    print("""
    At 5:59 a.m., the computer prepares to restore its original daytime program.
    Every grow lamp will switch on. The fertilizer dispenser will empty a full tray. The greenhouse speakers will play the morning announcement.
    You have one final decision.
    Night-shift note — “Check what the system will do after you leave. Save the settings before the countdown ends.”
    """)
    # Show both totals before the player decides.
    display_stats(state["garden_points"], state["noise_marks"])
    # Show option A before asking for input.
    print("A. Delay the morning cycle for one hour and leave instructions for the day crew.")
    # Show option B before asking for input.
    print("B. Accept the original program because it is labeled ‘recommended.’")
    # Show option C before asking for input.
    print("C. Save separate lighting zones, measured fertilizer portions, the hollowstalk drip schedule, and silent alerts.")
    
    # Wait for a valid letter and store it for the checks below.
    user_choice = get_player_choice()

    # Run this outcome only for option A.
    if user_choice == "A":
        # Change the score by +3 and request 0 noise before any damper reduction.
        apply_choice(state, 3, 0)
        # Describe the result of this decision.
        print("""
        You chose option A. +3 Garden Points!
        You gain time, but the harmful settings remain stored and still need to be replaced.
        """)
    # Run this outcome only for option B.
    elif user_choice == "B":
        # Change the score by -4 and request 2 noise before any damper reduction.
        apply_choice(state, -4, 2)
        # Describe the result of this decision.
        print("""
        You chose option B. -4 Garden Points!
        Lights flood the vine beds, the dispenser rattles, and the flowers turn toward the announcement speakers. The repaired garden begins to struggle again.
        """)
    # Run this outcome only for option C.
    elif user_choice == "C":
        # Change the score by +5 and request 0 noise before any damper reduction.
        apply_choice(state, 5, 0)
        # Describe the result of this decision.
        print("""
        You chose option C. +5 Garden Points!
        The flowers receive light while the vines remain shaded. Water and nutrients reach the correct beds. The morning cycle begins quietly.
        """)


# Choose the ending after all ten decisions and explain any loss.
def display_ending(state):
    # Unpack the two saved values into shorter local names.
    garden_points, noise_marks = state["garden_points"], state["noise_marks"]
    # Show the final totals before announcing the result.
    display_stats(garden_points, noise_marks)
    # Ask won to check both limits together.
    if won(garden_points, noise_marks):
        # Announce that the garden survived.
        print("YOU WIN! The Morning Handoff")
        # Print the successful ending as one multiline string.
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

    # At least one winning condition failed.
    else:
        # Start the loss message on a fresh line.
        print("\nGAME OVER")
        # Name the losing ending.
        print("One Bed Left")
        # Introduce the evacuation order.
        print("""
        At 6:04 a.m., your wrist monitor vibrates with the evacuation order.
        """)

        # Check the score separately so both loss reasons can appear.
        if garden_points < MIN_POINTS:
            # Explain how a low score affects the crew.
            print("The surviving beds can't produce enough oxygen for the crew.")

        # Check noise even when the score also caused a loss.
        if noise_marks > MAX_NOISE:
            # Describe the consequences of excess noise.
            print("""
        The sound-seeking flowers have stretched across the delivery grille,
        dragging hooked silver leaves with them. Clearing those hooks will
        take longer than the reserve allows.
        """)



        # Finish the evacuation story regardless of which limit failed.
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


# Store the ten functions in order. Without parentheses they wait until play calls them.
SCENES = (
    display_Scenario_1,
    display_Scenario_2,
    display_Scenario_3,
    display_Scenario_4,
    display_Scenario_5,
    display_Scenario_6,
    display_Scenario_7,
    display_Scenario_8,
    display_Scenario_9,
    display_Scenario_10,
)


# Run the supply menu and scenes from the player's current checkpoint.
def play(state, path=SAVE):
    # Keep going while another scene exists.
    while state["next_scene"] <= len(SCENES):
        # Show the upcoming scene number and supplies still available.
        print("Next scene", state["next_scene"], "| Supplies", state["inventory"])
        # Normalize the command. Pressing Enter alone produces an empty string.
        action = input("Enter to play, fertilizer, damper, or save to save and quit: ").strip().lower()
        # Handle saving before checking for item names.
        if action == "save":
            # Keep the game running if writing the checkpoint fails.
            try:
                # Save the current scene number before playing it.
                save_game(state, path)
            # Catch file errors such as a folder that cannot be written to.
            except OSError as error:
                # Show the operating system's explanation.
                print("Could not save.", error)
                # Return to the menu without losing the current session.
                continue
            # Confirm success only after the file was written.
            print("Saved.")
            # Exit play without triggering the ending.
            return
        # A nonempty command here is an attempt to use an item.
        if action:
            # Call use_item once and choose a message based on its True or False result.
            print("Used." if use_item(state, action) else "Unavailable.")
            # Reopen the menu so using an item never skips a scene.
            continue
        # Subtract one to select the right function, then pass it the player dictionary.
        SCENES[state["next_scene"] - 1](state)
        # Advance only after the scene has accepted a valid choice.
        state["next_scene"] += 1
    # Leaving the loop means the final scene is complete.
    display_ending(state)


# Decide whether to resume an existing shift or create a player.
def main():
    # Show the opening banner.
    display_title()
    # Only a normalized y requests a saved game.
    if input("Load checkpoint? (y/N) ").strip().lower() == "y":
        # Try reading the default checkpoint.
        state = load_game()
        # A dictionary means the checkpoint passed validation.
        if state is not None:
            # Resume at the saved scene with existing items and scores.
            play(state)
            # Stop here so a resumed game never starts a second shift.
            return
        # Explain why the game will ask for a new name.
        print("Missing or invalid checkpoint. Starting a new game.")
    # Use Gardener when the player leaves the name blank.
    state = new_player(input("Enter your name: ").strip() or "Gardener")
    # Visit each starting supply once.
    for item in SUPPLIES:
        # Give the new player that item through the usual inventory checks.
        add_item(state, item)
    # Show the backstory for new players.
    display_introduction()
    # Explain the rules before the first decision.
    display_game_directions()
    # Hand control to the scene loop.
    play(state)


# Python sets __name__ to __main__ when you run this file directly.
if __name__ == "__main__":
    # Start the game only in that case.
    main()
