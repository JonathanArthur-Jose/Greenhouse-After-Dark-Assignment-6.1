import json
from pathlib import Path
from models import (Player, Fertilizer, Damper, OxygenCanister, RepairKit,
                    SoundSuppressor, AccessCard, Location)
from scenes import SCENES
from events import random_event
from weather_api import get_weather

START, MIN_POINTS, MAX_NOISE = 50, 50, 5
SAVE = Path("save.json")
# Only these two supplies are issued at the start of a shift.
SUPPLIES = ("fertilizer", "damper")
ITEMS = {item.name: item for item in (Fertilizer(), Damper(), OxygenCanister(),
                                     RepairKit(), SoundSuppressor(), AccessCard())}
PICKUPS = {2: "kit", 3: "suppressor", 5: "canister", 6: "card"}
SERVICE = Location("Service room", "One circuit remains powered. Choose one action, then return.", {
    "A": {"text": "Recharge the oxygen tank (+30, maximum 100)."},
    "B": {"text": "Silence the fan bank (remove up to 3 noise)."},
    "C": {"text": "Restart the irrigation pump (+4 garden points)."},
})


# Each optional room belongs to a junction. Its actions do not advance the story.
ROUTES = {
    3: Location("Airlock workshop", "A reserve line rattles behind the hatch. You have time for one job.", {
        "A": {"text": "Open the reserve line (+20 oxygen, +1 noise).", "effect": (20, 1, 0)},
        "B": {"text": "Wrap the rattling pipe (-2 noise).", "effect": (0, -2, 0)},
        "C": {"text": "Return without touching the equipment.", "effect": (0, 0, 0)}}),
    7: Location("Seed vault", "The backup battery can run the grow lamps or the air scrubber once.", {
        "A": {"text": "Power the grow lamps (+8 garden, -5 oxygen).", "effect": (-5, 0, 8)},
        "B": {"text": "Power the air scrubber (+15 oxygen).", "effect": (15, 0, 0)},
        "C": {"text": "Leave the battery on standby and return.", "effect": (0, 0, 0)}})
}


def route(state):
    if not finished(state) and not state["in_service"] and state["detour"] == "open":
        return ROUTES.get(state["next_scene"])


def travel(state):
    # Refuse a fatal trip. Entering is optional and the return is included.
    if not route(state) or state["oxygen"] <= 5:
        return False
    state["oxygen"] -= 5
    state["detour"] = "inside"
    return True


def current_room(state):
    if state["detour"] == "inside":
        return ROUTES[state["next_scene"]]
    return SERVICE if state["in_service"] else SCENES[state["next_scene"] - 1]


def available(state):
    if finished(state) or state["in_service"] or state["detour"] == "inside" or state["collected"]:
        return None
    return PICKUPS.get(state["next_scene"])


def collect(state):
    # The flag survives saving and using the item in the same room.
    name = available(state)
    if not name or not add_item(state, name):
        return False
    state["collected"] = True
    return True


def new_player(name):

    # Create a Player object
    player = Player(name)

    # Return a dictionary compatible with existing functions
    return player.to_dict()

def add_item(state, item):
    if item not in ITEMS or item in state["inventory"]:
        return False
    if item == "damper" and state["equipped"]:
        return False
    state["inventory"].append(item)
    return True

def use_item(state, item):

    # Make sure the player owns the requested item
    if finished(state) or state["in_service"] or state["detour"] == "inside" or item not in state["inventory"] or item not in ITEMS:
        return False

    # Create a player from the current game state
    player = Player.from_dict(state)

    # Each item decides whether it can help. Never consume a wasted charge.
    if not ITEMS[item].use(player):
        return False

    # Remove the used item from the inventory
    player.inventory.remove(item)

    # Update the existing game state
    state.update(player.to_dict())

    return True

def apply_choice(state, points, noise):
    state["garden_points"] += points
    # The damper never removes old noise.
    added = max(0, noise - int(state["equipped"]))
    state["noise_marks"] += added
    return added


def finished(state):
    return state["oxygen"] == 0 or state["next_scene"] > len(SCENES)


def won(points, noise, oxygen=100):
    return oxygen > 0 and points >= MIN_POINTS and noise <= MAX_NOISE


