
import pygame
import sys
import time

# ---------- CONFIG ----------
WIDTH, HEIGHT = 900, 500
FONT_SIZE = 38
TEXT_COLOR = (230, 230, 230)
BG_COLOR = (8, 10, 25)

WORD_DELAY_SLOW = 0.45   # emotional words
WORD_DELAY_FAST = 0.28   # normal flow
LINE_PAUSE = 1.6
VERSE_PAUSE = 2.2
# ----------------------------

lyrics = [
    ("Jaati nahi teri yaadein, kasam se,", WORD_DELAY_SLOW),
    ("Ki dil ka bharam hai tu", WORD_DELAY_SLOW),

    ("", 0),

    ("Baaki nahi ab koi sharam, jaanan,", WORD_DELAY_FAST),
    ("Ek dharam hai tu", WORD_DELAY_SLOW),

    ("", 0),

    ("Jo kehti thi, Mat piyo na,", WORD_DELAY_FAST),
    ("Meri jaan, zehar hai ye", WORD_DELAY_SLOW),

    ("", 0),

    ("Use dekhta hoon, koi gair chhuye,", WORD_DELAY_FAST),
    ("Ab aur zehar kya piyoon", WORD_DELAY_SLOW),
]

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paaro – Lyric Sync")
clock = pygame.time.Clock()

font = pygame.font.SysFont("serif", FONT_SIZE, bold=True)

def draw_text(text):
    surface = font.render(text, True, TEXT_COLOR)
    rect = surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(surface, rect)

def type_line(line, delay):
    words = line.split(" ")
    current = ""

    for word in words:
        current += word + " "
        screen.fill(BG_COLOR)
        draw_text(current.strip())
        pygame.display.update()
        time.sleep(delay)

    time.sleep(LINE_PAUSE)

# -------- MAIN --------
for line, speed in lyrics:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(BG_COLOR)
    pygame.display.update()

    if line.strip() == "":
        time.sleep(VERSE_PAUSE)
    else:
        type_line(line, speed)

pygame.quit()
sys.exit()