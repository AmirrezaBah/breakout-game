from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard
from blocks import Blocks

#Create Screen
screen = Screen()
screen.title('Breakout')
screen.setup(1400, 700)
screen.bgpic('img_background.gif')

#Create Paddle
screen.tracer(0)
paddle = Paddle()

#Create Blocks
blocks = Blocks()

#Iniailize ScoreBoard
score_board = ScoreBoard()

#Initialize Ball
ball = Ball()

#Initialize game:
while score_board.game:
    ball.move_ball()
    screen.update()

    #Screen Listens For Keyboard Inputs
    screen.listen()

    #Key Bind
    screen.onkey(key = 'Right', fun = paddle.move_right)
    screen.onkey(key = 'Left', fun = paddle.move_left)

screen.mainloop()