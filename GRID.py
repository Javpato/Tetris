from pygame import*
from colorz import Colors
class Grid:#une class c'est comme un createur d'object avec une structure specifique, elles ont des differentes caracteristiques que on peut appelé, de plus elles ont des "methods" que c'est juste des fonctions dedans les "class"
    def __init__(self):#init c'est pour inisialiser la class automatiquement une fois elle est appelé et self c'est juste le nom donnée et peux etre changer par n'importe quoi
        self.nb_lignes = 20
        self.nb_colms = 10
        self.cell_size = 30
        self.grid = [[0 for i in range(self.nb_colms)] for j in range(self.nb_lignes)]
        self.colors = Colors.get_cell_colors()

    def print_grid(self):
        for ligne in range(self.nb_lignes):
            for column in range(self.nb_colms):
                print(self.grid[ligne][column], end = "")
            print()
            
    def get_cell_colors(self):
        dark_grey = (26, 31, 40)
        green = (47, 230, 23)
        red = (232, 18, 18)
        orange = (226, 116, 17)
        yellow = (237, 234, 4)
        purple = (166, 0, 247)
        cyan = (21, 204, 209)
        blue = (13, 64, 216)
        return [dark_grey,green,red,orange,yellow,purple,cyan,blue]

    def draw(self, fenetre):
        for ligne in range(self.nb_lignes):
            for column in range(self.nb_colms):
                cell_value=self.grid[ligne][column] #il va a tout les casses du tetris et leur donne la valeur de la grille donc 0 si il y a rien etc
                cell_rect = Rect(column*self.cell_size+11,ligne*self.cell_size+11,self.cell_size-1,self.cell_size-1)#Rect c'est une "method"(donc une fonction) que nous permet de créer une aire rectangulaire, les premiers deux sont les coordonées x et y et le reste la largeur et longeur
                draw.rect(fenetre,self.colors[cell_value],cell_rect)#donc la chose des couleurs donne une couleur depandant de la valeur de la casse
    def is_inside(self, ligne, column):
        if ligne >= 0 and ligne < self.nb_lignes and column >= 0 and column < self.nb_colms:
            return True
        return False
    def is_empty(self, ligne, column):
        if self.grid[ligne][column] == 0:
            return True
        return False
    def is_row_full(self, ligne):
        for column in range(self.nb_colms):
            if self.grid[ligne][column] == 0:
                return False
        return True
    def clear_row(self, ligne):
        for column in range(self.nb_colms):
            self.grid[ligne][column] = 0
    def move_row_down(self, ligne, nb_lignes):
        for column in range(self.nb_colms):
            self.grid[ligne+nb_lignes][column] = self.grid[ligne][column]
            self.grid[ligne][column] = 0
    def clear_full_rows(self):
        completed = 0
        for ligne in range(self.nb_lignes-1, 0, -1):
            if self.is_row_full(ligne):
                self.clear_row(ligne)
                completed += 1
            elif completed > 0:
                self.move_row_down(ligne, completed)
        return completed
    def reset(self):
            for ligne in range(self.nb_lignes):
                for column in range(self.nb_colms):
                    self.grid[ligne][column] = 0
