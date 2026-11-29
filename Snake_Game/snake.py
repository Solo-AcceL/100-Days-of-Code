from turtle import Turtle
POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


class Snake:
    def __init__(self):
        self.body = []
        self.create_snake()
        self.head = self.body[0]

    def create_snake(self):
        for position in POSITIONS:
            self.add_tail(position)

    def add_tail(self, position):
        parts = Turtle("square")
        parts.color("white")
        parts.shapesize(stretch_wid=0.5)
        parts.penup()
        parts.speed("fastest")
        parts.goto(position)
        self.body.append(parts)

    def extend_snake(self):
        self.add_tail(self.body[-1].position())

    def reset_snake(self):
        for part in self.body:
            part.goto(1000, 1000)
        self.body.clear()
        self.create_snake()
        self.head = self.body[0]

    def move(self):
        for num in range(len(self.body) - 1, 0, -1):
            x = self.body[num - 1].xcor()
            y = self.body[num - 1].ycor()
            self.body[num].goto(x, y)
        self.head.forward(DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

