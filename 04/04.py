from typing import List

# Time Complexity: O(n * m ** 2)
def q1(barcodes: List[List[str]]) -> int:
    # Extracts the `ith` terms from the array & checks that
    # they are equivalent. It ensures that other than the missing
    # components ("?"), all `ith` terms are the same colour.
    def isRepeated(arr: List[List[str]], k: int) -> bool:
        for i in range(k):
            ith = set()

            for ls in arr:
                if len(ls) <= i:
                    continue

                ith.add(ls[i])

            if "?" in ith:
                ith.remove("?")

            # If greater, these are representing multiple colours.
            if len(ith) > 1:
                return False

        return True

    num_instructions = 0

    for barcode in barcodes:
        for k in range(1, len(barcode) + 1):
            # Create windows of size `k`
            barcode_windowed = [barcode[i:i + k] for i in range(0, len(barcode), k)]

            if isRepeated(barcode_windowed, k):
                num_instructions += k

                break

    return num_instructions

# Time Complexity: O((n * m) ** 2)
def q2(barcode: List[str]):
    # Extracts the `ith` terms from the array & checks that
    # they are equivalent. It ensures that other than the missing
    # components ("?"), all `ith` terms are the same colour.
    def isRepeated(arr: List[List[str]], k: int) -> bool:
        for i in range(k):
            ith = set()

            for ls in arr:
                if len(ls) <= i:
                    continue

                ith.add(ls[i])

            if "?" in ith:
                ith.remove("?")

            # If greater, these are representing multiple colours.
            if len(ith) > 1:
                return False

        return True

    num_instructions = 0

    for k in range(1, len(barcode) + 1):
        # Create windows of size `k`
        barcode_windowed = [barcode[i:i + k] for i in range(0, len(barcode), k)]

        if isRepeated(barcode_windowed, k):
            num_instructions += k

            break

    return num_instructions

def main():
    with open("input.txt", "r") as fp:
        inp = fp.readlines()
        inp = [line.strip() for line in inp]

        inp1 = [list(line) for line in inp]
        p1 = q1(inp1)

        inp2 = [char for ls in inp for char in ls]
        p2 = q2(inp2)

    print(f"Day 1 Part 1: {p1}")
    print(f"Day 1 Part 2: {p2}")

if __name__ == "__main__":
    main()