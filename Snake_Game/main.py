import turtle as t
import time
import snake as s
import food as f
import scoreboard as sc

screen = t.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snakey Snake")
screen.tracer(0)

turtle = t.Turtle()
score = sc.Scoreboard()
snake = s.Snake()
food = f.Food()


screen.listen()

screen.onkey(key="Up", fun=snake.up)
screen.onkey(key="Down", fun=snake.down)
screen.onkey(key="Left", fun=snake.left)
screen.onkey(key="Right", fun=snake.right)

game_on = True
while game_on:
    screen.update()
    time.sleep(0.06)
    snake.move()

    if snake.head.distance(food) < 15:
        food.refresh_food()
        score.score_increase()
        snake.extend_snake()

    if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
        score.reset_score()
        snake.reset_snake()

    for part in snake.body[1:]:
        if snake.head.distance(part) < 10:
            score.reset_score()
            snake.reset_snake()


screen.exitonclick()
