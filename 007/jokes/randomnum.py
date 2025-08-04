import random


print("welcome to the number guessing game")
print("I'm thinking of a number between 1 and 100")
print("Try to guess it in as few attempts as possible")
print("If you want to quit the game, type 'exit'") 

guess=input("Input your guess: ")

number=random.randint(1,100)
tries=1
if guess=="exit":
    print("Goodbye")
else:
    while int(guess)!=number:
        if int(guess)>number:
            print("Too high")
        else:
            print("Too low")
        guess=input("Input your guess: ")
        tries+=1    
    print("Congratulations! You guessed the number in "+str(tries)+" tries")
