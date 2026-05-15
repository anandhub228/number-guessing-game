# Number Guessing Game
# A CLI game with difficulty modes and persistent high scores
# Concepts practiced: loops, conditionals, file handling, error handling
# Author: Anandhu B | First-year B.Tech

import random

# Get player name and load existing high score
player_name = input("Enter your name: ")

print("Welcome", player_name)

score = 0

try:
    with open("highscore.txt", "r") as file:
        high_score = int(file.read())

except:
    high_score = 0

# Main game loop, runs until player quits the game
while True:

    print("\nChoose Difficulty Level")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulty = input("Enter choice: ")

# Difficulty selection: sets the range of numbers to guess, maximum attempts and points
    if difficulty.lower() == "1" or difficulty.lower() == "easy":

        print("Guess number between 1 to 10")
        print("Maximum attempts = 5")

        number = random.randint(1, 10)
        max_attempts = 5
        points = 10 # less points for more tries 

    elif difficulty.lower() == "2" or difficulty.lower() == "medium":

        print("Guess number between 1 to 20")
        print("Maximum attempts = 4")

        number = random.randint(1, 20)
        max_attempts = 4
        points = 20

    elif difficulty.lower() == "3" or difficulty.lower() == "hard":

        print("Guess number between 1 to 50")
        print("Maximum attempts = 3")

        number = random.randint(1, 50)
        max_attempts = 3
        points = 30 # higher difficulty, more points

    else:
        print("Invalid choice")
        continue

    attempts = 0

# Main game loop: player guessing the number
    while attempts < max_attempts:

        guess = int(input("\nEnter your guess: "))

        attempts += 1

        remaining = max_attempts - attempts

        if guess == number:

            score += points

            print("\nCorrect!", player_name, "You won!")
            print("Attempts used:", attempts)
            print("Your score is:", score)

            # updates high score if current score is high
            if score > high_score:

                high_score = score

                with open("highscore.txt", "w") as file:
                    file.write(str(high_score))
                    
            print("Your high score is: ", high_score)
           
            break

        elif guess < number:
            print("Too low!")

        else:
            print("Too high!")

        print("Remaining chances:", remaining)

    if attempts == max_attempts and guess != number:

        print("\nGame Over!")
        print("The correct number was:", number)

# asks player to continue or quit
    play_again = input("\nDo you want to play again? (yes/no): ")

    if play_again.lower() != "yes":

        print("\nThanks for playing,", player_name)
        break