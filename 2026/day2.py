
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.file_parsers import read_lines

from collections import Counter

def main():
    lines = read_lines(Path(__file__).resolve().parent / 'input/day1.txt')

    thelist = []

    for line in lines:
        thelist.append(int(line))


   # print(thelist)
   # thelist.sort()


  #  for i in range(0,len(thelist)):
  #      print(thelist[i])


    counts = Counter(thelist)
    top_three = counts.most_common()



    print("Day 1 Part 1 = ", top_three[0][0]*top_three[1][0]*top_three[2][0])
    print("Day 1 Part 2 = ", top_three[-1][0]*top_three[-2][0]*top_three[-3][0])



if __name__ == "__main__":
    main()
