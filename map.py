from setting import *

text_map = [
    "WWWWWWWWWWWW",
    "W..........W",
    "W....W.....W",
    "W....WWW...W",
    "W.WW.......W",
    "W.WW....W..W",
    "W..........W",
    "WWWWWWWWWWWW",
]

world_map = set()
for j,row in enumerate(text_map):
    for i,symbol in enumerate(row):
        if symbol == "W":
            world_map.add((i*TILE, j*TILE))
