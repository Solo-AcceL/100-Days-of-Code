import turtle as t
import random

screen = t.Screen()
screen.setup(width=500, height=400)

race = False
user_bet = screen.textinput(title="Place your Bet", prompt="Who's more likely to win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
y_cor = [90, 60, 30, 0, -30, -60, -90]
turtles = []
for color in colors:
    color = t.Turtle(shape="turtle")
    turtles.append(color)

for i in range(len(turtles)):
    turtles[i].penup()
    turtles[i].color(colors[i])
    turtles[i].goto(x=-230, y=y_cor[i])
    turtles[i].speed("fastest")

if user_bet:
    race = True

while race:
    for turtle in turtles:
        if turtle.xcor() > 215:
            winner = turtle.pencolor()
            if winner == user_bet.lower():
                print(f"You've WON the bet!!! Congrats!!!")
                print(f"The {winner} turtle won the race!")
            else:
                print("You LOST!!!")
                print(f"The {winner} turtle won the race!")
            race = False
        distance = random.randint(1, 15)
        turtle.forward(distance)


# def move_forward():
#     zeke.forward(10)
#
#
# def move_backward():
#     zeke.backward(10)
#
#
# def turtle_reset():
#     zeke.reset()
#
#
# def rotate_left():
#     zeke.left(10)
#
#
# def rotate_right():
#     zeke.right(10)
#

# screen.listen()
# screen.onkeypress(key="w", fun=move_forward)
# screen.onkeypress(key="a", fun=rotate_left)
# screen.onkeypress(key="s", fun=move_backward)
# screen.onkeypress(key="d", fun=rotate_right)
# screen.onkey(key="c", fun=turtle_reset)


screen.exitonclick()
