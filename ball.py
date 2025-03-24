from turtle import Turtle
from CONSTANTS import BALL_SPEED, BALL_COLOR, BALL_STARTING_Y_POSITION
import random

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        #Ball Shape
        self.hideturtle()
        self.shape('circle')
        self.color(BALL_COLOR)
        self.penup()
        randomizer = [-1, 1]
        self.speed(BALL_SPEED)
        #Teleport Ball to Starting Position
        self.sety(y = BALL_STARTING_Y_POSITION)
        self.showturtle()
        #Current Coordinates
        self.x_position = self.xcor()
        self.y_position = self.ycor()
        #Pixels to Move at Each Movement
        self.move = 1
        #Movement Randomizer
        self.x_direction = random.choice(randomizer) * self.move
    def move_ball(self):
        self.x_position += self.x_direction
        self.y_position += self.move
        self.goto(self.x_position, self.y_position)
