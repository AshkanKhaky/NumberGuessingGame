from random import randint
win = False
end = False
winStreak = 0
computerSay = ""
while end == False:
    startPoint = int(input("whats your start point: "))
    endpoint = int(input(f"start from {startPoint} to...: "))
    computerGuess = randint(startPoint, endpoint)
    while win == False:
        userGuess = int(input("whats your guess: "))
        if userGuess > computerGuess:
            computerSay = "your awnser higher than the number"
            if winStreak > 0:
                computerSay += " oh you lost your win streak"
            winStreak = 0

        elif userGuess < computerGuess:
            computerSay = "your awnser smaler than the number"
            if winStreak > 0:
                computerSay += " oh you lost your win streak"
            winStreak = 0
            
        elif userGuess == computerGuess:
            computerSay = "thats correct good job wow!!"
            winStreak += 1
            computerSay += f" now your win streak is: {winStreak}"
            win = True

        print(computerSay)
    while True:
        playAgain = int(input("do you want to play again?(1 = yes, 2 = no): "))
        if playAgain == 1:
            win = False
            computerSay = "its my plesure, lets play again ;)"
            break
        elif playAgain == 2:
            end = True
            computerSay = "ok see you next time :)"
            break
        else:
            print("pls enter one of the options")
    print(computerSay)