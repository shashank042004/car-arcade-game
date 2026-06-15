import time
from turtle import Screen
from player import Player
from carmanager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.listen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.tracer(0)

player=Player()
car_manager=CarManager()
score=Scoreboard()

screen.onkey(player.move_forward,"Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_car()
    car_manager.move_car()
    if player.ycor()>=280:
        score.increment_score()
        player.restart_player()
        car_manager.speed_car()
    else:
        for car in car_manager.all_car:
            if car.distance(player)<20:
                score.game_over()
                game_is_on=False

screen.exitonclick()