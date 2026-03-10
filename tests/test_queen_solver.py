from __future__ import annotations

import sys
from pathlib import Path
from typing import List

import pytest

# Ensure the project root is on sys.path so `import src...` works under pytest
# without requiring external PYTHONPATH configuration.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.queen_solver import EightQueensSolver  # noqa: E402


def is_valid_solution(solution: List[int]) -> bool:
    """
    Validate an N-Queens solution represented as column indices per row.

    Rules:
    - Exactly one queen per row (implicit by representation)
    - No two queens share a column
    - No two queens share a diagonal
    """
    n = len(solution)
    if n == 0:
        return True

    # Columns must be in range and unique.
    if any((c < 0 or c >= n) for c in solution):
        return False
    if len(set(solution)) != n:
        return False

    diag1 = set()  # row - col
    diag2 = set()  # row + col
    for r, c in enumerate(solution):
        d1 = r - c
        d2 = r + c
        if d1 in diag1 or d2 in diag2:
            return False
        diag1.add(d1)
        diag2.add(d2)

    return True


def test_solve_n4_has_2_solutions() -> None:
    solver = EightQueensSolver()
    solutions = solver.solve(4)
    assert len(solutions) == 2
    assert all(is_valid_solution(sol) for sol in solutions)


def test_solve_n8_has_92_solutions() -> None:
    solver = EightQueensSolver()
    solutions = solver.solve(8)
    assert len(solutions) == 92
    assert all(is_valid_solution(sol) for sol in solutions)


def test_all_generated_solutions_are_valid_for_small_range() -> None:
    """
    Sanity check: for small n, all solutions returned should be valid.
    This test complements the count-based tests above.
    """
    solver = EightQueensSolver()
    for n in range(0, 9):
        solutions = solver.solve(n)
        assert all(is_valid_solution(sol) for sol in solutions)


def test_print_board_format_and_content() -> None:
    solver = EightQueensSolver()

    # A known valid 4-queens solution.
    solution = [1, 3, 0, 2]
    board = solver.print_board(solution)

    lines = board.splitlines()
    assert len(lines) == 4

    for row_idx, line in enumerate(lines):
        cells = line.split(" ")
        assert len(cells) == 4
        assert all(cell in {".", "Q"} for cell in cells)
        assert cells.count("Q") == 1
        assert cells[solution[row_idx]] == "Q"

    # Exact expected string (with spaces) for stable formatting.
    assert board == ". Q . .\n. . . Q\nQ . . .\n. . Q ."


def test_print_board_rejects_invalid_columns() -> None:
    solver = EightQueensSolver()
    with pytest.raises(ValueError):
        solver.print_board([0, 4])  # out-of-range for n=2

