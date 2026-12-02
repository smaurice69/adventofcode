#!/usr/bin/env python3
"""
Echo Trails — terminal demo (no external dependencies)

How to play:
- Start by moving onto S (it auto-starts you on S in this demo).
- Move with W/A/S/D (no diagonals).
- U = undo, R = reset, Q = quit.

Echo rule:
If you step on a number N, the *next time* you step on that same number
must be exactly N steps later along your path.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

Grid = List[List[str]]

LEVEL: Grid = [
    ["S", ".", "2", ".", ".", "."],
    [".", "#", ".", ".", "3", "."],
    [".", "1", ".", "#", ".", "."],
    [".", ".", ".", "2", ".", "."],
    [".", "3", ".", ".", "1", "."],
    [".", ".", ".", ".", ".", "F"],
]


@dataclass(frozen=True)
class Pos:
    r: int
    c: int


def is_digit(cell: str) -> bool:
    return len(cell) == 1 and cell.isdigit() and cell != "0"


def find_cell(grid: Grid, target: str) -> Pos:
    for r, row in enumerate(grid):
        for c, v in enumerate(row):
            if v == target:
                return Pos(r, c)
    raise ValueError(f"Could not find {target} in grid")


def in_bounds(grid: Grid, p: Pos) -> bool:
    return 0 <= p.r < len(grid) and 0 <= p.c < len(grid[0])


def cell_at(grid: Grid, p: Pos) -> str:
    return grid[p.r][p.c]


def neighbors(p: Pos) -> Dict[str, Pos]:
    return {
        "W": Pos(p.r - 1, p.c),
        "S": Pos(p.r + 1, p.c),
        "A": Pos(p.r, p.c - 1),
        "D": Pos(p.r, p.c + 1),
    }


def validate_path(grid: Grid, path: List[Pos]) -> Tuple[bool, str, Dict[str, Tuple[int, int]], bool]:
    """
    Returns: (ok, message, open_echoes, win)
      open_echoes: digit -> (opened_index, due_index)
    """
    open_at: Dict[str, int] = {}  # digit -> index opened
    ok = True
    msg = "Valid so far."
    win = False

    for i, p in enumerate(path):
        v = cell_at(grid, p)
        if v == "#":
            return False, "You entered a blocked cell (#).", {}, False

        if is_digit(v):
            N = int(v)
            if v not in open_at:
                open_at[v] = i  # open requirement
            else:
                j = open_at[v]
                dist = i - j
                if dist != N:
                    return False, f"Echo broken: hit {v} again after {dist} steps (needed exactly {N}).", {}, False
                del open_at[v]  # close

        # missed deadlines check
        for d, j in list(open_at.items()):
            N = int(d)
            due = j + N
            if i > due:
                return False, f"Echo missed: you needed to hit {d} again at step {due}, but you're past it.", {}, False

    open_echoes = {d: (j, j + int(d)) for d, j in open_at.items()}

    if path:
        last = path[-1]
        if cell_at(grid, last) == "F" and not open_echoes:
            win = True
            msg = "Solved! You reached F with all echoes satisfied."
        elif not open_echoes:
            msg = "Valid so far (no open echoes)."
        else:
            msg = "Valid so far."

    return ok, msg, open_echoes, win


def render(grid: Grid, path: List[Pos], ok: bool, msg: str, open_echoes: Dict[str, Tuple[int, int]]) -> None:
    path_set = { (p.r, p.c) for p in path }
    head = path[-1] if path else None

    print("\n" * 2)
    print("Echo Trails — Terminal Demo")
    print("-" * 40)
    print("Controls: W/A/S/D move | U undo | R reset | Q quit")
    print()

    for r in range(len(grid)):
        row_out = []
        for c in range(len(grid[0])):
            v = grid[r][c]
            if v == "#":
                ch = "█"
            elif (r, c) in path_set:
                # Mark path cells
                if head and head.r == r and head.c == c:
                    ch = "@"
                else:
                    ch = "•"
                # keep start/finish visible under path marker by hinting
                if v == "S":
                    ch = "S"
                elif v == "F":
                    ch = "F"
            else:
                ch = " " if v == "." else v
            row_out.append(ch)
        print(" ".join(row_out))

    print()
    status = "OK" if ok else "INVALID"
    print(f"Status: {status} — {msg}")
    if open_echoes:
        parts = []
        for d in sorted(open_echoes.keys(), key=lambda x: int(x)):
            opened, due = open_echoes[d]
            parts.append(f"{d}: opened@{opened} → due@{due}")
        print("Open echoes:", " | ".join(parts))
    else:
        print("Open echoes: (none)")
    print(f"Path length: {len(path)}")
    print("-" * 40)


def main() -> None:
    grid = LEVEL
    start = find_cell(grid, "S")

    path: List[Pos] = [start]  # start on S automatically
    ok, msg, open_echoes, win = validate_path(grid, path)

    while True:
        render(grid, path, ok, msg, open_echoes)
        if win:
            print("🎉 Nice. Press R to replay or Q to quit.")
        cmd = input("Move> ").strip().upper()

        if not cmd:
            continue

        if cmd == "Q":
            print("Bye!")
            return

        if cmd == "R":
            path = [start]
            ok, msg, open_echoes, win = validate_path(grid, path)
            continue

        if cmd == "U":
            if len(path) > 1:
                path.pop()
            ok, msg, open_echoes, win = validate_path(grid, path)
            continue

        if cmd not in {"W", "A", "S", "D"}:
            print("Use W/A/S/D, or U, R, Q.")
            continue

        nxt = neighbors(path[-1])[cmd]
        if not in_bounds(grid, nxt):
            ok, msg, open_echoes, win = False, "Out of bounds.", open_echoes, False
            continue
        if cell_at(grid, nxt) == "#":
            ok, msg, open_echoes, win = False, "Blocked cell (#).", open_echoes, False
            continue
        if nxt in path:
            ok, msg, open_echoes, win = False, "No revisits allowed.", open_echoes, False
            continue

        path.append(nxt)
        ok, msg, open_echoes, win = validate_path(grid, path)


if __name__ == "__main__":
    main()
w