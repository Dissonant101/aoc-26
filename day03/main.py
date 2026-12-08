def part1(input_data):
    def get(x, y):
        if 0 <= y < len(matrix) and 0 <= x < len(matrix[0]):
            return matrix[y][x]
        return False

    def is_square(x, y, size):
        return (
            get(x, y) == "#"
            and get(x + size, y) == "#"
            and get(x, y + size) == "#"
            and get(x + size, y + size) == "#"
        )

    matrix = [[c for c in line] for line in input_data.splitlines()]
    count = 0

    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            for size in range(1, min(len(matrix) - i, len(matrix[0]) - j) + 1):
                if is_square(i, j, size):
                    count += 1

    return count


def part2(input_data):
    pass


if __name__ == "__main__":
    input_data = open("input.txt").read().strip()
    print(f"Part 1: {part1(input_data)}")
    print(f"Part 2: {part2(input_data)}")
