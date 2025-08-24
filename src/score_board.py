from turtle import Turtle, Screen


class score_bd(Turtle):
    def __init__(self):
        super().__init__()
        self.scores = 0  # Counter/Accumulator to keep track of the score
        self.color('green')
        self.penup()
        self.hideturtle()
        self.goto(0, 280)  # Place the score display at the top of the screen
        self.update_score()  # Show the initial score

    def update_score(self):
        self.clear()  # Overwrite previous score (reset display)
        # Output formatting, using the score as a variable
        self.write(f"Score: {self.scores * 10} ", align="center", font=("Seoge"))

    def end_game1(self):
        self.goto(0, 0)  # Move to center for game over message
        self.clear()  # Clear previous score
        # Output final score and reason for game over (self-collision)
        self.write(
            f"Game Ended ! Score: {self.scores * 10}\n Oops!! Turtle Got Hit by a Car!\n Press any Key to Exit",
            align="center", font=("Seoge", 24)
        )

