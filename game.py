import random
score = random.randint(1,99)

def game():
    print("You are playing a game")

    with open("game.txt") as f:
        hiscore = f.read()
        if(hiscore!=""):
            hiscore = int(hiscore)

        else:
            hiscore = 0

    print(f"Your score is :{score}")
    if(score>hiscore):
        with open("game.txt", "w") as f:
            f.write(str(score))
        
        
    return score
    
game()