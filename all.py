import pygame as g

g.init()
g.mouse.set_visible(False)

background = g.image.load('ovaloffice.jpg')
_, _, width, height = background.get_rect()
size = width, height
screen = g.display.set_mode(size)
dt = 1
clock = g.time.Clock()

def tick():
    global dt
    dt = clock.tick(60) / 1000
