from collections import defaultdict

with open('y2024/data/day22.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines()]

def get_next_secret(num):
    # multiply by 64, mix, prune
    num = (num * 64 ^ num) % 16777216
    # divide by 32, mix, prune
    num = (num // 32 ^ num) % 16777216
    # multiply by 2048, mix, prune
    num = (num * 2048 ^ num) % 16777216
    
    return num

def part1():
    total = 0
    new_secret_number = 2000
    for line in lines:
        num = int(line)
        for _ in range(new_secret_number):
            num = get_next_secret(num)
        total += num
    return total

def part2():
    initial_secrets = [int(line.strip()) for line in lines]
    sequence_to_bananas = defaultdict(int)
    
    for secret in initial_secrets:
        prices = []
        num = secret
        
        for _ in range(2000):
            prices.append(num % 10)
            num = get_next_secret(num)
        
        changes = [prices[i + 1] - prices[i] for i in range(len(prices) - 1)]
        
        visited = set()
        for i in range(len(changes) - 3):
            seq = tuple(changes[i:i + 4])
            if seq not in visited:
                visited.add(seq)
                sequence_to_bananas[seq] += prices[i + 4]
    
    best_sequence = max(sequence_to_bananas, key=sequence_to_bananas.get)
    max_bananas = sequence_to_bananas[best_sequence]
    
    return max_bananas

if __name__ == "__main__":
    print()
    print("P1", part1())
    print("P2", part2())
