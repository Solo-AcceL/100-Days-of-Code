def treasure():
    print('''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;    (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************''')
    print("Welcome to Treasure Island!")
    print("You are a treasure-seeking adventurer trying to find a sunken treasure chest hidden in the depths of the dungeon.\n")
    choice1 = input("Would you like to play? (y/n) ")
    if choice1 == "y":
        choice2 = input("Where would you like to go? (Left or Right) \n")
        if choice2.lower() == "left":
            print("You passed the first barrier")
            choice3 = input("Would you like to go further? (y/n) ")
            if choice3 == "y":
                choice4= input("What would you like to do now? (Swim or Wait) \n")
                if choice4.lower() == "swim":
                    print("You passed the second barrier")
                    choice5 = input("Would you like to go further? (y/n) ")
                    if choice5 == "y":
                        choice6=input("Which door would you open? (Red, Green, Blue) CHOOSE WISELY!!! THIS IS THE FINAL BARRIER \n")
                        if choice6.lower() == "red":
                            print("You passed the third barrier")
                            print("You found the treasure!")
                        else:
                            print("You died! GAME OVER!!!!")
                    else:
                        print("You died! GAME OVER!!!!")
                else:
                    print("You died! GAME OVER!!!!")
            else:
                print("You died! GAME OVER!!!!")
        else:
            print("You died! GAME OVER!!!!")

treasure()
