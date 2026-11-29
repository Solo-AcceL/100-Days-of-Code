from turtle import Turtle


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("circle")
        self.color("white")
        self.xmove = 10
        self.ymove = 10
        self.move_speed = 0.1

    def move(self):
        x = self.xcor() + self.xmove
        y = self.ycor() + self.ymove
        self.goto(x, y)

    def y_bounce(self):
        self.ymove = -self.ymove

    def x_bounce(self):
        self.xmove = -self.xmove
        self.move_speed *= 0.9

    def reset_ball(self):
        self.home()
        self.x_bounce()
        self.move_speed = 0.1
