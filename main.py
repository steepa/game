import pygame as pg
import sys
from setting import *
from player import Player
import math
from map import world_map
from ray_casting import ray_casting
pg.init()
pg.display.set_caption("3d")
screen = pg.display.set_mode((1200,800))
clock = pg.time.Clock()

player = Player()

play = True
while play:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            sys.exit()
    screen.fill((0,0,0))
    player.update()

    ray_casting(screen,player.pos,player.angle)

    pg.draw.circle(screen,(0,220,0),player.pos,10)
    pg.draw.line(screen,(0,220,0),player.pos,(player.x + WIDTH * math.cos(player.angle),
                                             player.y + HEIGHT * math.sin(player.angle)))
    for x,y in world_map:
        pg.draw.rect(screen,(40,40,40),(x,y,TILE,TILE),2)


    pg.display.update()
    clock.tick(FPS)




