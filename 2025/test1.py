import random


class SparksPuzzle:
    def __init__(self, size=5):
        self.size = size
        self.solution_sparks = set()
        self.clues = {}  # (row, col): number
        self.user_sparks = set()
        self.user_crosses = set()
        self.generate_puzzle()

    def generate_puzzle(self):
        # 1. Place Sparks randomly but validly (Space Rule)
        # We try to fill about 25-30% of the grid with sparks
        attempts = 0
        target_sparks = int((self.size * self.size) * 0.3)

        while len(self.solution_sparks) < target_sparks and attempts < 100:
            r, c = random.randint(0, self.size - 1), random.randint(0, self.size - 1)
            if self._can_place_spark(r, c, self.solution_sparks):
                self.solution_sparks.add((r, c))
            attempts += 1

        # 2. Generate Clues
        # We place clues in some of the empty spots.
        # Not every empty spot gets a clue (to make it harder), but ensure enough to solve.
        all_coords = [(r, c) for r in range(self.size) for c in range(self.size)]
        random.shuffle(all_coords)

        for r, c in all_coords:
            if (r, c) not in self.solution_sparks:
                # 60% chance to reveal a number clue in empty spots
                if random.random() > 0.4:
                    val = self._calculate_clue_value(r, c, self.solution_sparks)
                    self.clues[(r, c)] = val

    def _can_place_spark(self, r, c, current_sparks):
        # Space Rule: No spark can touch horizontally or vertically
        neighbors = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in neighbors:
            if (r + dr, c + dc) in current_sparks:
                return False
        return True

    def _calculate_clue_value(self, r, c, spark_set):
        # Cross Rule: Count sparks in Row + Column
        count = 0
        for i in range(self.size):
            if (r, i) in spark_set: count += 1  # Check Row
            if (i, c) in spark_set: count += 1  # Check Col
        return count

    def print_board(self):
        print("\n    " + " ".join([str(i + 1) for i in range(self.size)]))
        print("   " + "+-" * self.size + "+")

        for r in range(self.size):
            row_label = chr(65 + r)  # A, B, C...
            row_str = f" {row_label} |"
            for c in range(self.size):
                if (r, c) in self.clues:
                    row_str += f"{self.clues[(r, c)]}|"
                elif (r, c) in self.user_sparks:
                    row_str += "*|"  # Spark
                elif (r, c) in self.user_crosses:
                    row_str += "x|"  # Crossed out
                else:
                    row_str += ".|"  # Empty/Unknown
            print(row_str)
        print("   " + "+-" * self.size + "+")

    def play(self):
        print("=== WELCOME TO SPARKS ===")
        print("Rules:")
        print("1. Numbers = Total Sparks in that Row AND Column.")
        print("2. Sparks (*) cannot touch Up/Down/Left/Right.")
        print("3. Commands: 'A1 *' (place spark), 'A1 x' (mark empty), 'A1 .' (clear)")
        print("4. Type 'check' to validate, 'solve' to give up.\n")

        while True:
            self.print_board()
            cmd = input("\n> ").strip().lower()

            if cmd == 'solve':
                self.user_sparks = self.solution_sparks
                print("\nShowing solution...")
                continue

            if cmd == 'check':
                self.check_win()
                continue

            # Parse input
            try:
                parts = cmd.split()
                if len(parts) != 2: raise ValueError

                coord_str = parts[0]
                action = parts[1]

                r = ord(coord_str[0].upper()) - 65
                c = int(coord_str[1:]) - 1

                if not (0 <= r < self.size and 0 <= c < self.size):
                    print("Coords out of bounds!")
                    continue

                if (r, c) in self.clues:
                    print("You cannot modify a Clue cell!")
                    continue

                if action == '*':
                    if (r, c) in self.user_crosses: self.user_crosses.remove((r, c))
                    self.user_sparks.add((r, c))
                elif action == 'x':
                    if (r, c) in self.user_sparks: self.user_sparks.remove((r, c))
                    self.user_crosses.add((r, c))
                elif action == '.':
                    if (r, c) in self.user_sparks: self.user_sparks.remove((r, c))
                    if (r, c) in self.user_crosses: self.user_crosses.remove((r, c))
            except:
                print("Invalid command. Try 'A1 *' or 'B2 x'")

    def check_win(self):
        # 1. Check if user found all sparks
        if self.user_sparks == self.solution_sparks:
            print("\n✨ SUCCESS! You found all the Sparks! ✨")
            return True

        # 2. Validate current board state
        errors = []

        # Check Space Rule
        for r, c in self.user_sparks:
            if not self._can_place_spark(r, c, self.user_sparks.difference({(r, c)})):
                errors.append(f"Space Violation at {chr(65 + r)}{c + 1} (touching another spark)")

        # Check Clues
        for (r, c), val in self.clues.items():
            current_val = self._calculate_clue_value(r, c, self.user_sparks)
            if current_val != val:
                errors.append(f"Clue {val} at {chr(65 + r)}{c + 1} is counting {current_val}")

        if not errors:
            print("So far so good! Keep going (you haven't found all sparks yet).")
        else:
            print("\n⚠️ Mistakes found:")
            for e in errors: print("- " + e)


if __name__ == "__main__":
    game = SparksPuzzle(size=5)  # Change size here for harder grids
    game.play()