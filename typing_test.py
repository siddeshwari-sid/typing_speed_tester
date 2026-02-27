import curses
import time

TEXT = "The quick brown fox jumps over the lazy dog, is a sentence containing all the letters of the alphabet."

def speed(stdscr):
    typed_text = []
    start_time = time.time()

    stdscr.nodelay(True)

    while True:
        stdscr.clear()

        seconds_passed = max(time.time() - start_time, 1)
        cpm = int(len(typed_text) / (seconds_passed / 60))
        wpm = round(cpm / 5, 2)

        show_speed(stdscr, TEXT, typed_text, cpm, wpm, seconds_passed)
        stdscr.refresh()

        if "".join(typed_text) == TEXT:
            stdscr.nodelay(False)
            break

        try:
            key = stdscr.getch()
        except:
            continue

        if key == 27:  # ESC
            break

        if key in (curses.KEY_BACKSPACE, 127, 8):
            if typed_text:
                typed_text.pop()

        elif 0 <= key <= 255 and len(typed_text) < len(TEXT):
            typed_text.append(chr(key))


def show_speed(stdscr, text, typed_text, cpm, wpm, seconds_passed):
    stdscr.addstr(0, 0, text)

    stdscr.addstr(2, 0, f"Seconds elapsed : {round(seconds_passed, 2)}")
    stdscr.addstr(3, 0, f"Characters per minute : {cpm}")
    stdscr.addstr(4, 0, f"Words per minute (WPM): {wpm}")

    for i, char in enumerate(typed_text):
        color = curses.color_pair(1)
        if char != text[i]:
            color = curses.color_pair(2)

        stdscr.addstr(0, i, char, color)


def main(stdscr):
    curses.curs_set(1)
    curses.start_color()

    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)

    while True:
        speed(stdscr)
        stdscr.addstr(6, 0, "Finished! Press ESC to exit or any key to retry.")
        key = stdscr.getch()
        if key == 27:
            break

curses.wrapper(main)