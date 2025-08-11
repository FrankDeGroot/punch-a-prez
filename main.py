import sys
import pygame as g
import all
import score
import fist
import prez

g.display.set_caption("Punch-a-Prez")

while True:
    score.draw()
    for event in g.event.get():
        match event.type:
            case g.QUIT:
                sys.exit()
            case _:
                pass
        fist.handle(event)
    prez.draw()
    fist.draw()
    g.display.flip()
    all.tick()
    