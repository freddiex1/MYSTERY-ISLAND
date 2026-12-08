"""Run Mystery Island: The Lost Lighthouse."""

from game import PATHS, collect_item, move_player, new_game


def show_inventory(inventory):
    if not inventory:
        print("Your inventory is empty.")
        return

    print("Your inventory contains:")

    for item in inventory:
        print(item)


def play_game(player_name):
    """Run one playthrough."""

    game = new_game()

    while game["status"] == "playing":

        print("\nEnergy remaining:", game["energy"])

        print("\n1. Explore")
        print("2. Check inventory")
        print("3. View status")
        print("4. Quit")
        print("5. Collect item")

        choice = input("\nWhat would you like to do? ").strip()

        if choice == "1":

            destinations = ", ".join(PATHS[game["location"]])

            print(f"\nAvailable destinations: {destinations}.")

            destination = input(
                "Where do you want to go? "
            ).strip().lower()

            if destination == "back":
                continue

            print("\n" + move_player(game, destination))

        elif choice == "2":

            print()
            show_inventory(game["inventory"])

        elif choice == "3":

            print(f"\nPlayer: {player_name}")
            print(f"Current location: {game['location']}")
            print(f"Remaining energy: {game['energy']}")

        elif choice == "4":

            print("\nGoodbye!")
            return "quit"

        elif choice == "5":

            print("\n" + collect_item(game))

        else:

            print("\nInvalid choice. Please enter a number from 1 to 5.")

    return game["status"]


def main():

    print("=" * 30)
    print("       MYSTERY ISLAND")
    print("    The Lost Lighthouse")
    print("=" * 30)

    print("\nYou wake up on a mysterious island after a terrible storm.")
    print("Your only hope of rescue is to restore the lighthouse beacon.\n")

    player_name = input("What is your name? ").strip()

    if not player_name:
        player_name = "Explorer"

    print(f"\nWelcome to Mystery Island, {player_name}!")

    while True:

        result = play_game(player_name)

        if result == "quit":
            break

        while True:

            play_again = input(
                "\nWould you like to play again? (yes/no): "
            ).strip().lower()

            if play_again == "yes":
                break

            if play_again == "no":
                print("\nThanks for playing!")
                return

            print("Please enter yes or no.")


if __name__ == "__main__":
    main()