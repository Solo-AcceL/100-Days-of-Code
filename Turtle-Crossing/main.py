import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car = CarManager()
score = Scoreboard()

screen.listen()

screen.onkeypress(player.move, "Up")
game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    car.create_car()
    car.move_car()
    for item in car.cars:
        if item.distance(player) < 28:
            game_is_on = False
            score.game_over()
    if player.cross_finish():
        player.reset_player()
        car.increase_speed()
        score.level_up()

screen.exitonclick()