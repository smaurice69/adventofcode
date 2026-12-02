"""Day 3 solution."""

#from calendar import c
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.file_parsers import read_lines
from utils.utils import split_ints


def main():
    """Run the Day 1 solution."""
    lines = read_lines(Path(__file__).resolve().parent / 'input/day3.txt')

    visited = {(0, 0)}
    cur_x = 0
    cur_y = 0
    line = lines[0]

    for ch in line:
        if ch == '<':
            cur_x -= 1
        elif ch == '>':
            cur_x += 1
        elif ch == '^':
            cur_y -= 1
        elif ch == 'v':
            cur_y += 1
        else:
            print("Error")

        visited.add((cur_x,cur_y))

    print ("Day 1 a = ", len(visited))

    visited.clear()
    visited = {(0, 0)}

    x1 = 0
    x2 = 0
    y1 = 0
    y2 = 0
    turn = 0  # 0 = santa, 1 = robosanta



    for ch in line:
        if ch == '<':
            if turn == 0:
                x1 -= 1
            else:
                x2 -= 1
        elif ch == '>':
            if turn == 0:
                x1 += 1
            else:
                x2 += 1
        elif ch == '^':
            if turn == 0:
                y1 -= 1
            else:
                y2 -= 1
        elif ch == 'v':
            if turn == 0:
                y1 += 1
            else:
                y2 += 1
        else:
            print("Error")

        visited.add((x1,y1))
        visited.add((x2,y2))
        if turn == 0:
            turn = 1
        else:
            turn = 0


    print ("Day 1 b = ", len(visited))
    


if __name__ == "__main__":
    main()
