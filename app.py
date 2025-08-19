import sys
from time import sleep

def hide_cursor():
    """Hide cursor in terminal"""
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

def show_cursor():
    """Show cursor again"""
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

def print_lyrics():
    lines = [
        ("I wanna da-", 0.06),
        ("I wanna dance in the lights", 0.05),
        ("I wanna ro-", 0.07),
        ("I wanna rock your body", 0.08),
        ("I wanna go-", 0.08),
        ("I wanna go for a ride", 0.068),
        ("Hop in the music and", 0.07),
        ("Rock your body", 0.08),
        ("Rock that body", 0.069),
        ("come on, come on", 0.035),
        ("Rock that body", 0.08),
    ]
    
    delays = [0.02, 1, 0.2, 1, 0.2, 0.8, 0.2, 0.5, 0.18, 0.1, 0.15]

    class colors:
        ORANGE = '\033[38;5;208m'
        YELLOW = '\033[93m'
        GOLD = '\033[33m'
        RESET = '\033[0m'

    hide_cursor()

    try:
        for i, (line, char_delay) in enumerate(lines):
            for char in line:
                if line == "Rock your body" or line == "Rock that body":
                    sys.stdout.write(f"{colors.ORANGE}{char}{colors.RESET}")
                elif "come on" in line:
                    sys.stdout.write(f"{colors.YELLOW}{char}{colors.RESET}")
                else:
                    sys.stdout.write(f"{colors.GOLD}{char}{colors.RESET}")
                sys.stdout.flush()
                sleep(char_delay)
            print()
            if i < len(delays):
                sleep(delays[i])
    finally:
        show_cursor()

if __name__ == "__main__":
    print_lyrics()