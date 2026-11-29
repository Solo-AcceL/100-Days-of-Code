import turtle as t
import pandas as pd

screen = t.Screen()
screen.title("US States Game Quiz")
img = "blank_states_img.gif"
screen.addshape(img)
t.shape(img)

# def get_mouse_click_coor(x, y):
#     print(x, y)
#
#
# t.onscreenclick(get_mouse_click_coor)
# t.mainloop()
df = pd.read_csv("50_states.csv")
states = df.state.to_list()
print(states)

guessed_states = []

while len(guessed_states)<50:
    state_guess = screen.textinput(title="Guess The 50 States", prompt="Enter State Name").title()
    guessed_states.append(state_guess)
    if state_guess == "Exit":
        missing_states = [state for state in states if state not in guessed_states]
        data = pd.DataFrame(missing_states)
        data.to_csv("states_to_learn.csv")
        break
    if state_guess in states:
        turtle = t.Turtle()
        turtle.hideturtle()
        turtle.penup()
        state_data = df[df.state == state_guess]
        turtle.goto(float(state_data.x), float(state_data.y))
        turtle.write(f"{state_guess}", align="center", font=("comic sans ms", 6, "bold"))
        states.remove(state_guess)




