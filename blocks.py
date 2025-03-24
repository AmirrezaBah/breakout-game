from turtle import Turtle
import random
from CONSTANTS import BLOCKS_COLORS, BLOCKS_STARTING_X_POSITION, BLOCKS_STARTING_Y_POSITION, NUM_BLOCKS_PER_ROW

class Blocks:
    def __init__(self):
        #Starting Position of Blocks on X and Y axes
        self.all_blocks = []
        self.starting_x_position  = BLOCKS_STARTING_X_POSITION
        self.starting_y_position = BLOCKS_STARTING_Y_POSITION
        self.all_colors = BLOCKS_COLORS
        self.initialize_blocks()
    def initialize_blocks(self):
        #Number of Rows
        for row in range(0, 15, 2):
            row_color = self.all_colors.pop(random.randrange(len(self.all_colors)))
            #Number of Blocks per Row
            for block_num in range(NUM_BLOCKS_PER_ROW):
                block = Turtle()
                block.shape('square')
                block.color(row_color)
                block.penup()
                block.shapesize(stretch_len = random.uniform(4.5, 5), stretch_wid = 2)
                block.teleport(x = self.starting_x_position + (block_num * 117),
                               y= self.starting_y_position - (row * 25))
                self.all_blocks.append(block)
    def delete_block(self, block: Turtle):
        self.all_blocks.remove(block)
        block.hideturtle()
        block.clear()
        del block
