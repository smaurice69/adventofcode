"""Day 5 solution."""

#from calendar import c
from pathlib import Path


import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.file_parsers import read_lines
from utils.utils import split_ints
#import hashlib

def numaeiou(thestring):
    nums = 0
    if thestring.find("a") != -1:
        nums += thestring.count("a")
    if thestring.find("e") != -1:
        nums += thestring.count("e")
    if thestring.find("i") != -1:
        nums += thestring.count("i")
    if thestring.find("o") != -1:
        nums += thestring.count("o")
    if thestring.find("u") != -1:
        nums += thestring.count("u")
    return nums

def twiceinarow(thestring):
    for i in range(0,len(thestring)-1):
        if thestring[i] == thestring[i+1]:
            return True
    return False

def notbadchars(thestring):
    # not contain the strings ab, cd, pq, or xy,
    if thestring.find("ab") != -1:
        return False
    elif thestring.find("cd") != -1:
        return False
    elif thestring.find("pq") != -1:
        return False
    elif thestring.find("xy") != -1:
        return False

    return True

def chkstr(thestring):
    if numaeiou(thestring) > 2 and twiceinarow(thestring) == True and notbadchars(thestring) == True:
        return True
    return False

#It contains a pair of any two letters that appears at least twice in the string without overlapping,
# like xyxy (xy) or aabcdefgaa (aa), but not like aaa (aa, but it overlaps).

def pairtwice(thestring):
    for i in range(0, len(thestring) - 3):
        for j in range(i+2, len(thestring)-1):
           # print(f"i = {i}, j = {j}")
            if thestring[i] == thestring[j] and thestring[i+1] == thestring[j+1]:
                return True
    return False


# 0 1 2 3 4 5
# a b c d a b

#It contains at least one letter which repeats with exactly one letter between them, like xyx,
# abcdefeghi (efe), or even aaa.

def repeatbump(thestring):
    for i in range(0, len(thestring) - 2):
        if thestring[i] == thestring[i+2]:
            return True
    return False

def chkstr2(thestring):
    if repeatbump(thestring) == True and pairtwice(thestring) == True:
        return True
    else:
        return False


def main():
    """Run the Day 1 solution."""
    lines = read_lines(Path(__file__).resolve().parent / 'input/day5.txt')

  #  line = "haegwjzuvuyypxyu"

   # print("Answer: %d" % numaeiou(line))
   # print("Answer: %d" % twiceinarow(line))
   # print("Answer: %d" % notbadchars(line))

    goodcnt = 0
    goodcnt2 = 0
    for line in lines:
      #  print(f"Line: {line}: good: {chkstr(line)}, numaeiou: {numaeiou(line)}, twiceinarow: {twiceinarow(line)}, notbadchars: {notbadchars(line)} ")
        if chkstr(line):
            goodcnt += 1
        if chkstr2(line):
            goodcnt2 += 1




    print ("Day 1 a = ", goodcnt)

    print ("Day 1 b = ", goodcnt2)

    pairtwice("abcdab")


if __name__ == "__main__":
    main()
