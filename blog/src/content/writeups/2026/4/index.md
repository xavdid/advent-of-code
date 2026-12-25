---
year: 2026
day: 4
slug: "2026/day/4"
title: "Perilous Pier"
# concepts: []
pub_date: "2026-12-24"
---

## Part 1

I didn't start on this for a couple of days because the answer didn't jump out at me immediately (like the early days usually do). I didn't come up with a clever way to generate plausible instructions.

But it's only day 4... do we need to be clever? What if we just tried everything? Let's give it a shot and see where we get!

First things first: we need a way to verify that a set of instructions can produce a barcode. The potential instructions need to loop indefinitely while we compare each letter to the corresponding one in the barcode. If the barcode has a `?`, it's an automatic match, otherwise it's a real comparison. There are some stdlib functions that make this pretty easy:

```python
from collections.abc import Iterable
from itertools import cycle


def can_produce(instructions: Iterable[str], barcode: str) -> bool:
    return all(
        True if r == "?" else l == r  # `?`s always match
        for l, r in zip(cycle(instructions), barcode)
    )
```

`cycle` loops its input infinitely and `zip` stops as soon as either of its inputs end (which is good, otherwise we'd have an infinite loop).

Next, we check each line and generate each possible barcode. The simplest way is just to try every possible input string for a given size:

```python
...


class Solution(StrSplitSolution):
    def part_1(self) -> int:
        total = 0

        for line in self.input:
            letters = set(line)

            # in each of these cases, a single letter repeated will work
            if len(letters) == 1 or (len(letters) == 2 and "?" in letters):
                total += 1
                continue

            for size in range(2, len(line) + 1):
                if any(
                    can_produce(attempt, line)
                    for attempt in product(letters - {"?"}, repeat=size)
                ):
                    total += size
                    break
            else:
                raise ValueError("unable to match!")

        return total
```

We start by bailing early if we know the line can be solved without further computation: a single letter (with optional `?`) only needs a single repeated character. And when generating a possible input, we only use the letters in the line, ignoring `?` (since it makes us check more cases, but doesn't change the answer).

This ran in ~.3 seconds, so we can move on!

## Part 2

Well, that success was short lived. This is an AoC classic- do something computationally intensive but small enough that you can brute force it in Part 1, then do the same but much bigger in part 2. There are 2.8 trillion ways to make a 16 letter string out of 6 letters (and the real real input will be much longer). So we'll have to come at this a different way.

Reading the prompt again, I'm struck by the fact that we don't actually care _what_ the solution instruction is, just **how long one would need to be**. That's a very different puzzle!

Let's work backwards. For a given barcode, instructions of length `N` will produce that barcode if, after splitting the barcode into chunks of length `N`, each chunk is equal (while accounting for `?`). For example, the string `ab?a?c` can be split into chunks of various lengths using Python 3.12's `iterools.batched`:

```py
from itertools import batched

for length in range(2, 5):
    print(list(batched("ab?a?c", length)))

# [
#   ('a', 'b'),
#   ('?', 'a'),
#   ('?', 'c')
# ]
# [
#   ('a', 'b', '?'),
#   ('a', '?', 'c')
# ]
# [
#   ('a', 'b', '?', 'a'),
#   ('?', 'c')
# ]
```

Lengths `2` and `4` don't produce identical chunks (e.g. `"ab"` and `"?a"` aren't compatible), but length `3` works! So there exists a length 3 instruction that, when looped, would fit our input. (In this case it's `abc`, but we don't actually care what it is.)

Writing out the Python code to solve this involves another trip into `itertools`:

```py
from itertools import batched, zip_longest


def find_instruction_width(barcode: str) -> int:
    for width in range(1, len(barcode)):
        found = True
        chunks = batched(barcode, width)
        for letters in zip_longest(*chunks, fillvalue="?"):
            s = set(letters)
            if len(s) == 1 or (len(s) == 2 and "?" in s):
                continue
            found = False
            break

        if found:
            return width

    return len(barcode)  # if nothing smaller works, the input itself must
```

There are a couple of touches at play here. First is `zip(*some_iterable)`, which "rotates" the input:

```py
list(
    zip(
        *[
            "abc",
            "def",
            "ghi",
        ]
    )
)
# [
#     ("a", "d", "g"),
#     ("b", "e", "h"),
#     ("c", "f", "i"),
# ]
```

Each element is passed to `zip` as a separate argument (thanks to Python's spread operator: `*`) and is thus split between the resulting elements by index; tthe first result has the first element from each input, the second has all the seconds, etc.

But, like we mentioned above, `zip` ends as soon as any of its inputs are exhausted. But we need to check _every_ chunk. If we didn't, we could miss invalid comparisons. For example, the problem with `abcabdab` at width 3 is only evident if we make it to the third chunk:

```py
from itertools import batched, zip_longest

list(zip(*batched("abcabdab", 4)))
# => [('a', 'a', 'a'), ('b', 'b', 'b')]
# looks good!

list(zip_longest(*batched("abcabdab", 3), fillvalue="?"))
# => [('a', 'a', 'a'), ('b', 'b', 'b'), ('c', 'd', '?')]
# but it's not!
```

By default, `zip_longest` fills in with `None`, but we can use `?` to compare smaller chunks without any extra logic.

Anyway, we can shorten the above into a nice little comprehension:

```py
def find_instruction_width(barcode: str) -> int:
    for width in range(1, len(barcode)):
        if all(
            len(s := set(letters)) == 1 or (len(s) == 2 and "?" in s)
            for letters in zip_longest(*batched(barcode, width), fillvalue="?")
        ):
            return width

    return len(barcode)
```

And since this works for both parts, our actual answers are now 1-liners:

```py
...


class Solution(StrSplitSolution):
    def part_1(self) -> int:
        return sum(map(find_instruction_width, self.input))

    def part_2(self) -> int:
        return find_instruction_width("".join(self.input))
```
