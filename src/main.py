from turtle import *
import random
import time
from vehicle import*
from turtle_f import *
from score_board import *

screen = Screen()
screen.title("Crossing Road Python")
screen.bgcolor("black")
screen.setup(width=1000, height=600)
screen.bgcolor("white")
screen.tracer(0)

finish_line=Finish()
veh = Vehicle()
t = tim()
sc1= score_bd()


game_is_on = True


screen.listen()
screen.onkeypress(t.move,"w")

while game_is_on:
    screen.update()
    time.sleep(0.1)
    veh.create_car()
    veh.move()
    for car in veh.all_cars:
        if car.distance(t) < 20:
            game_is_on = False
            sc1.end_game1()
    if t.is_at_finish():
        t.goto_start()
        sc1.scores +=1
        sc1.update_score()
        veh.speed_t += 5



screen.exitonclick()