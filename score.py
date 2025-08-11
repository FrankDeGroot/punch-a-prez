import pygame as g
import all

title_font = g.font.Font(None, 64)
title = title_font.render("Punch-a-Prez and get Philthy Rich", True, (10, 10, 10))
title_pos = title.get_rect(centerx = all.screen.get_width() / 2, y = 10)

score = 0
score_font = g.font.Font(None, 32)

def draw():
    all.screen.blit(all.background, (0, 0))
    all.screen.blit(title, title_pos)
    score_text = score_font.render(f"Score $ {score},000,000,000", True, (50, 50, 50))
    score_pos = score_text.get_rect(centerx = all.screen.get_width() / 2, y = 74)
    all.screen.blit(score_text, score_pos)

def hit():
    global score
    score += 1

def miss():
    global score
    if score > 0:
        score -= 1
