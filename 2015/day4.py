"""Day 4 solution."""

#from calendar import c
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.file_parsers import read_lines
from utils.utils import split_ints
import hashlib

#s = "GeeksforGeeks"
#res = hashlib.md5(s.encode())
#print(res.hexdigest())

def main():
    """Run the Day 1 solution."""
  #  lines = read_lines(Path(__file__).resolve().parent / 'input/day3.txt')

    secret_key = "iwrupvqb"
    num = 0
    for i in range(1000000):
        ts = secret_key+str(i)
        res = hashlib.md5(ts.encode()).hexdigest()
        if res.startswith("00000"):
            print(f"The first five characters are zeros at i = {i}")
            break


    for i in range(10000000):
        ts = secret_key+str(i)
        res = hashlib.md5(ts.encode()).hexdigest()
        if res.startswith("000000"):
            print(f"The first six characters are zeros at i = {i}")
            break





  #  s = "GeeksforGeeks"
  #  res = hashlib.md5(s.encode())
  #  print(res.hexdigest())

    print ("Day 1 a = ", 1)



    print ("Day 1 b = ", 2)
    


if __name__ == "__main__":
    main()
