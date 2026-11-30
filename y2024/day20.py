#Task: https://adventofcode.com/2024/day/20
f = open("y2024/data/day20.txt", "r")
lines = f.readlines()
f.close()

lines = [line.strip() for line in lines]

Y, X = 0, 1
N = (-1, 0)
S = (1, 0)
W = (0, -1)
E = (0, 1)

DIRECTIONS = [N, S, W, E]


def is_in_bounds(y, x):
    return 0 <= y < len(lines) and 0 <= x < len(lines[0])


def manhattan_dist(p1, p2):
    return abs(p1[Y] - p2[Y]) + abs(p1[X] - p2[X])


def find_start():
    for i, line in enumerate(lines):
        for j, char in enumerate(line):
            if char == "S":
                return (i, j)


def bfs(start):
    queue = [(start[Y], start[X], 0)]  # (y, x, distance)
    distances = {}
    visited = set()

    while queue:
        y, x, dist = queue.pop(0)

        if (y, x) in visited:
            continue
        visited.add((y, x))
        distances[(y, x)] = dist

        for d in DIRECTIONS:
            ny, nx = y + d[Y], x + d[X]
            if is_in_bounds(ny, nx) and (ny, nx) not in visited and lines[ny][nx] != "#":
                queue.append((ny, nx, dist + 1))

    return distances


def solve(cheat_dist):
    start = find_start()
    distances = bfs(start)
    total = 0

    positions = list(distances.keys())
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            p1, p2 = positions[i], positions[j]
            d1, d2 = distances[p1], distances[p2]
            d = manhattan_dist(p1, p2)

            if d <= cheat_dist and d2 - d1 - d >= 100:
                total += 1

    return total


def part1():
    return solve(2)


def part2():
    return solve(20)


if __name__ == "__main__":
    print()
    print("P1",part1())
    print("P2",part2())
