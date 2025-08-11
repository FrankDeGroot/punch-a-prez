import pygame as g
import all
import os
import random

prez = g.image.load("prez.png")
prez_rect = prez.get_rect().inflate(-64, -64)
speed = [0, 0]

quotes_dir = os.path.join(os.path.dirname(__file__), "quotes")
quote_sounds = [
    g.mixer.Sound(os.path.join(quotes_dir, f))
    for f in os.listdir(quotes_dir)
    if f.lower().endswith(".mp3")
]

hide_timer = random.uniform(1, 5)
quote: g.mixer.Sound | None = None

def move_prez_to_random_position():
    x = random.randint(0, all.width - prez_rect.width)
    y = random.randint(0, all.height - prez_rect.height)
    prez_rect.left = x
    prez_rect.top = y

def draw():
    global prez_rect, hide_timer, quote
    if hide_timer > 0:
        hide_timer -= all.dt
    else:
        if quote:
            if quote.get_num_channels() > 0:
                all.screen.blit(prez, prez_rect.move(-32, -32))
            else:
                hide_timer = random.uniform(1, 5)
                quote = None
        else:
            quote = random.choice(quote_sounds)
            move_prez_to_random_position()
            quote.play()

def hit(rect: g.Rect) -> bool:
    if (
        quote is not None
        and quote.get_num_channels() > 0
        and prez_rect.colliderect(rect)
    ):
        quote.stop()
        return True
    else:
        return False