def save_game(state, path=SAVE):
    path = Path(path)
    # Replace the checkpoint only after writing the complete JSON.
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    temp.replace(path)


def load_game(path=SAVE):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    # Assignment 7.1 checkpoints predate oxygen. Give those players a full tank.
    if isinstance(data, dict):
        data.setdefault("oxygen", 100)
        data.setdefault("detour", "open")
        data.setdefault("in_service", False)
        data.setdefault("collected", False)
        if any(type(data[k]) is not bool for k in ("in_service", "collected")):
            return None
    # Reject malformed saves before using a scene number as a list index.
    if not isinstance(data, dict) or data.keys() != new_player("").keys():
        return None
    if not isinstance(data["name"], str) or type(data["equipped"]) is not bool:
        return None
    for key, low, high in [("garden_points", 4, 135), ("noise_marks", 0, 23),
                           ("oxygen", 0, 100), ("next_scene", 1, len(SCENES) + 1)]:
        if type(data[key]) is not int or not low <= data[key] <= high:
            return None
    if data["detour"] not in ("open", "inside", "spent"):
        return None
    if data["detour"] != "open" and data["next_scene"] not in ROUTES:
        return None
    if data["detour"] == "inside" and (data["in_service"] or finished(data)):
        return None
    items = data["inventory"]
    if not isinstance(items, list) or any(not isinstance(i, str) or i not in ITEMS for i in items):
        return None
    if len(items) != len(set(items)) or (data["equipped"] and "damper" in items):
        return None
    # A pickup cannot have been collected in a room that contains no item.
    if data["collected"] and data["next_scene"] not in PICKUPS:
        return None
    if data["in_service"] and (finished(data) or "card" in items or data["next_scene"] < 6):
        return None
    return data


def start_shift(name, weather=None):
    # Only a NEW shift calls this function. Loading restores the adjusted score.
    state = new_player(name)
    for item in SUPPLIES:
        add_item(state, item)
    if weather is None:
        weather = get_weather()
    state["garden_points"] += weather["points"]
    temp = weather["temperature"]
    label = "Offline" if temp is None else f"{temp} C"
    return state, f"Open-Meteo | {label} | {weather['condition']} | Garden {weather['points']:+d}"


def make_decision(state, letter, rng=None):
    # Convert the one-based scene number to a zero-based list index.
    number = state["next_scene"]
    if finished(state) or not 1 <= number <= len(SCENES):
        return None
    key = letter.strip().upper()
    choice = current_room(state).get_choice(key)
    if choice is None:
        return None  # An invalid choice costs no turn.
    if state["detour"] == "inside":
        oxygen, noise, points = choice["effect"]
        state["oxygen"] = max(0, min(100, state["oxygen"] + oxygen))
        # The damper absorbs incoming noise, never the benefit of a quiet action.
        if noise > 0 and state["equipped"]:
            noise -= 1
        state["noise_marks"] = max(0, state["noise_marks"] + noise)
        state["garden_points"] += points
        state["detour"] = "spent"  # No repeat rewards, even after reloading.
        return choice["text"] + "  Returned to " + current_room(state).name
    if state["in_service"]:
        # This detour returns to the same scene without a second event or travel fee.
        player = Player.from_dict(state)
        if key == "A":
            player.change_oxygen(30)
        elif key == "B":
            player.noise_marks = max(0, player.noise_marks - 3)
        else:
            player.add_points(4)
        player.in_service = False
        state.update(player.to_dict())
        return "Service complete. Back at " + current_room(state).name
    state["detour"] = "open"
    state["collected"] = False
    added = apply_choice(state, choice["points"], choice["noise"])
    # Resolve travel and the repair together, once per valid choice.
    player = Player.from_dict(state)
    player.change_oxygen(-5)
    if choice["points"] == 5:
        player.change_oxygen(10)
    elif choice["points"] < 0:
        player.change_oxygen(-15)
    state["oxygen"] = player.oxygen
    state["next_scene"] += 1
    message = choice["result"] + f"\nNoise added after equipment: {added}"
    # Check the scene just completed, so loading scene six cannot repeat the event.
    if number == 5 and state["oxygen"] > 0:
        message += "\n" + random_event(state, rng)
    return message + f"\nOxygen remaining: {state['oxygen']}%"
