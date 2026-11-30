#Task: https://adventofcode.com/2026/day/1
f = open('y2026/data/day01.txt', 'r')
lines = f.readlines()
f.close()

lines = [s.strip() for s in lines]


def part1():
    for line in lines:
        print(line)
    return 0


def part2():
    return 0

if __name__ == "__main__":
    print()
    print("P1",part1())
    print("P2",part2())