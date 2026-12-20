# Import Python's built-in random module
import random


def random_event(state, rng=None):

    # Allow tests to provide a predictable random generator
    if rng is None:
        rng = random

    # Create a list of possible greenhouse events
    events = [
        ("A rare flower has bloomed!", 3, 0),
        ("An oxygen leak was detected!", -3, 0),
        ("A ventilation fan malfunctioned!", 0, 2),
        ("The greenhouse remains stable.", 0, 0),
        ("The plants absorbed extra nutrients!", 2, 0)
    ]

    # Randomly select one event
    message, points, noise = rng.choice(events)

    # Update the player's garden points
    state["garden_points"] += points

    # Apply the damper's noise reduction
    if state["equipped"]:
        noise = max(0, noise - 1)

    # Update the player's noise marks
    state["noise_marks"] += noise

    # Return the event information to the interface
    return (
        f"{message} "
        f"Garden points: {points:+d} | Noise: {noise:+d}"
    )


