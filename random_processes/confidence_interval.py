import statistics
import math
import random

long_runs = []
num_averages = 100
num_die_rolls = 100
z_score = 2
mu = 3.5
sigma = 35 / 12

# simulates rolling a six sided die x times
# returns a list of rolls
def roll_die(number):
    return [random.randrange(1, 7) for x in range(number)]

# returns length of longest run in sequence
def longest_run(sequence):
    size = 1
    max_size = 0
    for x in range(len(sequence) - 1):
        # if current element equals previous element, increment current run
        if sequence[x + 1] == sequence[x]:
            size += 1
        else:
            # otherwise, current run is 1
            size = 1
        # if current is the longest so far, document it
        if max_size < size:
            max_size = size
    return max_size

# adds the long runs to a list
def accumulate_long_runs(num_runs):
    for x in range(num_runs):
        # generate one list of die rolls
        rolls = roll_die(num_die_rolls)
        # calculate the longest run in the list
        max_run = longest_run(rolls)
        # add it to list
        long_runs.append(max_run)

# returns a confidence interval based on a z_score and global mu and sigma
def confidence_interval(z_score):
    interval = z_score * (sigma / math.sqrt(num_die_rolls))
    return mu - interval, mu + interval


def percent_inside_interval(interval):
    low = interval[0]
    high = interval[1]
    count = 0
    for x in long_runs:
        if low <= x <= high:
            count += 1
    percent = (count / num_averages) * 100
    return percent


if __name__ == '__main__':
    accumulate_long_runs(num_averages)
    percentage = percent_inside_interval(confidence_interval(z_score))
    avg = statistics.mean(long_runs)
    stdev = statistics.stdev(long_runs)
    print(f"Average: {avg:.2f}")
    print(f"Standard Deviation: {stdev:.2f}")
    print(f"Percent of Averages in Interval: {percentage:.2f}%")