# Breakout — Python Arcade Game

A desktop recreation of the classic Breakout arcade game, implemented in Python using the standard-library Turtle and Tkinter modules. The project demonstrates object-oriented programming, event-driven input, collision detection, and game-state management.

## Features

- Keyboard and mouse control of the paddle.
- Ball movement and collision detection against walls, the paddle, and bricks.
- A field of 96 bricks arranged in eight rows, with randomized row colors and brick widths.
- Score tracking and progressive difficulty: the ball's movement increments increase by 6% after each brick is destroyed until a safe speed cap is reached.
- Victory and defeat notifications through Tkinter dialogs.

## Requirements

- Python 3 (3.11 or 3.12 recommended).
- Turtle and Tkinter, both part of the Python standard library. On some Linux distributions, Tkinter must be installed separately (for example, `sudo apt install python3-tk` on Debian or Ubuntu).
- A graphical desktop environment capable of displaying the 1400 × 700 game window.

No third-party Python packages are required.

## Getting started

Clone the repository and launch the game from its root directory:

```bash
git clone https://github.com/AmirrezaBah/breakout-game.git
cd breakout-game
python main.py
```

On systems where Python 3 is invoked as `python3`, use `python3 main.py` instead. The bundled background image is resolved relative to the script.

## Controls and gameplay

| Input | Action |
| --- | --- |
| Left arrow | Move the paddle left |
| Right arrow | Move the paddle right |
| Mouse movement | Position the paddle horizontally |

Keep the ball in play by deflecting it with the paddle. Each destroyed brick adds one point to the score. Clear all bricks to win; missing the ball ends the game. To start another round, close the game window and run the program again.

## Project structure

| File | Responsibility |
| --- | --- |
| `main.py` | Window initialization, main game loop, collision handling, input bindings and end-game conditions |
| `ball.py` | Ball movement, bounce behavior and speed progression |
| `paddle.py` | Paddle representation and keyboard/mouse input handling |
| `blocks.py` | Brick generation, layout and removal |
| `scoreboard.py` | Score rendering and game-state tracking |
| `CONSTANTS.py` | Shared configuration values, colors and initial positions |
| `img_background.gif` | Background image asset |

## Implementation notes

The game uses a scheduled Turtle update loop with a nominal 10 ms interval. The ball's position is advanced on each step, and collision checks determine whether to reverse its horizontal or vertical movement. Dedicated classes encapsulate the behavior of the ball, paddle, bricks and scoreboard, while the entry point coordinates interactions between these components.

Collision detection uses the brick dimensions, a simplified ball bounding box, and directional wall and paddle checks rather than a full physics engine. Ball speed is capped to reduce missed collisions. The event loop is not a precision timer, so rendering performance can still affect speed. The current implementation is a single-round desktop application without an in-game restart mechanism.

## Author

Amirreza Bahmani
