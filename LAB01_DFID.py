class Puzzle:
    def __init__(self, initial_state, goal_state):
        self.initial_state = initial_state
        self.goal_state = goal_state

    def depth_limited_search(self, state, depth, visited):
        """Performs Depth-Limited Search (DLS) up to a given depth."""
        if state == self.goal_state:
            return [state]
        if depth == 0:
            return None

        state_tuple = tuple(tuple(row) for row in state)
        visited.add(state_tuple)

        for move in self.generate_moves(state):
            move_tuple = tuple(tuple(row) for row in move)
            if move_tuple not in visited:
                result = self.depth_limited_search(move, depth - 1, visited)
                if result is not None:
                    return [state] + result

        visited.discard(state_tuple)
        return None

    def iddfs(self):
        """Implement Iterative Deepening Depth-First Search to solve the puzzle."""
        # Solvability check BEFORE running search
        if not self.is_solvable(self.initial_state):
            return None  # Signal unsolvable

        for depth in range(0, 1000):
            print(f"  Searching at depth limit: {depth}...")
            visited = set()
            result = self.depth_limited_search(self.initial_state, depth, visited)
            if result is not None:
                return result

        return None

    def generate_moves(self, state):
        """Generate valid moves from the current state."""
        moves = []
        # Find the blank tile (0)
        blank_row, blank_col = 0, 0
        for i in range(4):
            for j in range(4):
                if state[i][j] == 0:
                    blank_row, blank_col = i, j
                    break

        # Directions: up, down, left, right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in directions:
            new_row, new_col = blank_row + dr, blank_col + dc
            if 0 <= new_row < 4 and 0 <= new_col < 4:
                new_state = [row[:] for row in state]
                new_state[blank_row][blank_col], new_state[new_row][new_col] = \
                    new_state[new_row][new_col], new_state[blank_row][blank_col]
                moves.append(new_state)

        return moves

    def is_solvable(self, state):
        """
        Check if the given state is solvable.
        For a 4x4 puzzle:
          - Count inversions in the flattened list (ignoring 0).
          - Find the row of the blank tile counted from the bottom (1-indexed).
          - If blank is on an even row from bottom -> solvable if inversions is odd.
          - If blank is on an odd row from bottom  -> solvable if inversions is even.
        """
        flat = [num for row in state for num in row if num != 0]

        # Count inversions
        inversions = 0
        for i in range(len(flat)):
            for j in range(i + 1, len(flat)):
                if flat[i] > flat[j]:
                    inversions += 1

        # Find blank row from bottom (1-indexed)
        blank_row_from_bottom = 0
        for i in range(4):
            for j in range(4):
                if state[i][j] == 0:
                    blank_row_from_bottom = 4 - i  # rows 4,3,2,1 from top

        if blank_row_from_bottom % 2 == 0:  # even row from bottom
            return inversions % 2 == 1      # inversions must be odd
        else:                               # odd row from bottom
            return inversions % 2 == 0      # inversions must be even


# ─────────────────────────────────────────────
# Helper utilities
# ─────────────────────────────────────────────

def print_state(state):
    """Pretty-print a single puzzle state."""
    for row in state:
        print("  " + "  ".join(f"{n:2}" if n != 0 else "   " for n in row))


def print_solution(solution, label="Solution"):
    """Print every step of the solution path."""
    print(f"\n{'='*50}")
    print(f"  {label}")
    print(f"{'='*50}")
    print(f"  Total moves: {len(solution) - 1}\n")
    for step, state in enumerate(solution):
        print(f"  Step {step}:")
        print_state(state)
        print()


def run_test(label, initial_state, goal_state):
    """Run IDDFS on one test case and display results."""
    print(f"\n{'#'*60}")
    print(f"  TEST: {label}")
    print(f"{'#'*60}")

    print("\n  Initial State:")
    print_state(initial_state)
    print("\n  Goal State:")
    print_state(goal_state)

    puzzle = Puzzle(initial_state, goal_state)

    # ── Solvability Check ──
    solvable = puzzle.is_solvable(initial_state)
    print(f"\n  Solvability Check: {'✔ SOLVABLE' if solvable else '✘ NOT SOLVABLE'}")

    if not solvable:
        print("  → Skipping search (puzzle is unsolvable).")
        return

    # ── Run IDDFS ──
    print("\n  Running IDDFS...")
    solution = puzzle.iddfs()

    if solution:
        print_solution(solution, label=f"Solution for: {label}")
    else:
        print("  No solution found.")


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────

def main():
    goal_state = [[1, 2, 3, 4],
                  [5, 6, 7, 8],
                  [9, 10, 11, 12],
                  [13, 14, 15, 0]]

    # ── Test 1: Provided initial configuration (1 move away) ──
    initial_provided = [[1,  2,  3,  4],
                        [5,  6,  7,  8],
                        [9,  10, 11, 12],
                        [13, 14, 0,  15]]
    run_test("Provided Configuration (1 move)", initial_provided, goal_state)

    # ── Test 2: Solvable configuration (2 moves away) ──
    initial_solvable = [[1,  2,  3,  4],
                        [5,  6,  7,  8],
                        [9,  10, 11, 12],
                        [13, 0,  14, 15]]
    run_test("Solvable Configuration (2 moves)", initial_solvable, goal_state)

    # ── Test 3: Unsolvable configuration (swap tiles 14 & 15) ──
    initial_unsolvable = [[1,  2,  3,  4],
                          [5,  6,  7,  8],
                          [9,  10, 11, 12],
                          [13, 15, 14, 0]]
    run_test("Unsolvable Configuration (swapped 14 & 15)", initial_unsolvable, goal_state)


if __name__ == "__main__":
    main()


