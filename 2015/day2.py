"""Day 2 solution."""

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
    lines = read_lines(Path(__file__).resolve().parent / 'input/day2.txt')

    total_paper_use = 0
    feet_of_ribbon = 0
    for line in lines:
        a = split_ints(line,"x")
        l = a[0]
        w = a[1]
        h = a[2]
        #2*l*w + 2*w*h + 2*h*l
        s1 = 2*l*w
        s2 = 2*w*h
        s3 = 2*h*l
        s_extra = min(s1,s2,s3) // 2
        f1 = 2*(l+h)
        f2 = 2*(l+w)
        f3 = 2*(h+w)
        box_volume = l*w*h


        total_paper_use += s1 + s2+ s3 + s_extra
        feet_of_ribbon += min(f1,f2,f3) + box_volume






    print ("Day 1 a = ", total_paper_use)
    print ("Day 1 b = ", feet_of_ribbon)
    


if __name__ == "__main__":
    main()
