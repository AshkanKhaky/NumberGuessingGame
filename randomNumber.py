from random import randint
win = False
end = False
startPoint = int(input("whats your start point: "))
endpoint = int(input(f"start from {startPoint} to...: "))
computerGuess = randint(startPoint, endpoint)
computerSay = "";
while end == False:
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
    playagain = int(input("do you want to play again?(1 = yes, 2 = no): "))