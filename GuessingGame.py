import time
import random

print("hello world")

time.sleep(2)

name = input("What is your name? ")
time.sleep(1.5)
print("Hello " + name + "!")
time.sleep(1)
print("You will be playing a number guessing game from 0 - 100")
time.sleep(3)
print("If you guess a higher I will say lower and vice versa")
while True:
    ready = input("Are you ready? " + name + " y/n: ")
    if ready.lower() == "y":
        break
    elif ready.lower() == "n":
        print("Okay take your time")
        time.sleep(5)
    else:
        print("Thats not a valid answer. Please type either y or n to continue")

print("Ok! Lets get started " + name + "!")
time.sleep(2)

ranNumber = random.randint(0,100)
number = int(ranNumber)
guessCount = 0


while True:
    Num = input("Guess a number " + name + "! ")
    userNum = int(Num)
    if userNum == number:
        guessCount += 1
        break
    elif userNum > number <= 100:
        guessCount += 1
        print("Lower!")
    elif userNum < number:
        guessCount += 1
        print("Higher")
    else:
        print ("Please guess a number between 0 - 100")

print("Congrats! You got the number " + name + "!")
time.sleep(1)
print("Guess attempts: " + str(guessCount))
