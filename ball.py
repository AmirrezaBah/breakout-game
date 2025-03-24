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
        #Pixels to Move at Each Movement (Start)
        self.x_move = 0.5
        self.y_move = 0.5
    def move_ball(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)
    def y_bounce(self):
        self.y_move *= -1
        if abs(self.y_move) < 0.2:
            self.y_move += 0.2 if self.y_move > 0 else -0.2
    def x_bounce(self):
        self.x_move *= -1
    def increase_ball_speed(self):
        self.x_move *= 1.02  # Increase by 10%
        self.y_move *= 1.02