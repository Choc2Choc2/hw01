from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class EightQueensSolver:
    """
    Eight Queens (N-Queens) solver using backtracking.

    A solution is represented as a list of length n, where the i-th element is
    the column index of the queen placed on row i.
    Example (n=8): [0, 4, 7, 5, 2, 6, 1, 3]
    """

    def solve(self, n: int) -> List[List[int]]:
        """
        Solve the N-Queens problem for an n x n board.

        Args:
            n: Board size and number of queens. Must be >= 0.

        Returns:
            A list of all solutions. Each solution is a list of column indices,
            one per row.
        """
        if n < 0:
            raise ValueError("n must be >= 0")

        solutions: List[List[int]] = []
        placement: List[int] = [-1] * n  # placement[row] = col

        # Track used columns and diagonals to check conflicts in O(1).
        # diag1 indexes (row - col) range: [-(n-1), (n-1)] -> shift by (n-1)
        # diag2 indexes (row + col) range: [0, 2n-2]
        used_cols = [False] * n
        used_diag1 = [False] * (2 * n - 1)
        used_diag2 = [False] * (2 * n - 1)

        def backtrack(row: int) -> None:
            """Try to place queens starting from the given row."""
            if row == n:
                # Copy current placement as an immutable snapshot for solutions.
                solutions.append(placement.copy())
                return

            for col in range(n):
                d1 = row - col + (n - 1)
                # Anti-diagonal (top-right to bottom-left): constant (row + col)
                d2 = row + col

                if used_cols[col] or used_diag1[d1] or used_diag2[d2]:
                    continue

                # Choose: place queen at (row, col).
                placement[row] = col
                used_cols[col] = True
                used_diag1[d1] = True
                used_diag2[d2] = True

                # Explore.
                backtrack(row + 1)

                # Un-choose: remove queen and restore state.
                placement[row] = -1
                used_cols[col] = False
                used_diag1[d1] = False
                used_diag2[d2] = False

        backtrack(0)
        return solutions

    def print_board(self, solution: List[int]) -> str:
        """
        Render a single solution as a printable board string.

        Uses 'Q' for queens and '.' for empty cells.

        Args:
            solution: A list where solution[row] is the queen's column index.

        Returns:
            A multi-line string visualization of the board.
        """
        n = len(solution)
        if any((col < 0 or col >= n) for col in solution):
            raise ValueError("solution must contain valid column indices in [0, n)")

        rows: List[str] = []
        for r, c in enumerate(solution):
            row = ["."] * n
            row[c] = "Q"
            rows.append(" ".join(row))
        return "\n".join(rows)

