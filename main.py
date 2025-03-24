from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard
from blocks import Blocks
from tkinter import messagebox

#Create Screen
screen = Screen()
screen.title('Breakout')
screen.setup(1400, 700)
screen.bgpic('img_background.gif')

#Delete Block, Add Score, Increase Ball Speed
def after_collision(block):
    blocks.delete_block(block=block)
    score_board.add_score()
    ball.increase_ball_speed()

#Create Paddle
screen.tracer(0)
paddle = Paddle(screen = screen)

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

    #Detect Collision with Upper Edge
    if ball.ycor() >= 330:
        ball.y_bounce()

    #Detect Collision with Vertical Edges
    if ball.xcor() >= 680 or ball.xcor() <= -680:
        ball.x_bounce()

    #Detect Collision with Paddle
    if ball.distance(paddle) <= 70 and ball.ycor() <= -285:
        ball.y_bounce()

    #Detect Collision with Blocks
    for collide_block in blocks.all_blocks:
        if ball.distance(collide_block) < 54 and abs(ball.ycor() - collide_block.ycor()) <= 30:
            if 50 <= abs(ball.xcor() - collide_block.xcor()) <= 65:
                ball.x_bounce()
                after_collision(block = collide_block)
                break
            ball.y_bounce()
            after_collision(block = collide_block)

    #Endgame Sequences
    if not blocks.all_blocks:
        score_board.game = False
        messagebox.showinfo(title = 'You Have Beaten Breakout!',
                            message = 'Congratulations!!!🥳🎉🎊You Have Achieved '
                                      'What Very Few People on Earth Have!\n'
                                      'Would You Like  to Restart the Game?')

    if ball.ycor() <= -315:
        messagebox.showinfo(title = 'You Missed the Ball!😭',
                            message = "Unfortunate! You'll Get it Next Time!")
        score_board.game = False

    #Screen Listens For Keyboard Inputs
    screen.listen()

    #Key Bind
    screen.onkey(key = 'Right', fun = paddle.move_right)
    screen.onkey(key = 'Left', fun = paddle.move_left)
    screen.cv.bind('<Motion>', func = paddle.move_paddle)

screen.mainloop()