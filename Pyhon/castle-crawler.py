"""
A text-based exploration game with multiple rooms, items, and challenges.

Covers: Variables, functions, dictionaries, lists, loops, comparisons, error handling.

274 lines total
"""

import random
import time
import os

ascii_title = r"""
                  ^
                 / \
            ^   _|.|_   ^
          _|I|  |I .|  |.|_
          \II||~~| |~~||  /
           ~\~|~~~~~~~|~/~
             \|II I ..|/
        /\    |II.    |    /\
       /  \  _|III .  |_  /  \
       |-~| /(|I.I I  |)\ |~-|
     _/(I | +-----------+ |. )\_
     \~-----/____-~-____\-----~/
      |I.III|  /(===)\  |  .. |
      /~~~-----_________---~~~\
     `##########!\-#####%!!!!!| |\
    _/###########!!\~~-_##%!!!\_/|
    \##############!!!!!/~~-_%!!!!\
     ~)#################!!!!!/~~--\_
  __ /#####################%%!!!!/ /
  \,~\-_____##############%%%!!!!\/
  /!!!!\ \ \~-_###########%%%!!!!\
 /#####!!!!!!!\~-_#######%%%!!!!!!\_
/#############!!!\#########%%%!!!!!!\
 ██████╗ █████╗ ███████╗████████╗██╗     ███████╗
██╔════╝██╔══██╗██╔════╝╚══██╔══╝██║     ██╔════╝
██║     ███████║███████╗   ██║   ██║     █████╗
██║     ██╔══██║╚════██║   ██║   ██║     ██╔══╝
╚██████╗██║  ██║███████║   ██║   ███████╗███████╗
 ╚═════╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝╚══════╝

 ██████╗██████╗  █████╗ ██╗    ██╗██╗     ███████╗██████╗
██╔════╝██╔══██╗██╔══██╗██║    ██║██║     ██╔════╝██╔══██╗
██║     ██████╔╝███████║██║ █╗ ██║██║     █████╗  ██████╔╝
██║     ██╔══██╗██╔══██║██║███╗██║██║     ██╔══╝  ██╔══██╗
╚██████╗██║  ██║██║  ██║╚███╔███╔╝███████╗███████╗██║  ██║
 ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚══╝╚══╝ ╚══════╝╚══════╝╚═╝  ╚═╝
"""

intro_text = "After a long and perilous journey you have finally reached the Castle of Carnor, seat of the ancient kingdon of Anvaard. Many treasures await inside... many secrets... many dangers.\nYou stand at the entrance, the giant wooden door is open, as if inviting any intrepid (foolish?) explorer to come inside and try to test their fortune.\nPeering inside you see a dark room, only the faint glow of a lit torch (who... or what keeps the flame going?); outside, a beautiful landscape, safety.\nYou choose to step inside."

## Format color strings
green = "\033[92m"
yellow = "\033[93m"
normal_bold = "\033[1m"
reset = "\033[0m"

# Game data structures
dungeon_map = {
    "entrance": {
        "description": "You stand at the dungeon entrance. Torches flicker on damp stone walls.",
        "exits": {"north": "hallway", "east": "armory"},
        "items": ["torch"],
        "visited": False,
    },
    "hallway": {
        "description": "A long dark hallway stretches before you. You hear dripping water. At the far end there is a door embroidered with gold and gems. The throne room is behind it",
        "exits": {"south": "entrance", "north": "throne_room", "west": "treasury"},
        "items": ["rusty_key"],
        "visited": False,
    },
    "armory": {
        "description": "Weapons line the walls, most broken or rusted beyond use.",
        "exits": {"west": "entrance"},
        "items": ["sword", "shield"],
        "visited": False,
    },
    "treasury": {
        "description": "Gold coins scatter the floor! But something guards them!",
        "exits": {"east": "hallway"},
        "items": {"gold_coins"},
        "monster": "goblin",
        "visited": False,
    },
    "throne_room": {
        "description": "An ancient throne sits empty. The exit portal shimmers behind it!",
        "exits": {"south": "hallway"},
        "items": ["crown"],
        "requires": "rusty_key",
        "visited": False,
    },
}

player = {"location": "entrance", "inventory": [], "health": 100, "score": 0}


def print_slow(text, delay=0.05):
    """Print text with a typewriter effect for atmosphere"""
    for char in text:
        print(f"{green}{char}{reset}", end="", flush=True)  ## find out what this 'flush' argument
        time.sleep(delay)
    print()  # new line at the end


def print_slow_lines(text, delay=0.05):
    """Print text line by line with a delay between lines."""
    lines = text.split("\n")
    for line in lines:
        print(f"{green}{line}{reset}")
        time.sleep(delay)


def display_room(room_name):
    """Display current room information and mark it as visited."""
    room = dungeon_map[room_name]

    print("\n" + "=" * 60)  # print '=' 60 times
    if not room["visited"]:
        print_slow(room["description"])
        time.sleep(1)
    else:
        print(room["description"])

    # Show item in the room
    if room["items"]:
        print(f"\nYou see: {yellow}{', '.join(room['items'])}{reset}")

    # Show available exits
    exits = list(
        room["exits"].keys()
    )  ## grab only the keys from the 'exits' dictionary and make a list.
    print(f"Exits: {', '.join(exits)}")

    # Mark room as visited and get point for exploration
    if not room["visited"]:
        room["visited"] = True
        player["score"] += 10
        print("(+10 points for exploring a new room!)")

    print("=" * 60)


