# This class represents the person playing the game.
# Each player has their own statistics and inventory.

class Player:

    def __init__(self, name):

        # Store the player's name
        self.name = name

        # Every player starts with 50 garden points
        self.garden_points = 50

        # Every player starts with zero noise marks
        self.noise_marks = 0
        self.oxygen = 100  # Percentage of reserve air remaining.

        # Create an empty inventory
        self.inventory = []
        self.collected = False  # Has this room's pickup already been taken?
        self.in_service = False
        self.detour = "open"  # open, inside or spent for this scene only.

        # Determine if the damper is equipped
        self.equipped = False

        # Start the player at the first scenario
        self.next_scene = 1

    def change_oxygen(self, amount):
        # Repairs cannot overfill the tank. Damage cannot make the gauge negative.
        self.oxygen = max(0, min(100, self.oxygen + amount))

    def add_points(self, amount):

        # Increase or decrease garden points
        self.garden_points += amount

    def add_noise(self, amount):

        # Reduce incoming noise when wearing the damper
        if self.equipped:
            amount = max(0, amount - 1)

        self.noise_marks += amount

    def to_dict(self):

        # Convert the player's attributes into a dictionary
        # This allows compatibility with our existing game
        # and JSON save system.

        return {
            "name": self.name,
            "collected": self.collected,
            "in_service": self.in_service,
            "detour": self.detour,
            "oxygen": self.oxygen,
            "garden_points": self.garden_points,
            "noise_marks": self.noise_marks,
            "inventory": self.inventory.copy(),
            "equipped": self.equipped,
            "next_scene": self.next_scene
        }

    @classmethod
    def from_dict(cls, state):

        # Rebuild a player from an existing game state
        player = cls(state["name"])

        player.collected = state["collected"]
        player.in_service = state["in_service"]
        player.detour = state["detour"]
        player.oxygen = state["oxygen"]
        player.garden_points = state["garden_points"]
        player.noise_marks = state["noise_marks"]
        player.inventory = state["inventory"].copy()
        player.equipped = state["equipped"]
        player.next_scene = state["next_scene"]

        return player


    # Parent class for items found in the greenhouse

class Item:

    def __init__(self, name, description):

        # Store the item's name and description
        self.name = name
        self.description = description

    def use(self, player):

        # Child classes must define their own behavior
        raise NotImplementedError

# Fertilizer inherits from the Item class
class Fertilizer(Item):

    def __init__(self):

        # Call the parent class constructor
        super().__init__(
            "fertilizer",
            "Restores five garden points."
        )

    def use(self, player):

        # Increase the player's garden points
        player.add_points(5)
        return True

# Damper also inherits from the Item class
class Damper(Item):
    

    def __init__(self):

        super().__init__(
            "damper",
            "Reduces incoming noise."
        )

    def use(self, player):

        # Permanently equip the noise damper
        player.equipped = True
        return True

# This class represents a location inside the greenhouse
class Location:

    def __init__(self, name, description, choices):

        self.name = name
        self.description = description

        # Store available choices and their consequences
        self.choices = choices

    def get_choice(self, letter):

        # Return the selected choice if it exists
        return self.choices.get(letter.upper())



class OxygenCanister(Item):
    def __init__(self):
        super().__init__("canister", "Restore up to 25 oxygen.")

    def use(self, player):
        if player.oxygen == 100:
            return False  # Keep the canister for later.
        player.change_oxygen(25)
        return True


class RepairKit(Item):
    def __init__(self):
        super().__init__("kit", "Repair the beds for 10 garden points.")

    def use(self, player):
        player.add_points(10)
        return True


class SoundSuppressor(Item):
    def __init__(self):
        super().__init__("suppressor", "Remove up to two existing noise marks.")

    def use(self, player):
        if not player.noise_marks:
            return False
        player.noise_marks = max(0, player.noise_marks - 2)
        return True


class AccessCard(Item):
    def __init__(self):
        super().__init__("card", "Enter the service room for one emergency action.")

    def use(self, player):
        player.in_service = True
        return True
