from turtle import Turtle
from CONSTANTS import PEN_COLOR

class ScoreBoard(Turtle):
    def __init__(self):
        #Scorebord Characteristics
        super().__init__()
        self.hideturtle()
        self.penup()
        self.teleport(x = -600, y = 300)
        self.pencolor(PEN_COLOR)
        self.write('Score: ', font = ("Impact", 26, "bold"))