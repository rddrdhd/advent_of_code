#Task: https://adventofcode.com/2026/day/1
f = open('y2026/data/day01.txt', 'r')
lines = f.readlines()
f.close()

lines = [s.strip() for s in lines]


def part1():
    counter = {}
    for line in lines:
        if int(line) in counter.keys():
            counter[int(line)] += 1
        else:
            counter[int(line)] = 1
    s = dict(sorted(counter.items(), key=lambda item: item[1]))
    result = s.popitem()[0] * s.popitem()[0] * s.popitem()[0]
    return result


def part2():    
    counter = {}
    for line in lines:
        if int(line) in counter.keys():
            counter[int(line)] += 1
        else:
            counter[int(line)] = 1
    s = dict(sorted(counter.items(), key=lambda item: item[1], reverse=True))
    result = s.popitem()[0] * s.popitem()[0] * s.popitem()[0]
    return result

if __name__ == "__main__":
    print("P1",part1())
    print("P2",part2())