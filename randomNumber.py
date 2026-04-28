from random import randint
win = False
startPoint = int(input("whats your start point: "))
endpoint = int(input(f"start from {startPoint} to...: "))
computerGuess = randint(startPoint, endpoint)
computerSay = "";
while win == False:
    userGuess = int(input("whats your guess: "))
    if userGuess > computerGuess:
        computerSay = "your awnser higher than the number"
    elif userGuess < computerGuess:
        computerSay = "your awnser smaler than the number"
    elif userGuess == computerGuess:
        computerSay = "thats correct good job wow!!"
        win = True
    print(computerSay)
