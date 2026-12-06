import math
import heapq
from collections import Counter


def part1(input_data):
    counter = Counter(input_data.splitlines())
    three_max_heap = heapq.nlargest(3, counter.items(), key=lambda x: x[1])
    return math.prod(int(item) for item, _ in three_max_heap)


def part2(input_data):
    counter = Counter(input_data.splitlines())
    three_min_heap = heapq.nsmallest(3, counter.items(), key=lambda x: x[1])
    return math.prod(int(item) for item, _ in three_min_heap)


if __name__ == "__main__":
    input_data = open("input.txt").read().strip()
    print(f"Part 1: {part1(input_data)}")
    print(f"Part 2: {part2(input_data)}")
