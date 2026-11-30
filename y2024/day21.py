import numpy as np
from functools import lru_cache
from itertools import permutations

with open('y2024/data/day21.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines()]

NUMERIC_KEYPAD = np.array([
    ['7', '8', '9'],
    ['4', '5', '6'],
    ['1', '2', '3'],
    [' ', '0', 'A']
])

DIRECTIONAL_KEYPAD = np.array([
    [' ', '^', 'A'],
    ['<', 'v', '>']
])

DIRECTIONS = {(-1, 0): "^", (1, 0): 'v', (0, -1): '<', (0, 1): '>'}
REVERSE_DIRECTIONS = {v: k for k, v in DIRECTIONS.items()}

def in_bounds(x, y, keypad):
    return (
        0 <= x < len(keypad) and
        0 <= y < len(keypad[0]) and
        keypad[x][y] != " "
    )

@lru_cache(maxsize=None)
def find_all_paths(startchar, endchar, num=True):
    if startchar == endchar:
        return {"A"}

    keypad = NUMERIC_KEYPAD if num else DIRECTIONAL_KEYPAD
    start = tuple(np.argwhere(keypad == startchar)[0])
    end = tuple(np.argwhere(keypad == endchar)[0])
    
    # Build the movement path
    path = ""
    dx = start[0] - end[0]
    path += "v" * abs(dx) if dx < 0 else "^" * abs(dx)
    dy = start[1] - end[1]
    path += ">" * abs(dy) if dy < 0 else "<" * abs(dy)

    # Validate and generate all valid permutations
    correct_paths = set()
    for p in permutations(path):
        cur_x, cur_y = start
        valid = True
        for step in p:
            dx, dy = REVERSE_DIRECTIONS[step]
            cur_x += dx
            cur_y += dy
            if not in_bounds(cur_x, cur_y, keypad):
                valid = False
                break
        if valid:
            correct_paths.add("".join(p) + "A")
    return correct_paths

@lru_cache(maxsize=None)
def shortest_end_path(code, depth, maxdepth):
    num = depth == 1
    total_length = 0
    startchar = "A"

    for char in code:
        path_options = find_all_paths(startchar, char, num=num)

        if depth == maxdepth:
            total_length += len(min(path_options, key=len))
        else:
            lengths = {shortest_end_path(path_option, depth + 1, maxdepth) for path_option in path_options}
            total_length += min(lengths)

        startchar = char

    return total_length

def calculate_complexity(code, maxdepth):
    number = int(''.join(filter(str.isdigit, code)))
    length = shortest_end_path(code, 1, maxdepth)
    return length, number

def solve(part_two = False):

    total_complexity = 0

    for code in lines:
        if not part_two:
            seq_length, numeric_part = calculate_complexity(code, 3)
        else:
            seq_length, numeric_part = calculate_complexity(code, 26)
        total_complexity += seq_length * numeric_part
    return total_complexity

def part1():
    return solve()

def part2():
    return solve(True)

# Main Execution
if __name__ == "__main__":
    print()
    print("P1",part1())
    print("P2", part2())
    