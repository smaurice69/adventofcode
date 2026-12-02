"""Day 1 solution."""

#from calendar import c
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.file_parsers import read_lines


def main():
    """Run the Day 1 solution."""
    lines = read_lines(Path(__file__).resolve().parent / 'input/day1.txt')

    instructions = lines[0]
    position = 1
    thefloor = 0
    residx = 0

    for instruction in instructions:
        if instruction == '(':
            thefloor += 1
        elif instruction == ')':
            thefloor -= 1
        if thefloor == -1:
            if residx == 0:
                residx = position
        position += 1


    #for i in range(len(num)):
    #    if num[i] == num[(i + 1) % len(num)]:
    #        tmpsum += int(num[i])

    print ("Day 1 a = ", thefloor)
    print ("Day 1 b = ", residx)
    


if __name__ == "__main__":
    main()
