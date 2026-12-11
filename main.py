from pathlib import Path
from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard
from blocks import Blocks
from tkinter import messagebox

BALL_RADIUS = 10
FRAME_MS = 10


def brick_collision(ball, block, previous_x, previous_y):
    """Return whether the ball entered the brick's horizontal or vertical face."""
    height, width, _ = block.shapesize()
    half_width = width * 10 + BALL_RADIUS
    half_height = height * 10 + BALL_RADIUS
    dx = ball.xcor() - block.xcor()
    dy = ball.ycor() - block.ycor()
    if abs(dx) > half_width or abs(dy) > half_height:
        return None

    # Determine the entering face using the previous ball position.
    was_outside_x = abs(previous_x - block.xcor()) > half_width
    was_outside_y = abs(previous_y - block.ycor()) > half_height
    if was_outside_x and not was_outside_y:
        return 'x'
    if was_outside_y and not was_outside_x:
        return 'y'
    if half_width - abs(dx) < half_height - abs(dy):
        return 'x'
    return 'y'


def main():
    # Create screen and game objects.
    screen = Screen()
    screen.title('Breakout')
    screen.setup(1400, 700)
    screen.bgpic(str(Path(__file__).with_name('img_background.gif')))
    screen.tracer(0)
    paddle = Paddle(screen=screen)
    blocks = Blocks()
    score_board = ScoreBoard()
    ball = Ball()

    # Register input handlers once.
    screen.listen()
    screen.onkey(paddle.move_right, 'Right')
    screen.onkey(paddle.move_left, 'Left')
    screen.cv.bind('<Motion>', paddle.move_paddle)

    def after_collision(block):
        blocks.delete_block(block)
        score_board.add_score()
        ball.increase_ball_speed()

    def game_step():
        if not score_board.game:
            return

        previous_x, previous_y = ball.position()
        ball.move_ball()

        # Bounce only when travelling toward an edge, and clamp the position.
        if ball.ycor() >= 340 and ball.y_move > 0:
            ball.sety(340)
            ball.y_bounce()
        if ball.xcor() >= 690 and ball.x_move > 0:
            ball.setx(690)
            ball.x_bounce()
        elif ball.xcor() <= -690 and ball.x_move < 0:
            ball.setx(-690)
            ball.x_bounce()

        # Detect a downward crossing of the paddle's top surface.
        paddle_top = paddle.ycor() + 5 + BALL_RADIUS
        if (ball.y_move < 0 and previous_y >= paddle_top >= ball.ycor()
                and abs(ball.xcor() - paddle.xcor()) <= 70 + BALL_RADIUS):
            ball.sety(paddle_top)
            ball.y_bounce()

        # Use each brick's actual dimensions and resolve one collision per step.
        for block in blocks.all_blocks:
            axis = brick_collision(ball, block, previous_x, previous_y)
            if axis == 'x':
                ball.x_bounce()
            elif axis == 'y':
                ball.y_bounce()
            else:
                continue
            after_collision(block)
            break

        if not blocks.all_blocks:
            score_board.game = False
            screen.update()
            messagebox.showinfo('Victory', 'You cleared every brick! Close the window to play again.')
            return

        if ball.ycor() <= -315:
            score_board.game = False
            screen.update()
            messagebox.showinfo('Game Over', 'You missed the ball. Close the window to try again.')
            return

        screen.update()
        if score_board.game:
            screen.ontimer(game_step, FRAME_MS)

    screen.update()
    screen.ontimer(game_step, FRAME_MS)
    screen.mainloop()


if __name__ == '__main__':
    main()
