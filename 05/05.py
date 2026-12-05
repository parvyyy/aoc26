from typing import List
from itertools import product
import re

from collections import deque

DEFAULT_SCREEN = "0"

# NOTE: Generates all permutations (with replacement) of the instructions.
# Then, applies them to determine the resulting screen.

# Time Complexity: O(n ** 3)
def q1(instructions: List[str]):
    def operate(instructions: List[str]) -> int:
        screen = DEFAULT_SCREEN

        for instruction in instructions:

            if m := re.match(r"\[(\d+)\]", instruction):
                if screen == DEFAULT_SCREEN:
                    screen = f"{m.group(1)}"
                else:
                    screen += f"{m.group(1)}"

            elif m := re.match(r"\[\*(\d+)\]", instruction):
                screen = str(int(screen) * int(m.group(1)))

            elif m := re.match(r"\[\/(\d+)\]", instruction):
                screen = str(int(screen) // int(m.group(1)))

            elif m := re.match(r"\[(\d+)->(\d+)\]", instruction):
                screen = screen.replace(m.group(1), m.group(2))

            elif m := re.match(r"\[oct\]", instruction):
                screen = oct(int(screen))[2:]

            elif m := re.match(r"\[bksp\]", instruction):
                screen = screen[:-1]

                if not screen:
                    screen = DEFAULT_SCREEN

        return int(screen)

    instruction_permutations = list(product(instructions, repeat=3))

    reachable = set()
    for instruction_set in instruction_permutations:
        reachable.add(operate(instruction_set))

    return sum(reachable)

# NOTE: As the number of button presses is unknown, without an upperbound,
# this approach instead applies all the operations to every resulting screen.
# Screens previously seen are pruned. This is performed indefinitely until
# all paths have been explored.

# Time Complexity: O(k * n) where k is the number of unique reachable screens.
# Here, as the screen size is capped at 4, k is 11110.

MAX_SCREEN_LEN = 4

def q2(instructions: List[str]):
    def operate(screen, instruction):
        new_screen = None

        if m := re.match(r"\[(\d+)\]", instruction):
            if screen == DEFAULT_SCREEN:
                new_screen = f"{m.group(1)}"
            else:
                new_screen = screen + f"{m.group(1)}"

        elif m := re.match(r"\[\*(\d+)\]", instruction):
            new_screen = str(int(screen) * int(m.group(1)))

        elif m := re.match(r"\[\/(\d+)\]", instruction):
            new_screen = str(int(screen) // int(m.group(1)))

        elif m := re.match(r"\[(\d+)->(\d+)\]", instruction):
            new_screen = screen.replace(m.group(1), m.group(2))

        elif m := re.match(r"\[oct\]", instruction):
            new_screen = oct(int(screen))[2:]

        elif m := re.match(r"\[bksp\]", instruction):
            new_screen = screen[:-1]

            if not new_screen:
                new_screen = DEFAULT_SCREEN

        if not new_screen or len(new_screen) > MAX_SCREEN_LEN:
            return screen
        
        return new_screen

    visited = set()
    visited.add(DEFAULT_SCREEN)

    queue = deque([DEFAULT_SCREEN])

    while queue:
        curr_screen = queue.pop()

        for instruction in instructions:
            res = operate(curr_screen, instruction)

            if res in visited:
                continue

            queue.append(res)
            visited.add(res)
        
    visited = [int(v) for v in visited]

    return sum(visited)

def main():
    with open("input.txt", "r") as fp:
        inp = fp.readline()
        inp = inp.strip().split(" ")
    
    p1 = q1(inp)
    p2 = q2(inp)

    print(f"Day 1 Part 1: {p1}")
    print(f"Day 1 Part 2: {p2}")

if __name__ == "__main__":
    main()