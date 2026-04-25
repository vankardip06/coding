import time
import sys

# ANSI color codes
RESET = "\033[0m"
FADE = "\033[90m"
WHITE = "\033[97m"
PURPLE = "\033[95m"

def type_writer(text, speed=0.065, color=WHITE):
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    sys.stdout.write(RESET + "\n")

def print_lyrics():
    lyrics = [
        "Ho, sochun ke milani te bolanga ki",
        "Teri taan gallan 'ch shiri",
        "Vekhegi mainu te sochegi keya tu",
        "Miti da banda main, tu taan pari",
        "",
        "Ishqe di galiyaan 'ch khoia ayy dil ve",
        "As lagaai ke jaaye tu mil ve",
        "Kol tere mainu an de, sohni",
        "Karaan main kitne jatan, oh, sohni?",
        "",
        "Dooron-dooron main vekhan tainu, sohanio",
        "Kahaan tu, kahaan main",
        "Dooron-dooron main vekhan tainu, sohanio",
        "Kahaan tu, kahaan main"
    ]

    delays = [
        1.2, 0.8, 1.0, 1.2, 0.8,
        1.3, 1.1, 1.0, 1.2, 0.8,
        1.6, 1.0, 1.6, 1.2
    ]

    # cinematic intro
    type_writer("🎧 Now Playing — Dooron Dooron", 0.05, PURPLE)
    time.sleep(0.6)
    type_writer("🖤 Distance hurts more when feelings are real...\n", 0.05, FADE)
    time.sleep(1.8)

    for i, line in enumerate(lyrics):
        if line == "":
            print()
            time.sleep(0.8)
        else:
            type_writer(line, 0.07, WHITE)
            time.sleep(delays[i])

    time.sleep(1)
    type_writer("\n💭 Kahaan tu... kahaan main.", 0.06, FADE)

print_lyrics()