from typing import List
from collections import Counter

# Time Complexity: O(m)
def q1(instructions: List[str]):
    def colorToIdx(c: str) -> int:
        match c:
            case "r": return 0
            case "o": return 1
            case "y": return 2
            case "g": return 3
            case "b": return 4
            case "v": return 5

    curr = colorToIdx("r")

    distance = 0
    for instruction in instructions:
        nextt = colorToIdx(instruction)
        step_size = (nextt - curr - 1) % 6 + 1

        distance += step_size
        curr = nextt

    return distance

# Time Complexity: O(m)
def q2(instructions):
    freq = Counter(instructions)

    # Rearrange them such that the ordering is "r", "v", "b", "g", "y", "o".
    instructions = "r" * freq["r"] + "v" * freq["v"] + "b" * freq["b"] + \
                   "g" * freq["g"] + "y" * freq["y"] + "o" * freq["o"]

    return q1(instructions)

def main():
    with open("input.txt", "r") as fp:
        inp = fp.readline()
        inp = inp.strip()

        # NOTE: Cannot `split` with an empty seperator.
        inp = list(inp)
    
    p1 = q1(inp)
    p2 = q2(inp)

    print(f"Day 1 Part 1: {p1}")
    print(f"Day 1 Part 2: {p2}")

if __name__ == "__main__":
    main()