import random
l = ["snake","water","gun"]

while(True):
    cpu = random.choice(l)
    ch = input("Enter Your choice = ").lower()
    if cpu==ch:
        print("Draw")
    elif cpu=="water" and ch=="snake":
        print("You win!!!")
    elif cpu=="water" and ch=="gun":
        print("You losss!!!,cpu wins")
    elif cpu=="snake" and ch=="water":
        print("You losss!!!,cpu wins")
    elif cpu=="snake" and ch=="gun":
        print("You win!!!")
    elif cpu=="gun" and ch=="water":
        print("You win!!!")
    elif cpu=="gun" and ch=="snake":
        print("You losss!!!,cpu wins")
    ask = input("You want to continue y/n = ").lower()
    if ask=="n":
        print("Thanks for Playing")
        break
  