def show_inventory():
    """Display player's current inventory"""
    if player["inventory"]:
        print(f"\nInventory: {', '.join(player['inventory'])}")
    else:
        print("\nInventory: (empty)")


def show_stats():
    """Display player's health and score"""
    print(f"\n❤️ Health: {player['health']} | ⭐ Score: {player['score']}")


def take_item(item_name):
    """Pick up an item from the current room."""
    current_room = dungeon_map[
        player["location"]
    ]  # the present room is taken from the player's [location] key

    if item_name in current_room["items"]:
        current_room["items"].remove(item_name)
        player["inventory"].append(item_name)
        player["score"] += 5
        print(f"\n✓ You took the {item_name}. (+5 points)")
    else:
        print(f"✗ There is no {item_name} here.")


def move(direction):
    """Move player to a new direction if the exit exists"""
    current_room = dungeon_map[player["location"]]

    # Check if direction is valid
    if direction not in current_room["exits"]:
        print("\n✗ You can't go that way!")
        return

    next_room_name = current_room[
        "exits"
    ][
        direction
    ]  ## note here, it's accessing 'direction' from the argument as the key of the dict formed 'current_room' variable and "exits" key.
    next_room = dungeon_map[next_room_name]

    # Check if room requires a key
    if "requires" in next_room and next_room["requires"] not in player["inventory"]:
        print(f"✗ The door is locked! You need a {next_room['requires']}")
        return
    

    # Move to new room
    player["location"] = next_room_name
    display_room(next_room_name)

    # Check for monsters
    if "monster" in next_room and next_room["monster"]:
        if not fight_monster(next_room["monster"]):
            return  # Combat failed, don't move
        else:
            next_room["monster"] = None  # Monster defeated

def fight_monster(monster_name):
    """Simple commbat encounter"""
    print(f"⚔️ A wild {monster_name} appears!")

    # check if player has a weapon
    weapons = ["sword", "torch"]
    has_weapon = any(
        weapon in player["inventory"] for weapon in weapons
    )  ## Weeeiird syntax, LEARN THIS!!
    has_shield = "shield" in player["inventory"]

    if has_weapon:
        print("You fight bravely with your weapon!")
        if has_shield:
            damage = random.randint(5, 15)
        else:
            damage = random.randint(10, 30)
        player["health"] -= damage
        player["score"] += 25
        print(f"You defeated the {monster_name}! (-{damage} health, +25 points)")

        if player["health"] <= 0:
            return False
        return True
    else:
        print("You have no weapon! You flee in terror, loosing health.")
        player["health"] -= 40
        print("(-40 health)")

        if player["health"] <= 0:
            return False
        return False  # Couldn't enter room
        ## weird syntax, maybe worthit to revise and make functions like check_death(), run_away() or something.


def check_win_condition():
    """Check if player han won the game"""
    if player["location"] == "throne_room" and "crown" in player["inventory"]:
        return True
    return False


def show_help():
    """Display  available commands"""
    print("\n" + "=" * 60)
    print("COMMANDS:")
    print(" go <direction>    - Move (e.g. 'go north')")
    print(" take <item>       - Pick up an item")
    print(" inventory         - View your items")
    print(" stats             - View health and score")
    print(" help              - Show this help")
    print(" quit              - Exit game")
    print("=" * 60)


def game_over(won=False):
    """Handle game ending"""
    print("\n" + "=" * 60)
    if won:
        print_slow("🎉 VICTORY! You found the crown and escaped the dungeon!")
        print(f"final Score: {player['score']}")
        print(f"Helath Remaining: {player['health']}")
    else:
        print_slow("💀 GAME OVER - You have perished in the dungeon...")
        print(f"Finall Score: {player['score']}")
    print("=" * 60)


def main():
    os.system("clear")
    """Main Game loop"""
    print("\n" + "=" * 60)
    print(intro_text) # NOTE chenge to print_slow() 
    print(ascii_title) # NOTE change to print_slow_lines()
    print("=" * 60)
    

    show_help()
    display_room(player["location"])

    # Main game loop
    while True:
        show_stats()

        # cheack win condition
        if check_win_condition():
            game_over(won=True)
            break

        # CHeck death
        if player["health"] <= 0:
            game_over(won=False)
            break

        # Get player input
        try:
            command = input("\n> ").lower().strip()

            if not command:
                continue

            # Parse command
            parts = command.split()
            action = parts[0]

            if action == "quit":
                print("\nThanks for playing!")
                break

            elif action == "help":
                show_help()

            elif action == "inventory":
                show_inventory()

            elif action == "stats":
                show_stats()

            elif action == "go" or action == "move":
                if len(parts) < 2:
                    print("Go where? (e.g. 'go north')")
                else:
                    move(
                        parts[1]
                    )  ## grab the name of the new room from the second index in the 'parts' array.

            elif action == "take" or action == "get" or action == "grab":
                if len(parts) < 2:
                    print("Take what? (e.g. 'take sword')")
                else:
                    take_item(parts[1])

            else:
                print("Unknown command. Type 'help' for available commands.")

        except Exception as e:
            print(f"Error {e}. Please try again")


## Run the game
if __name__ == "__main__":
    main()
