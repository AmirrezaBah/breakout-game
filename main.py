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
    #Move Ball and Update Screen
    ball.move_ball()
    screen.update()
    #Detect Collision with Vertical Edges
    if ball.xcor() > 690 or ball.xcor() < -690:
        ball.x_bounce()
    #Detect Collision with Paddle
    if ball.distance(paddle) < 70 and ball.ycor() < -280:
        ball.y_bounce()
    #Detect Collision with Blocks
    for collide_block in blocks.all_blocks:
        if ball.distance(collide_block) < 55 and abs(ball.ycor() - collide_block.ycor()) < 30:
            if 40 <= abs(ball.xcor() - collide_block.xcor()) <= 60:
                ball.x_bounce()
                blocks.delete_block(block=collide_block)
                score_board.add_score()
                break
            ball.y_bounce()
            blocks.delete_block(block = collide_block)
            score_board.add_score()



    #Screen Listens For Keyboard Inputs
    screen.listen()

    #Key Bind
    screen.onkey(key = 'Right', fun = paddle.move_right)
    screen.onkey(key = 'Left', fun = paddle.move_left)

screen.mainloop()