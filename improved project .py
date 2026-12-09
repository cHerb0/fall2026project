
import random

# Displays the title and instructions
def introduction():
    print("================================")
    print(" BASKETBALL CAREER SIMULATOR 2.0")
    print("================================")
    print("Create a player and compete in a basketball season.")
    print("Win at least 3 regular season games to reach the championship.")
    print("Earn upgrade points to improve your shooting skills.")
    print()


# Makes sure the user enters a valid choice
def get_choice(options):
    choice = input("Enter your choice: ")

    while choice not in options:
        print("Invalid choice. Try again.")
        choice = input("Enter your choice: ")

    return choice


# Creates the player's starting attributes
def create_player():
    name = input("Enter your player's name: ")

    print("\nChoose your position:")
    print("1. Point Guard")
    print("2. Shooting Guard")
    print("3. Small Forward")

    choice = get_choice(["1", "2", "3"])

    player = {
        "name": name,
        "position": "",
        "layup": 70,
        "midrange": 55,
        "three": 40,
        "points": 0,
        "attempts": 0,
        "made": 0,
        "wins": 0,
        "losses": 0,
        "games": 0,
        "upgrades": 0
    }

    # Each position has different strengths
    if choice == "1":
        player["position"] = "Point Guard"
        player["layup"] += 10

    elif choice == "2":
        player["position"] = "Shooting Guard"
        player["three"] += 10

    else:
        player["position"] = "Small Forward"
        player["midrange"] += 10

    return player


# Determines whether a shot is successful
def shoot(chance):
    number = random.randint(1, 100)

    if number <= chance:
        return True
    else:
        return False


# Allows the player to choose a shot
def player_turn(player):
    print("\nChoose your shot:")

    print("1. Layup (2 points) -", player["layup"], "%")
    print("2. Midrange (2 points) -", player["midrange"], "%")
    print("3. Three-pointer (3 points) -", player["three"], "%")

    choice = get_choice(["1", "2", "3"])

    if choice == "1":
        chance = player["layup"]
        points = 2

    elif choice == "2":
        chance = player["midrange"]
        points = 2

    else:
        chance = player["three"]
        points = 3

    player["attempts"] += 1

    # Update the player's career statistics
    if shoot(chance):
        print("You made the shot!")
        player["made"] += 1
        player["points"] += points
        return points

    else:
        print("You missed the shot!")
        return 0


# Simulates the computer opponent's turn
def opponent_turn(difficulty):
    shot_type = random.choice([2, 2, 3])

    if shot_type == 3:
        chance = difficulty - 15
    else:
        chance = difficulty

    if shoot(chance):
        print("The opponent scored", shot_type, "points.")
        return shot_type

    else:
        print("The opponent missed!")
        return 0


# Displays the current score
def scoreboard(player_score, opponent_score):
    print("----------------------------")
    print("Your score:", player_score)
    print("Opponent score:", opponent_score)
    print("----------------------------")


# Simulates one complete basketball game
def play_game(player, opponent, difficulty):
    player_score = 0
    opponent_score = 0

    print("\n================================")
    print(player["name"], "vs.", opponent)
    print("================================")

    # Each game has five possessions
    for possession in range(1, 6):
        print("\nPossession", possession, "of 5")

        player_score += player_turn(player)
        opponent_score += opponent_turn(difficulty)

        scoreboard(player_score, opponent_score)

    # Continue into overtime if the game is tied
    while player_score == opponent_score:
        print("\nOVERTIME!")

        player_score += player_turn(player)
        opponent_score += opponent_turn(difficulty)

        scoreboard(player_score, opponent_score)

    player["games"] += 1

    # Determine the winner
    if player_score > opponent_score:
        print("\nYOU WON!")
        player["wins"] += 1
        player["upgrades"] += 2
        print("You earned 2 upgrade points.")
        return True

    else:
        print("\nYOU LOST!")
        player["losses"] += 1
        player["upgrades"] += 1
        print("You earned 1 upgrade point.")
        return False


# Allows the player to improve shooting attributes
def upgrade_player(player):
    while player["upgrades"] > 0:

        print("\n===== PLAYER UPGRADES =====")
        print("Available upgrade points:", player["upgrades"])

        print("1. Improve layup by 5%")
        print("2. Improve midrange by 5%")
        print("3. Improve three-pointer by 5%")
        print("4. Save points and continue")

        choice = get_choice(["1", "2", "3", "4"])

        if choice == "4":
            break

        if choice == "1":
            skill = "layup"

        elif choice == "2":
            skill = "midrange"

        else:
            skill = "three"

        # Prevent shooting chances from exceeding 95%
        if player[skill] >= 95:
            print("This skill is already at its maximum.")

        else:
            player[skill] += 5
            player["upgrades"] -= 1

            print("Your", skill, "is now", player[skill], "%.")


# Calculates and displays career statistics
def show_stats(player):
    print("\n===== CAREER STATISTICS =====")

    print("Player:", player["name"])
    print("Position:", player["position"])
    print("Games played:", player["games"])
    print("Wins:", player["wins"])
    print("Losses:", player["losses"])
    print("Total points:", player["points"])
    print("Shots attempted:", player["attempts"])
    print("Shots made:", player["made"])

    # Prevent division by zero
    if player["attempts"] > 0:
        percentage = player["made"] / player["attempts"] * 100
    else:
        percentage = 0

    if player["games"] > 0:
        average = player["points"] / player["games"]
    else:
        average = 0

    print("Field goal percentage:", round(percentage, 1), "%")
    print("Points per game:", round(average, 1))

    print("\n===== PLAYER ATTRIBUTES =====")
    print("Layup:", player["layup"], "%")
    print("Midrange:", player["midrange"], "%")
    print("Three-pointer:", player["three"], "%")


# Stores the season results in a list
def show_results(results):
    print("\n===== SEASON RESULTS =====")

    for result in results:
        print(result)


# Controls the entire basketball season
def main():
    introduction()
    player = create_player()

    teams = [
        "Philadelphia",
        "Brooklyn",
        "Boston",
        "Miami",
        "Chicago"
    ]

    results = []

    print("\nWelcome to the league,", player["name"])

    # Play five regular season games
    for game in range(len(teams)):

        print("\nREGULAR SEASON GAME", game + 1)

        # Opponents become harder throughout the season
        difficulty = 45 + game * 5

        won = play_game(player, teams[game], difficulty)

        if won:
            results.append(teams[game] + ": WIN")
        else:
            results.append(teams[game] + ": LOSS")

        show_stats(player)
        upgrade_player(player)

    # Check if the player qualified for the championship
    if player["wins"] >= 3:

        print("\nCONGRATULATIONS!")
        print("You qualified for the championship!")

        won = play_game(player, "Los Angeles", 75)

        if won:
            print("\nYOU ARE THE CHAMPION!")
            results.append("Championship: WIN")

        else:
            print("\nYou finished as the runner-up.")
            results.append("Championship: LOSS")

    else:
        print("\nYou did not qualify for the championship.")

    show_results(results)
    show_stats(player)

    print("\nThank you for playing!")


# Allows the user to start another career
again = "yes"

while again == "yes":
    main()

    again = input("\nStart another career? (yes/no): ").lower()

    while again not in ["yes", "no"]:
        again = input("Please enter yes or no: ").lower()

print("Game over!")
