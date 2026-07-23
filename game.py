from GRID import Grid
from blocksz import *
import os
import random
from pygame import*
from BLOCKZ import Block
import copy

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SOUNDS_DIR = os.path.join(BASE_DIR, "Sounds")

class Game:#juste pour organizer
    def __init__(self):
        self.grid = Grid()
        self.blocksz = [LBlock(), JBlock(), IBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
        self.current_block = self.get_random_block()#quand ca commence ca fait aleatoirement un block
        self.next_block = self.get_random_block()
        self.game_over = False
        self.score = 0
        self.rotate_sound = mixer.Sound(os.path.join(SOUNDS_DIR, "rotate.ogg"))
        self.clear_sound = mixer.Sound(os.path.join(SOUNDS_DIR, "clear.ogg"))
        self.counter = 0
        self.STOCK = NOTHING()

        mixer.music.load(os.path.join(SOUNDS_DIR, "music.ogg"))
        mixer.music.play(-1)#le -1 ca veut dire a l'infinie
    def get_random_block(self):
        if len(self.blocksz) == 0:
            self.blocksz = [LBlock(), JBlock(), IBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
        block = random.choice(self.blocksz)
        self.blocksz.remove(block)
        return block
    def draw(self,fenetre):
        self.grid.draw(fenetre)
        self.current_block.draw(fenetre,11,11)
        if self.next_block.id == 3:
            self.next_block.draw(fenetre, 255, 290)
        elif self.next_block.id == 4:
            self.next_block.draw(fenetre, 255, 280)
        else:
            self.next_block.draw(fenetre, 270, 270)
        if self.STOCK.id != 8:
            if self.STOCK.id ==3:
                IBlock().draw(fenetre,280,470)
            if self.STOCK.id ==1:
                LBlock().draw(fenetre,280,470)
            if self.STOCK.id ==2:
                JBlock().draw(fenetre,280,470)
            if self.STOCK.id==4:
                OBlock().draw(fenetre,280,470)
            if self.STOCK.id ==5:
                SBlock().draw(fenetre,280,470)
            if self.STOCK.id ==6:
                TBlock().draw(fenetre,280,470)
            if self.STOCK.id ==7:
                ZBlock().draw(fenetre,280,470)
        
    def move_left(self):
        self.current_block.move(0, -1)#on bouge le block de -1 collumns grace a la fonction move en BLOCKSZ
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.move(0, 1)

    def move_right(self):
        self.current_block.move(0, 1)
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.move(0, -1)

    def move_down(self):
        self.current_block.move(1, 0)
        if self.block_inside() == False or self.block_fits() == False:
            if self.counter == 2:
                self.counter = 0
            if self.counter == 3:
                self.counter = 1
            self.current_block.move(-1, 0)
            self.lock_block()

    def block_inside(self):
        tiles = self.current_block.get_cell_positions()
        for tile in tiles:
            if self.grid.is_inside(tile.ligne, tile.column) == False:
                return False
        return True

    def lock_block(self):
        tiles = self.current_block.get_cell_positions()
        for position in tiles:
            self.grid.grid[position.ligne][position.column] = self.current_block.id
        self.current_block = self.next_block
        self.next_block = self.get_random_block()
        rows_cleared = self.grid.clear_full_rows()
        if rows_cleared > 0:
            self.clear_sound.play()
            self.update_score(rows_cleared, 0)
        if self.block_fits() == False:
            self.game_over = True

    def reset(self):
        self.grid.reset()
        self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
        self.current_block = self.get_random_block()
        self.next_block = self.get_random_block()
        self.score = 0
        self.STOCK = NOTHING()
        mixer.music.play(-1)

    def block_fits(self):
        tiles = self.current_block.get_cell_positions()
        for tile in tiles:
            if self.grid.is_empty(tile.ligne, tile.column) == False:
                return False
        return True

    def rotate(self):
        self.current_block.rotate()
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.undo_rotation()
        else:
            self.rotate_sound.play()
    def update_score(self, lines_cleared, move_down_points):
        GAME_UPDATE = USEREVENT
        PLUS =0
        if lines_cleared == 1:
            self.score += 100
            PLUS += 20
            if PLUS >= 190:
                PLUS = 180
            time.set_timer(GAME_UPDATE,200-PLUS)
        elif lines_cleared == 2:
            self.score += 300
            PLUS += 20
            if PLUS >=190:
                PLUS = 180
            time.set_timer(GAME_UPDATE,200-PLUS)
        elif lines_cleared == 3:
            self.score += 500
            PLUS += 20
            if PLUS >= 190:
                PLUS = 180
            time.set_timer(GAME_UPDATE,200-PLUS)
        self.score += move_down_points
    def stock_block(self):
        if self.counter ==1:
            self.current_block =self.STOCK
            self.STOCK = NOTHING()
            self.counter = 2
        if self.counter == 0:
            self.liste_Blocks = [LBlock(), JBlock(), IBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
            self.STOCK = self.liste_Blocks[(self.current_block.id-1)]
            self.current_block = self.next_block
            self.next_block = self.get_random_block()
            self.counter = 3
        
        
