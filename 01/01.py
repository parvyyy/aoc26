from collections import Counter
import heapq

# Time Complexity: O(n + m * logk)
def q1(ids):
    freq = Counter(ids)
    k = 3

    top_k = freq.most_common(k)
    score = 1

    for val, _ in top_k:
        score *= val

    return score

# Time Complexity: O(n + m * log(k))
# Using `most_common(m)` to find the least common
# would require m * log(m) operations.
def q2(ids):
    freq = Counter(ids)
    k = 3

    pq = []
    for v, cnt in freq.items():
        if len(pq) < k:
            heapq.heappush(pq, (-cnt, v))
            continue

        head_cnt = -pq[0][0]
        if cnt < head_cnt:
            heapq.heapreplace(pq, (-cnt, v))

    score = 1
    for _, v in pq:
        score *= v

    return score

def main():
    with open("input.txt", "r") as fp:
        inp = fp.readlines()
        inp = [line.strip() for line in inp]
        inp = [int(line) for line in inp]
    
    p1 = q1(inp)
    p2 = q2(inp)

    print(f"Day 1 Part 1: {p1}")
    print(f"Day 1 Part 2: {p2}")

if __name__ == "__main__":
    main()