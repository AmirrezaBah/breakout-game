from turtle import Turtle
from CONSTANTS import PADDLE_COLOR, PADDLE_PIXEL_MOVEMENT, PADDLE_STARTING_Y

class Paddle(Turtle):
    def __init__(self, screen):
        super().__init__()
        #Paddle Shape
        self.shape('square')
        self.color(PADDLE_COLOR)
        self.shapesize(stretch_wid = 0.5, stretch_len = 7)
        self.penup()
        self.screen = screen
        #The Num of Pixels to Move
        self.x_move = PADDLE_PIXEL_MOVEMENT
        #Starting Position
        self.sety(PADDLE_STARTING_Y)
    #Move Right By 10 Pixels
    def move_right(self):
        if self.xcor() < 630:
            self.setx(self.xcor() + self.x_move)
    #Move Left By 10 Pixels
    def move_left(self):
        if self.xcor() > -630:
            self.setx(self.xcor() - self.x_move)
    def move_paddle(self, event):
        self.setx(event.x - self.screen.window_width() // 2)
