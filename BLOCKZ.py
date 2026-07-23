#pour representer les bloques ont les imagines dans une grille de 4*4 et on met leurs formes dans des listes
#inheritance c'est une methode que nous permets de creer une class que a les attributs de une autre class et que on peut ajouter des choses, comme ca on ne repete pas la meme class tout le temps
#on parle donc de "an inherited class"
#on va creer la class block et des inherited class de elle de chaque block
from colorz import Colors
from pygame import*
from position import Position
class Block:
    def __init__(self,id):
        self.id = id
        self.cells ={}
        self.cell_size = 30
        self.ligne_offset=0
        self.column_offset=0
        self.rotation_state = 0
        self.colors =Colors.get_cell_colors()
    def move(self,lignes,clumns):
        self.ligne_offset += lignes
        self.column_offset += clumns
    def get_cell_positions(self):
        tiles = self.cells[self.rotation_state]
        moved_tiles=[]
        for positions in tiles:
            positions = Position(positions.ligne +self.ligne_offset, positions.column +self.column_offset)
            moved_tiles.append(positions)
        return moved_tiles
    def rotate(self):
        self.rotation_state += 1
        if self.rotation_state == len(self.cells):
            self.rotation_state = 0

    def undo_rotation(self):#en tout cas ca sort de la fenetre quand sa rotate
        self.rotation_state -= 1
        if self.rotation_state == -1:
            self.rotation_state = len(self.cells) - 1
        
    def draw(self,fenetre,offset_x,offset_y):
        tiles = self.get_cell_positions()
        for tile in tiles:
            tile_rect = Rect(offset_x +tile.column * self.cell_size,offset_y +tile.ligne * self.cell_size, self.cell_size -1, self.cell_size -1)
            draw.rect(fenetre, self.colors[self.id], tile_rect)

