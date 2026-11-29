from turtle import Turtle


class Paddle(Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("square")
        self.penup()
        self.color("white")
        self.speed("fastest")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.goto(x, y)

    def paddle_up(self):
        y = self.ycor() + 28
        self.goto(self.xcor(), y)

    def paddle_down(self):
        y = self.ycor() - 28
        self.goto(self.xcor(), y)