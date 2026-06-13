from random import randint
from logo import logo
EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

turns = 0
#function to check user's guess against actual answeer.
def check_answer(guess, answer, turns):
    if guess > answer:
        print("Too high")
        return turns - 1
    elif guess < answer:
        print("Too low")
        return turns - 1
    else:
        print(f"You got it the answer was {answer}.")

#Make a function to set a defficulty.
def set_defficulty():
    level = input("Choose a difficulty. Type 'easy' or 'hard':")
    if level == 'easy':
        return EASY_LEVEL_TURNS
    elif level == 'hard':
        return HARD_LEVEL_TURNS
    

def game():
    #choosing a random number between 1 and 100.
    print(logo)
    print("Wecome to the number guessing Game!")
    print("I'm thinking of the number between 1 and 100.")
    answer = randint(1, 100)
    print(f"the correct answer is {answer}")

    turns = set_defficulty()
    #Repeat the guessing functionality if the get it wrong.

    guess = 0
    while guess != answer:
        print(f"You have {turns} attepts remaining to guess the number.") 

        #let a user guess a number.
        guess = int(input("Make a guess: "))
        turns = check_answer(guess, answer, turns)
        if turns == 0:
            print("You have out of guesses, you lose.")
            return
        elif guess != answer:
            print("Guess again.")
#Track the number of guess and reduce the attepts values by 1 if they get wrong.
game()