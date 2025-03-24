from turtle import Turtle
from CONSTANTS import PEN_COLOR

class ScoreBoard(Turtle):
    def __init__(self):
        #Scorebord Characteristics
        super().__init__()
        self.hideturtle()
        self.game = True
        self.penup()
        self.score = 0
        self.teleport(x = -600, y = 300)
        self.pencolor(PEN_COLOR)
        self.show_score()
    def show_score(self):
        self.write(f'Score: {self.score}', font = ("Impact", 26, "bold"))
    def add_score(self):
        self.score += 1
        self.clear()
        self.show_score()