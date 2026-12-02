"""Day 6 solution."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.file_parsers import read_lines
from utils.utils import split_ints
#import hashlib


def main():
    lines = read_lines(
        Path(__file__).resolve().parent / "input/day6.txt"
    )

    lights = [bytearray(1000) for _ in range(1000)]

    for line in lines:
        parts = line.split()
        x1, y1 = map(int, parts[-3].split(","))
        x2, y2 = map(int, parts[-1].split(","))

        if parts[0] == "toggle":
            for y in range(y1, y2 + 1):
                for x in range(x1, x2 + 1):
                    lights[y][x] ^= 1
        else:
            value = 1 if parts[1] == "on" else 0
            fill = bytes([value]) * (x2 - x1 + 1)

            for y in range(y1, y2 + 1):
                lights[y][x1:x2 + 1] = fill

    print("White pixels:", sum(sum(row) for row in lights))

    lights.clear()

    lights = [[0] * 1000 for _ in range(1000)]

    for line in lines:
        parts = line.split()
        x1, y1 = map(int, parts[-3].split(","))
        x2, y2 = map(int, parts[-1].split(","))

        if parts[0] == "toggle":
            for y in range(y1, y2 + 1):
                for x in range(x1, x2 + 1):
                    lights[y][x] += 2
        else:
            value = 1 if parts[1] == "on" else -1
            for y in range(y1, y2 + 1):
                for x in range(x1, x2 + 1):
                    lights[y][x] += value
                    if lights[y][x] < 0:
                        lights[y][x] = 0

    print("White pixels:", sum(sum(row) for row in lights))

if __name__ == "__main__":
    main()


