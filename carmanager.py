from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
MOVE_INCREMENT = 5

y_value=[-250, -240, -230, -220, -210, -200, -190, -180, -170, -160, -150, -140, -130,
         -120, -110, -100, -90, -80, -70, -60, -50, -40, -30, -20, -10, 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100,
         110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250]

class CarManager:
   def __init__(self):
      self.all_car=[]
      self.starting_move_speed=5

   def create_car(self):
      random_creation=random.randint(1,6)
      if random_creation==1:
         car=Turtle()
         car.shape("square")
         car.penup()
         car.color(random.choice(COLORS))
         car.turtlesize(stretch_len=2,stretch_wid=1)
         car.goto(300,random.choice(y_value))
         self.all_car.append(car)

   def move_car(self):
      for car in self.all_car:
         car.bk(self.starting_move_speed)

   def speed_car(self):
      self.starting_move_speed+=MOVE_INCREMENT