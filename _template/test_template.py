# TDD: Write this file FIRST. Run pytest — it should FAIL (red).
# Only then implement solve() in the problem file until tests pass (green).
# Finally refactor, keeping tests green.

import pytest
from category.problem_name import solve  # fix import before using


@pytest.mark.parametrize(
    "input_val, expected",
    [
        # (input, expected_output),
        # Add cases from problem examples and edge cases
    ],
)
def test_solve(input_val, expected):
    assert solve(input_val) == expected


def test_solve_edge_cases():
    pass
