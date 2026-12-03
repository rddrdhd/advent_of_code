#Task: https://adventofcode.com/2026/day/2
f = open('y2026/data/day02.txt', 'r')
lines = f.readlines()
f.close()

lines = [s.strip() for s in lines]


def part1():
    program = lines[0]
    pattern = "roygbv"
    pos = 0
    distance = 0

    for letter in program:
        target = pattern.index(letter)
        steps = (target - pos) % len(pattern)
        if steps == 0:       
            steps = len(pattern)
        distance += steps
        pos = target

    return distance



def part2():
    program = lines[0]
    pattern = "roygbv"
    pos = 0
    distance = 0

    counter = {c: program.count(c) for c in pattern}

    for _ in range(len(program)):
        best_steps, best_target = 0, None
        for target, color in enumerate(pattern):
            if counter[color] == 0:
                continue
            steps = (target - pos) % len(pattern)
            if steps == 0:
                steps = len(pattern)
            if steps > best_steps:
                best_steps, best_target = steps, target
        counter[pattern[best_target]] -= 1
        distance += best_steps
        pos = best_target

    return distance

if __name__ == "__main__":
    print()
    print("P1",part1())
    print("P2",part2())