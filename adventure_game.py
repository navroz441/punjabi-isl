# adventure_game.py
# A text-based adventure game: an explorer searches a forest or cave for a
# legendary hidden treasure, navigating choices that lead to winning,
# losing, or restarting the quest.

# Display the game introduction, ask the player for their name, and let
# them choose an initial path: explore the forest or enter the cave.
def start_game():
    print("=" * 60)
    print("THE LEGEND OF THE LOST TREASURE")
    print("=" * 60)
    player_name = input("Enter your name, explorer: ").strip() or "Explorer"
    print(f"\nWelcome, {player_name}! Legend speaks of a treasure hidden")
    print("deep in an ancient land. Your journey begins at a fork in the path.")

    choice = input(
        "\nDo you want to (1) enter the dark forest or (2) explore the "
        "mysterious cave? Enter 1 or 2: "
    ).strip()

    if choice == "1":
        won = forest_path(player_name)
    elif choice == "2":
        won = cave_path(player_name)
    else:
        print("\nYou hesitate too long at the fork and the sun sets.")
        print("Your adventure ends before it begins.")
        won = False

    return won, player_name


# Describe the forest scenario and let the player choose between following
# a river or climbing a tree. Each choice branches into a follow-up decision
# so a single pick doesn't immediately end the game.
def forest_path(player_name):
    print(f"\n{player_name} steps into the dark forest.")
    print("Sunlight barely pierces the thick canopy. Something rustles nearby.")
    choice = input(
        "Do you (1) follow the river or (2) climb a tree? Enter 1 or 2: "
    ).strip()

    if choice == "1":
        print("\nYou follow the river and find a hidden rowboat tied to a root.")
        boat_choice = input(
            "Do you (1) use the boat to cross or (2) keep walking the bank? "
            "Enter 1 or 2: "
        ).strip()
        if boat_choice == "1":
            print("\nThe boat carries you safely across. Gold glints beneath an old willow tree!")
            return True
        print("\nThe bank turns muddy and treacherous. You twist your ankle and the journey ends here.")
        return False

    if choice == "2":
        print("\nYou climb the tallest tree you can find.")
        print("From the top you spot smoke from a cave - and a wolf den right below you.")
        tree_choice = input(
            "Do you (1) sneak down quietly or (2) shout to scare the wolves off? "
            "Enter 1 or 2: "
        ).strip()
        if tree_choice == "1":
            print("\nYou sneak past safely and find a hidden trail straight to the treasure!")
            return True
        print("\nThe startled wolves chase you out of the forest empty-handed.")
        return False

    print("\nUnsure which way to go, you wander aimlessly and lose your way.")
    return False


# Describe the cave scenario and let the player choose between lighting a
# torch or proceeding in the dark. Use conditionals to branch each choice
# toward a win or a loss.
def cave_path(player_name):
    print(f"\n{player_name} steps cautiously into the mysterious cave.")
    print("Cold air brushes past you; you can barely see a few feet ahead.")
    choice = input(
        "Do you (1) light a torch or (2) proceed in the dark? Enter 1 or 2: "
    ).strip()

    if choice == "1":
        print("\nThe torch reveals ancient carvings guiding you toward a glowing chest.")
        torch_choice = input(
            "Do you (1) open the chest immediately or (2) inspect it for traps first? "
            "Enter 1 or 2: "
        ).strip()
        if torch_choice == "2":
            print("\nGood call! You disarm a hidden pressure plate - the treasure is yours!")
            return True
        print("\nThe chest was trapped. A cloud of dust knocks you out, ending your quest.")
        return False

    if choice == "2":
        print("\nWithout light, you stumble deeper into the dark, disoriented.")
        dark_choice = input(
            "Do you (1) feel along the wall for a way out or (2) keep walking blindly? "
            "Enter 1 or 2: "
        ).strip()
        if dark_choice == "1":
            print("\nYour hand finds a lever. Pulling it reveals a hidden passage to the treasure room!")
            return True
        print("\nYou stumble into a pit and can't climb out. Your adventure ends here.")
        return False

    print("\nFrozen with indecision, the darkness gets the better of you.")
    return False


# Run the adventure: call start_game(), report the outcome, and loop back
# in so the player can restart after a win or a loss.
def main():
    play_again = True
    while play_again:
        won, player_name = start_game()
        if won:
            print(f"\nCongratulations, {player_name}! You found the legendary treasure!")
        else:
            print(f"\nSorry, {player_name}. Your quest ends here.")

        again = input("\nWould you like to play again? (yes/no): ").strip().lower()
        play_again = again in ("yes", "y")

    print("\nThanks for playing! Farewell, adventurer.")


if __name__ == "__main__":
    main()
