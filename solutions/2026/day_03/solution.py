# description: https://adventofcode.com/2026/day/3
# explanation: https://advent-of-code.xavd.id/writeups/2026/day/3/


from solutions.base import StrSplitSolution, answer
from solutions.utils.graphs import parse_grid


class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    def _solve(self, /, include_diagonals=False) -> int:
        forest = parse_grid(self.input, ignore_chars=".")

        total = 0
        assert len(self.input) == len(self.input[0]), "not a square forest"
        forest_size = len(self.input)

        for row, col in forest:
            # check every possible square size that fits in the forest
            # we only have to check up to the size a square could fit
            # part 2 uses row + size, so a size bigger than `forest_size - row` won't find a square for either part
            for size in range(1, forest_size - row):
                if (
                    # bottom left
                    (row + size, col) in forest
                    # top right
                    and (row, col + size) in forest
                    # bottom right
                    and (row + size, col + size) in forest
                ):
                    total += 1

                if include_diagonals:
                    for offset in range(1, size):
                        if (
                            # left
                            (row + size - offset, col - offset) in forest
                            # right
                            and (row + offset, col + size - offset) in forest
                            # bottom
                            and (row + size, col + (size - offset * 2)) in forest
                        ):
                            total += 1
        return total

    @answer(322)
    def part_1(self) -> int:
        return self._solve()

    @answer(1281)
    def part_2(self) -> int:
        return self._solve(include_diagonals=True)
