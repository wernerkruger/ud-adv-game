import time
import random


def print_pause(message, delay=2):
    """Print a message and pause for a specified time."""
    print(message)
    time.sleep(delay)


def valid_input(prompt, options):
    """Get valid input from the player."""
    while True:
        response = input(prompt).strip()
        if response in options:
            return response
        print_pause(f"Sorry, that's not a valid choice. "
                    f"Please enter {options[0]} or {options[1]}.", 1)


def intro(enemy):
    """Print the introduction to the game."""
    print_pause("You find yourself standing in an open field, "
                "filled with grass and yellow wildflowers.", 2)
    print_pause(f"Rumor has it that a wicked {enemy} is somewhere "
                "around here, and has been terrifying the nearby "
                "village.", 2)
    print_pause("In front of you is a house.", 2)
    print_pause("To your right is a dark cave.", 2)
    print_pause("In your hand you hold your trusty (but not very "
                "effective) dagger.", 2)


def field(enemy, weapon, has_weapon):
    """Handle the field scenario."""
    print_pause("\nEnter 1 to knock on the door of the house.", 1)
    print_pause("Enter 2 to peer into the cave.", 1)
    print_pause("What would you like to do?", 1)
    choice = valid_input("(Please enter 1 or 2).\n", ["1", "2"])

    if choice == "1":
        return house(enemy, weapon, has_weapon)
    else:
        return cave(enemy, weapon, has_weapon)


def house(enemy, weapon, has_weapon):
    """Handle the house scenario."""
    print_pause("\nYou approach the door of the house.", 2)
    print_pause("You are about to knock when the door opens and "
                f"out steps a {enemy}.", 2)
    print_pause(f"Eep! This is the {enemy}'s house!", 2)
    print_pause(f"The {enemy} attacks you!", 2)

    if not has_weapon:
        print_pause("You feel a bit under-prepared for this, "
                    "what with only having a tiny dagger.", 2)
        print_pause("\nYou do your best...", 2)
        fight_result = random.choice([True, False])
        if fight_result:
            print_pause(f"But the {enemy} is too strong for you!", 2)
            print_pause("You have been defeated!", 2)
            return False
        else:
            print_pause(f"You manage to defeat the {enemy} with "
                        "your dagger!", 2)
            print_pause("You are victorious!", 2)
            return True
    else:
        print_pause(f"As the {enemy} moves to attack, you unsheath "
                    f"your new {weapon}.", 2)
        print_pause(f"The {weapon} shines brightly in your hand as "
                    "you brace yourself for the attack.", 2)
        print_pause(f"But the {enemy} takes one look at your shiny "
                    "new toy and runs away!", 2)
        print_pause("You have rid the town of the "
                    f"{enemy}. You are victorious!", 2)
        return True


def cave(enemy, weapon, has_weapon):
    """Handle the cave scenario."""
    print_pause("\nYou peer cautiously into the cave.", 2)
    if has_weapon:
        print_pause("You've been here before, and gotten all the "
                    "good stuff. It's just an empty cave now.", 2)
        print_pause("You walk back out to the field.", 2)
    else:
        print_pause("It turns out to be only a very small cave.", 2)
        print_pause("Your eye catches a glint of metal behind a "
                    "rock.", 2)
        print_pause(f"You have found the magical {weapon} of "
                    "Ogoroth!", 2)
        print_pause("You discard your silly old dagger and take "
                    f"the {weapon} with you.", 2)
        print_pause("You walk back out to the field.", 2)
    return field(enemy, weapon, True)


def play_game():
    """Main game function."""
    enemies = ["pirate", "troll", "dragon", "wicked fairie", "gorgon"]
    weapons = ["Sword of Ogoroth", "Axe of Thunder", "Bow of Light",
               "Staff of Power", "Hammer of Justice"]

    enemy = random.choice(enemies)
    weapon = random.choice(weapons)
    has_weapon = False

    intro(enemy)
    result = field(enemy, weapon, has_weapon)

    if result:
        print_pause("\nGAME OVER - YOU WIN!", 2)
    else:
        print_pause("\nGAME OVER - YOU LOSE!", 2)


def main():
    """Main function to run the game."""
    while True:
        play_game()
        print_pause("\nWould you like to play again? (y/n)", 1)
        play_again = valid_input("", ["y", "n", "yes", "no"])
        if play_again in ["n", "no"]:
            print_pause("Thanks for playing! Goodbye!", 2)
            break


if __name__ == "__main__":
    main()
