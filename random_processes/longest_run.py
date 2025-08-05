import random

def generate_flips(number):
    return [random.choice(['heads', 'tails']) for x in range(number)]

def longest_run(sequence):
    sequence = sequence.copy()
    count = 1
    for x in range(len(sequence)):
        current = sequence[x]
        sequence[x] = count
        if x < len(sequence) - 1:
            if current == sequence[x + 1]:
                count += 1
            else:
                count = 1
    return max(sequence)

if __name__ == '__main__':
    sequence = generate_flips(100)
    print(sequence)
    print(longest_run(sequence))