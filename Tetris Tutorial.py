import os
from pygame import*
from sys import*
from game import Game
from colorz import Colors
import copy

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SOUNDS_DIR = os.path.join(BASE_DIR, "Sounds")

init()
#ne pas toucher
title_font = font.Font(None, 40)
score_surface = title_font.render("Score", True, Colors.white)
next_surface = title_font.render("Next", True, Colors.white)
Stock_surface = title_font.render("Stock", True, Colors.white)

game_over_surface = title_font.render("GAME OVER", True, Colors.white)

score_rect = Rect(320, 55, 170, 60)
next_rect = Rect(320, 215, 170, 180)
STOCK_rect = Rect(320, 430, 170, 180)
fenetre = display.set_mode((500,620))
display.set_caption("TUTORIAL TETRIS")#prenom de la fenetre
fps = time.Clock()#controler les fps
bleu= (212, 115, 212)
game =Game()
GAME_UPDATE = USEREVENT
time.set_timer(GAME_UPDATE,200)
UNE_FOIS=1
#boucle principal
while True:
    for events in event.get():#la on prend tout les evenemnts de pygame et on les met dans une liste que on va analyser, si un de ses evenement c'est le QUIT evenement(clicker dans la croix pour sortir)  donc on sort de la boucle
        if events.type == QUIT:
            quit()#sortir de la boucle
            exit()#arreter le programme
        if events.type == KEYDOWN:
            if game.game_over == True:
                game.game_over = False
                game.reset()
                UNE_FOIS=1
            if events.key == K_LEFT and game.game_over == False:
                game.move_left()
            if events.key == K_RIGHT and game.game_over == False:
                game.move_right()
            if events.key == K_DOWN and game.game_over == False:
                game.move_down()
            if events.key == K_UP and game.game_over == False:
                game.rotate()
            if events.key == K_F5 and game.game_over == False:
                fenetre = display.set_mode((500,620), FULLSCREEN)
            if events.key == K_F4 and game.game_over == False and fenetre == display.set_mode((500,620), FULLSCREEN):
                fenetre = display.set_mode((500,620))
            if events.key == K_p and game.game_over == False:
                game.stock_block()
        if events.type == GAME_UPDATE and game.game_over == False:
            game.move_down()
    score_value_surface = title_font.render(str(game.score), True, Colors.white)       
    fenetre.fill(bleu)#faire la fenetre bleue
    fenetre.blit(score_surface, (365, 20, 50, 50))
    fenetre.blit(next_surface, (375, 180, 50, 50))
    draw.rect(fenetre, Colors.light_blue, score_rect, 0, 10)
    draw.rect(fenetre, Colors.light_blue, next_rect, 0, 10)
    draw.rect(fenetre, Colors.dark_blue, STOCK_rect, 0, 10)
    fenetre.blit(next_surface, (375, 180, 50, 50))
    fenetre.blit(Stock_surface, (370, 400, 50, 50))
    game.draw(fenetre)
    fenetre.blit(score_value_surface, score_value_surface.get_rect(centerx = score_rect.centerx, centery = score_rect.centery))#calculates how to put the score in the middle automatically
    if game.game_over == True:
        fenetre.blit(game_over_surface, (320, 450, 50, 50))
        mixer.music.stop()
        if UNE_FOIS == 1:
            mixer.Sound(os.path.join(SOUNDS_DIR, "game_over.wav")).play(0)
            UNE_FOIS=0
    display.update()
    fps.tick(60)

    
          