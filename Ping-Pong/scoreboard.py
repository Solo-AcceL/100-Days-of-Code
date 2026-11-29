from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.update_score()

    def update_score(self):
        self.goto(-100, 240)
        self.write(self.l_score, align="center", font=("fira code", 40, "bold"))
        self.goto(100, 240)
        self.write(self.r_score, align="center", font=("fira code", 40, "bold"))

    def point_left(self):
        self.l_score += 1
        self.clear()
        self.update_score()

    def point_right(self):
        self.r_score += 1
        self.clear()
        self.update_score()

