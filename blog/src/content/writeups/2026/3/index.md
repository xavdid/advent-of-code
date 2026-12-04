---
year: 2026
day: 3
slug: "2026/day/3"
title: "Foggy Forest"
# concepts: []
# pub_date: "TBD"
---

## Part 1

Ah, AoC and grid puzzles; a classic pairing. So classic that I've got a whole [helper method for parsing grids](https://github.com/xavdid/advent-of-code/blob/0d02c49d3e65d412a9999608620c0d4770a871b5/solutions/utils/graphs.py#L90-L120). It parses a file into a dict with `(row, col)` keys and the character as the value.

It can ignore characters, which is useful if we are only worried about a specific thing (such as today's trees). From there, tasks like iterating and checking presence are fast and simple dict operations! ...which is extra useful today, when we have to look at each ~~point~~ tree and see what other trees line up.

A square is just 4 trees at fixed distances from each other. So if we look at each tree and treat as the top-left corner of a potential square, then we know exactly where the other trees would need to be. If we find all 3, it's a bingo! Squares can be any size, so we'll need to check at a bunch of distances.

Let's see how that looks:

```py
class Solution(StrSplitSolution):
    def part_1(self) -> int:
        forest = parse_forest(self.input, ignore_chars=".") # custom helper, see above
        # => { (0, 0): '#', (0, 4): '#', (2, 2): '#', ... }

        total = 0
        assert len(self.input) == len(self.input[0]), "not a square forest"
        forest_size = len(self.input)

        for row, col in forest:
            # check every possible square size that fits in the forest
            for size in range(1, forest_size):
                if (
                    # bottom left
                    (row + size, col) not in forest
                    # top right
                    or (row, col + size) not in forest
                    # bottom right
                    or (row + size, col + size) not in forest
                ):
                    continue

                # if we didn't bail, it's a square!
                total += 1

        return total
```

There's some extra checking to get the grid size (and ensure that `len(self.input)` doesn't give a different answer than `len(self.input([0])`) but it's a pretty straightforward approach.

I also like that I don't have to track the trees of found squares. Since we treat each element in `forest` as the top left corner _only_, there's no chance of finding a duplicate. Pretty slick!

## Part 2
