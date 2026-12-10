'''
Letʼs create a “Number Guessing Game”. Given a secret number (already
decided by you), write a program that asks the user to guess it and prints:
• "Two High" if the guess is above the number
• "Two Low"if the guess is below
• "Correct!"if the guess matches
'''
import random
secret_number=random.randrange(1,100)

def check(secret, guess):
    margin = secret // 2

    if guess == secret:
        return "You guessed the correct number!",True
    elif secret < guess <= secret + margin:
        return "Your guess is high, but near the number!",False
    elif guess > secret + margin:
        return "Your guess is too high!",False
    elif secret - margin <= guess < secret:
        return "Your guess is low, but near the number!",False
    else:
        return "Your guess is too low!"
while True:
    n=int(input("Enter Your Guess  Number : "))
    message , status =check(secret_number,n)
    print(message)
    if status==True:
        break
