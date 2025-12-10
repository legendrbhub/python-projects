import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    highest_number = int(input("Enter a number: "))
    if highest_number <= 0:
        print("Please enter a number larger than 0 next time.")
        exit()
    
    random_number = random.randint(0, highest_number)

    guesses = 0

    while True:
        guesses += 1
        user_guess = input("Make a guess: ")
        if user_guess.isdigit():
            user_guess = int(user_guess)
        else:
            print('Please type a number next time.')
            continue

        if user_guess == random_number:
            print("You got it!")
            break
        elif user_guess > random_number:
            print("You were above the number!")
        else:
            print("You were below the number!")

    print("You got it in", guesses, "guesses")

if __name__ == "__main__":
    number_guessing_game()
