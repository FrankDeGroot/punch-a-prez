import pygame as g
import all
import prez
import score

fist = g.image.load('fist.png')
fist_rect = fist.get_rect()
punch_flash = g.image.load('punch.png')
punch_rect = punch_flash.get_rect()
punch_sound = g.mixer.Sound('punch.mp3')
punch_count = 0
punching = False
kaching_sound = g.mixer.Sound('kaching.mp3')
miss_sound = g.mixer.Sound('miss.mp3')

def handle(event: g.event.Event):
    global punch_count, punching
    match event.type:
        case g.MOUSEBUTTONDOWN:
            if not punching:
                punching = True
                if prez.hit(fist_rect):
                    punch_sound.play()
                    punch_count = 10
                    kaching_sound.play()
                    score.hit()
                else:
                    punch_sound.play(1, 100)
                    miss_sound.play(1, 400)
                    score.miss()
        case _:
            pass

def draw():
    global punch_count, punching
    if punch_count:
        punch_count -= 1
        punch_rect.center = g.mouse.get_pos()
        all.screen.blit(punch_flash, punch_rect)
    else:
        punching = False
    fist_rect.center = g.mouse.get_pos()
    all.screen.blit(fist, fist_rect)
