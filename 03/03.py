from typing import List

# Time Complexity: O(nm * min(n, m))
type Point = tuple[int, int]
def q1(grid: List[List[str]]) -> int:
    n, m = len(grid), len(grid[0])

    # Returns the four coordinates that make up a square
    # which has a side-length of `s` and a top-left coordinate
    # of `cell`
    def getSquareCoords(cell: Point, s: int):
        r, c = cell

        # Out of bounds check
        assert r + s < m and c + s < n

        return ((r, c), (r + s, c), (r, c + s), (r + s, c + s))

    def isSquare(coords: List[Point]):
        return all(grid[r][c] == "#" for r, c in coords)

    cnt = 0
    for r in range(n):
        for c in range(m):
            if grid[r][c] != "#":
                continue

            maxx_s = min(n - r, m - c)

            for s in range(1, maxx_s):
                coords = getSquareCoords((r, c), s)
                cnt += isSquare(coords)

    return cnt

# Time Complexity: O((nm) ** 2)
# NOTE: A more efficient solution will pair all "#" cells and test all
# squares created through this pairing. This reduces the complexity to
# O(k ** 2), where k is the number of pairs.
def q2(grid: List[List[str]]):
    n, m = len(grid), len(grid[0])

    # Returns the four coordinates that make up a square
    # which has a side-length of `sqrt(h ** 2 + v ** 2)` 
    # and a top-left coordinate of `cell`
    def getSquareCoords(cell: Point, h: int, v: int):
        r, c = cell

        # Out of bounds
        if r + v + h >= n or c - v < 0:
            return None

        return ((r, c), (r + v, c + h), (r + v + h, c + h - v), (r + h, c - v))

    def isSquare(coords: List[Point]):
        return all(grid[r][c] == "#" for r, c in coords)

    cnt = 0
    for r in range(n):
        for c in range(m):
            if grid[r][c] != "#":
                continue

            # NOTE: Either one of the horizontal or vertical shift
            # must begin at 1 to avoid single-# squares from registering.
            for h in range(0, m - c):
                for v in range(1, n - r):
                    coords = getSquareCoords((r, c), h, v)

                    # NOTE: There may be a way to improve the bounds on h & v
                    # to remain within bounds - as was achieved in P1.
                    if coords:
                        cnt += isSquare(coords)

    return cnt

def main():
    with open("input.txt", "r") as fp:
        inp = fp.readlines()
        inp = [line.strip() for line in inp]
        inp = [list(line) for line in inp]
    
    p1 = q1(inp)
    p2 = q2(inp)

    print(f"Day 1 Part 1: {p1}")
    print(f"Day 1 Part 2: {p2}")

if __name__ == "__main__":
    main()