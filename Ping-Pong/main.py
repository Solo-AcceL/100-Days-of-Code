from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.title("Ping Pong Simulator")
screen.bgcolor("black")
screen.tracer(0)

right_paddle = Paddle(360, 0)
left_paddle = Paddle(-360, 0)
ball = Ball()
score = Scoreboard()

screen.listen()

screen.onkeypress(right_paddle.paddle_up, "Up")
screen.onkeypress(right_paddle.paddle_down, "Down")
screen.onkeypress(left_paddle.paddle_up, "w")
screen.onkeypress(left_paddle.paddle_down, "s")

game = True
while game:
    screen.update()
    time.sleep(ball.move_speed)
    ball.move()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.y_bounce()
    if ball.distance(right_paddle) < 50 and ball.xcor() > 330 or ball.distance(left_paddle) < 50 and ball.xcor() < -330:
        ball.x_bounce()
    if ball.xcor() > 380:
        ball.reset_ball()
        score.point_left()
    if ball.xcor() < -380:
        ball.reset_ball()
        score.point_right()

    if score.l_score == 5 or score.r_score == 5:
        game = False
        t = Turtle()
        t.penup()
        t.color("white")
        t.hideturtle()
        t.write("GAME OVER!!!", align="center", font=("cascadia code", 28, "bold"))

screen.exitonclick()