from random import randint
win = False
startPoint = int(input("whats your start point: "))
endpoint = int(input(f"start from {startPoint} to...: "))
computerGuess = randint(startPoint, endpoint)
while win == False:
    userGuess = int(input("whats your guess: "))
