def get_choice(prompt, options):
    """Utility function to get valid user input"""
    while True:
        choice = input(prompt).strip().lower()
        if choice in options:
            return choice
        print("Invalid choice. Please try again.")


def start_game():
    """Start the adventure game and display introduction"""

    print("=" * 50)
    print("Welcome to the Legendary Treasure Adventure!")
    print("=" * 50)

    player_name = input("\nWhat is your name, adventurer? ").strip()

    if not player_name:
        player_name = "Explorer"

    print(f"\nWelcome, {player_name}!")
    print("Your quest is to find the legendary treasure.\n")

    print("You stand at a crossroads:")
    print("1. Explore a dense forest")
    print("2. Enter a mysterious cave")

    choice = get_choice("\nChoose your path (1 or 2): ", ["1", "2"])

    if choice == "1":
        forest_path(player_name)
    else:
        cave_path(player_name)

    play_again()


def forest_path(player_name):
    """Handle the forest scenario"""

    print(f"\n{player_name} enters the dense forest...")
    print("Sunlight filters through tall trees.")
    print("You hear flowing water nearby.\n")

    print("What will you do?")
    print("1. Follow the river")
    print("2. Climb a tree")

    choice = get_choice("\nYour choice (1 or 2): ", ["1", "2"])

    if choice == "1":
        print(f"\n{player_name} follows the river.")
        print("You discover a hidden waterfall!")
        print("Behind it lies a cave filled with treasure!")

        print("\nCongratulations!")
        print("You found the legendary treasure!")
        print("YOU WIN!")

    else:
        print(f"\n{player_name} climbs the tree.")
        print("You lose balance and fall!")
        print("You are injured and cannot continue.")

        print("\nGame Over!")
        print("Your adventure ends here.")


def cave_path(player_name):
    """Handle the cave scenario"""

    print(f"\n{player_name} enters the dark cave...")
    print("Cold air surrounds you.")
    print("You hear strange echoes.\n")

    print("What will you do?")
    print("1. Light a torch")
    print("2. Walk in the dark")

    choice = get_choice("\nYour choice (1 or 2): ", ["1", "2"])

    if choice == "1":
        print(f"\n{player_name} lights a torch.")
        print("Ancient symbols glow on the walls.")
        print("You find a crystal chamber filled with treasure!")

        print("\nCongratulations!")
        print("You discovered the hidden treasure!")
        print("YOU WIN!")

    else:
        print(f"\n{player_name} walks in darkness.")
        print("You fall into a deep pit.")

        print("\nGame Over!")
        print("You failed the quest.")


def play_again():
    """Ask if the player wants to play again"""

    choice = get_choice(
        "\nDo you want to play again? (yes/no): ",
        ["yes", "y", "no", "n"]
    )

    if choice in ["yes", "y"]:
        print("\nRestarting the adventure...\n")
        start_game()
    else:
        print("\nThank you for playing!")
        print("Goodbye, brave adventurer!\n")


if __name__ == "__main__":
    start_game()