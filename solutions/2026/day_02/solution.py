# description: https://adventofcode.com/2026/day/2
# explanation: https://advent-of-code.xavd.id/writeups/2026/day/2/

from collections import Counter, deque
from itertools import cycle

from ...base import TextSolution, answer


class Solution(TextSolution):
    _year = 2026
    _day = 2

    @answer(3895)
    def part_1(self) -> int:
        locations = enumerate(cycle("roygbv"))
        distance = 0
        for c in self.input:
            while (loc := next(locations))[1] != c:
                continue

            distance = loc[0]

        return distance

    @answer(6337)
    def part_2(self) -> int:
        available_steps = Counter(self.input)
        locations = deque("rvbgyo")

        distance = 0
        for _ in range(len(self.input)):
            for d, l in enumerate(locations):
                if available_steps[l]:
                    available_steps[l] -= 1
                    to_move = 6 - d
                    distance += to_move
                    locations.rotate(-d)
                    break

        return distance
