from turtle import *
colormode(255)

class tim(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.color("darkgreen")
        self.speed(6)
        self.goto(0, -260)
        self.setheading(90)

    def move(self):
        self.forward(10)
        #self.goto(xcor() + 10 , ycor() + 10)

    def goto_start(self):
        self.goto(0, -260)
        self.setheading(90)

    def is_at_finish(self):
        if self.ycor() > 285:
            return True
        else:
            return False


class Finish(Turtle):
    def __init__(self):
        f_line = Turtle()
        f_line.penup()
        f_line.goto(-300, 280)
        f_line.pendown()
        f_line.color(255, 0, 136)
        f_line.pensize(5)
        f_line.forward(600)
        f_line.dot(10, "grey")
        f_line.penup()
        f_line.backward(600)
        f_line.pendown()
        f_line.dot(10, "grey")
        f_line.penup()
        f_line.hideturtle()