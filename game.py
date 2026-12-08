"""Game rules for Mystery Island: The Lost Lighthouse."""

STARTING_ENERGY = 5
STARTING_LOCATION = "beach"

PATHS = {
    "beach": ["jungle"],
    "jungle": ["beach", "cave"],
    "cave": ["jungle", "old bridge"],
    "old bridge": ["cave", "lighthouse"],
    "lighthouse": ["old bridge"],
}


def new_game():
    """Return a fresh game state."""
    return {
        "energy": STARTING_ENERGY,
        "location": STARTING_LOCATION,
        "inventory": [],
        "status": "playing",
    }


def move_player(game, destination):
    """Try to move the player."""
    destination = destination.strip().lower()

    if game["status"] != "playing":
        return "This game has already ended."

    if destination not in PATHS[game["location"]]:
        return "You cannot move there!"

    if destination == "old bridge" and "rope" not in game["inventory"]:
        return "You need a rope to cross the old bridge!"

    if destination == "lighthouse" and "lantern" not in game["inventory"]:
        return "You need a lantern to restore the lighthouse beacon."

    game["location"] = destination
    game["energy"] -= 1

    if game["energy"] == 0:
        game["status"] = "lost"
        return "Your energy has run out! Game Over!"

    if destination == "lighthouse":
        game["status"] = "won"
        return "You restored the lighthouse beacon! You win!"

    if destination == "old bridge":
        return (
            "You successfully crossed the old bridge!\n"
            f"You are now at {game['location']}.\n"
            f"Energy remaining: {game['energy']}"
        )

    return (
        f"You are now at {game['location']}.\n"
        f"Energy remaining: {game['energy']}"
    )


def collect_item(game):
    """Collect the item available at the current location."""
    if game["status"] != "playing":
        return "This game has already ended."

    if game["location"] == "beach":
        item = "rope"

    elif game["location"] == "cave":
        item = "lantern"

    else:
        return "There is nothing to collect here!"

    if item in game["inventory"]:
        return f"You already have the {item}!"

    game["inventory"].append(item)

    if item == "rope":
        return "Rope has been collected!"

    return "You collected the lantern!"