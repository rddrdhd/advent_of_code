import numpy as np
from functools import lru_cache
from itertools import permutations

with open('y2024/data/day21.txt', 'r') as f:
    door_codes = [line.strip() for line in f.readlines()]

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

DIRECTION_COMMANDS = {(-1, 0): "^", (1, 0): 'v', (0, -1): '<', (0, 1): '>'}
REVERSE_COMMANDS = {v: k for k, v in DIRECTION_COMMANDS.items()}

def is_valid_position(x, y, keypad):
    return (
        0 <= x < len(keypad) and
        0 <= y < len(keypad[0]) and
        keypad[x][y] != " "
    )

@lru_cache(maxsize=None)
def find_robot_arm_paths(start_button, target_button, is_numeric=True):
    """Find all valid paths the robot arm can take between two buttons."""
    if start_button == target_button:
        return {"A"}

    keypad = NUMERIC_KEYPAD if is_numeric else DIRECTIONAL_KEYPAD
    start = tuple(np.argwhere(keypad == start_button)[0])
    target = tuple(np.argwhere(keypad == target_button)[0])
    
    # Generate a basic movement sequence
    movement = ""
    dx = start[0] - target[0]
    movement += "v" * abs(dx) if dx < 0 else "^" * abs(dx)
    dy = start[1] - target[1]
    movement += ">" * abs(dy) if dy < 0 else "<" * abs(dy)

    # Generate all permutations of the movement
    valid_paths = set()
    for perm in permutations(movement):
        cur_x, cur_y = start
        is_valid = True
        for step in perm:
            dx, dy = REVERSE_COMMANDS[step]
            cur_x += dx
            cur_y += dy
            if not is_valid_position(cur_x, cur_y, keypad):
                is_valid = False
                break
        if is_valid:
            valid_paths.add("".join(perm) + "A")
    return valid_paths

@lru_cache(maxsize=None)
def find_shortest_robot_sequence(code, current_robot, num_of_robots):
    is_numeric = current_robot == 1
    total_moves = 0
    current_button = "A"

    for target_button in code:
        paths = find_robot_arm_paths(current_button, target_button, is_numeric=is_numeric)

        if current_robot == num_of_robots:
            total_moves += len(min(paths, key=len))
        else:
            lengths = {find_shortest_robot_sequence(path, current_robot + 1, num_of_robots) for path in paths}
            total_moves += min(lengths)

        current_button = target_button

    return total_moves

def get_complexity(code, num_of_robots):
    numeric_value = int(''.join(filter(str.isdigit, code)))
    sequence_length = find_shortest_robot_sequence(code, 1, num_of_robots)
    return sequence_length* numeric_value

def solve(advanced_mode=False):
    total_complexity = 0

    for code in door_codes:
        if not advanced_mode:
            result = get_complexity(code, 3)
        else:
            result = get_complexity(code, 26)
        total_complexity += result

    return total_complexity

def part1():
    """Part 1: Calculate the door code complexity with basic depth."""
    return solve()

def part2():
    """Part 2: Calculate the door code complexity with advanced depth."""
    return solve(True)

# Main Execution
if __name__ == "__main__":
    print()
    print("P1", part1())
    print("P2", part2())
