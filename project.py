
import random

# Function that determines if a shot goes in
def shoot(chance, points):
    if random.randint(1, 100) <= chance:
        print("You made the shot!")
        return points
    else:
        print("You missed the shot!")
        return 0

# Function that runs the basketball game
def play_game(name):
    score = 0
    made = 0
    attempts = 0

    # The player gets five possessions
    for turn in range(1, 6):
        print("\nPossession", turn, "of 5")
        print("1. Layup")
        print("2. Midrange shot")
        print("3. Three-pointer")

        choice = input("Choose your shot: ")

        # Make sure the player enters a valid choice
        while choice not in ["1", "2", "3"]:
            choice = input("Enter 1, 2, or 3: ")

        # Each shot has a different chance of going in
        if choice == "1":
            points = shoot(75, 2)
        elif choice == "2":
            points = shoot(55, 2)
        else:
            points = shoot(40, 3)

        # Update the player's statistics
        attempts += 1
        score += points

        if points > 0:
            made += 1

        print("Current score:", score)

    # Calculate shooting percentage
    percentage = (made / attempts) * 100

    # Display final statistics
    print("\n----- GAME RESULTS -----")
    print("Player:", name)
    print("Total points:", score)
    print("Shots made:", made)
    print("Shots attempted:", attempts)
    print("Shooting percentage:", round(percentage, 1), "%")

    # Give the player a performance rating
    if score >= 10:
        print("Rating: Superstar!")
    elif score >= 7:
        print("Rating: All-Star!")
    elif score >= 4:
        print("Rating: Solid Player!")
    else:
        print("Rating: Rookie!")

# Main program
print("Welcome to Basketball Career Simulator!")
name = input("Enter your player's name: ")

again = "yes"

# Allow the player to play multiple games
while again == "yes":
    play_game(name)
    again = input("\nPlay again? (yes/no): ").lower()

print("Thanks for playing!")
