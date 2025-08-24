import random
from turtle import *

colormode(255)

class Vehicle(Turtle):

    def __init__(self):
        self.all_cars =[]
        self.speed_t = 5

    def create_car(self):
        random_chance = random.randint(1,7)
        if random_chance == 7:
            new_car = Turtle()
            new_car.shape("square")
            new_car.color(self.random_color())
            new_car.shapesize(stretch_wid = 1, stretch_len = 3)
            new_car.penup()
            new_car.hideturtle()
            new_car.goto(500,random.randint(-200,200))
            self.all_cars.append(new_car)
            new_car.setheading(180)
            new_car.showturtle()

    def random_color(self):
        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        return (r,g,b)

    def move(self):
        for car in self.all_cars:
            car.forward(self.speed_t)




