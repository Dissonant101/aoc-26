import math


def part1(input_data):
    trees = set()
    n = 0
    m = 0
    i = 0

    for line in input_data.splitlines():
        i += 1
        j = 0
        n = max(n, i)

        for c in line:
            j += 1
            m = max(m, j)

            if c == "#":
                trees.add((i, j))

    count = 0

    for tree in trees:
        x, y = tree

        for size in range(1, min(n, m)):
            if (
                (x + size, y) in trees
                and (x, y + size) in trees
                and (x + size, y + size) in trees
            ):
                count += 1

    return count


def part2(input_data):
    trees = set()
    n = 0
    m = 0
    i = 0

    for line in input_data.splitlines():
        i += 1
        j = 0
        n = max(n, i)

        for c in line:
            j += 1
            m = max(m, j)

            if c == "#":
                trees.add((i, j))

    count = 0

    for tree in trees:
        x1, y1 = tree

        for other in trees:
            if tree == other:
                continue

            x2, y2 = other
            dx, dy = x2 - x1, y2 - y1

            if (x1 + dy, y1 - dx) in trees and (x2 + dy, y2 - dx) in trees:
                count += 1

    return count // 4


if __name__ == "__main__":
    input_data = open("input.txt").read().strip()
    print(f"Part 1: {part1(input_data)}")
    print(f"Part 2: {part2(input_data)}")
