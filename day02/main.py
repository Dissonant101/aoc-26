from collections import defaultdict

WAYPOINTS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def part1(input_data):
    result = 0
    last_seen = "r"
    for waypoint in input_data:
        distance = (WAYPOINTS[waypoint] - WAYPOINTS[last_seen]) % len(WAYPOINTS)
        distance = 6 if distance == 0 else distance
        result += distance
        last_seen = waypoint
    return result


def part2(input_data):
    return part1(
        sorted(
            input_data, key=lambda x: (WAYPOINTS[x] - 1) % len(WAYPOINTS), reverse=True
        ),
    )


if __name__ == "__main__":
    input_data = open("input.txt").read().strip()
    print(f"Part 1: {part1(input_data)}")
    print(f"Part 2: {part2(input_data)}")
