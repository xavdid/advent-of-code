# description: https://adventofcode.com/2026/day/2
# explanation: https://advent-of-code.xavd.id/writeups/2026/day/2/

from collections import Counter, deque

from solutions.base import TextSolution, answer


def build_distance_map():
    instructions = deque("roygbv")
    distances: dict[str, dict[str, int]] = {}
    num_instructions = len(instructions)

    for _ in range(num_instructions):
        start, *rest = instructions
        # insert elements biggest to smallest!
        res = {start: num_instructions}
        for idx, c in enumerate(reversed(rest)):
            res[c] = num_instructions - 1 - idx

        distances[start] = res

        # build the map from the next position
        instructions.rotate()

    return distances


class Solution(TextSolution):
    _year = 2026
    _day = 2

    @answer(3895)
    def part_1(self) -> int:
        distances = build_distance_map()

        total = 0
        current = "r"

        for target in self.input:
            total += distances[current][target]
            current = target

        return total

    @answer(6337)
    def part_2(self) -> int:
        distances = build_distance_map()
        available_steps = Counter(self.input)

        total = 0
        current = "r"

        for _ in self.input:
            for target, distance in distances[current].items():
                if available_steps[target]:
                    available_steps[target] -= 1
                    total += distance
                    current = target
                    break

        return total
