from turtle import Turtle
from CONSTANTS import BALL_SPEED, BALL_COLOR, BALL_STARTING_Y_POSITION

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        #Ball Shape
        self.hideturtle()
        self.shape('circle')
        self.color(BALL_COLOR)
        self.penup()
        self.speed(BALL_SPEED)
        #Teleport Ball to Starting Position
        self.sety(y = BALL_STARTING_Y_POSITION)
        self.showturtle()
