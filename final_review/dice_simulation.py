import random

run_simulation_num_times = 10_000

def roll_one_die():
    return random.randrange(1, 7)

def determine_dnd_score():
    scores = []
    sum = 0;
    for x in range(4):
        result = roll_one_die()
        sum += result
        scores.append(result)

    min_score = min(scores)
    sum -= min_score

    return sum

def determine_probability_15_or_higher():
    num_above_14 = 0
    for x in range(run_simulation_num_times):
        result = determine_dnd_score()
        if result > 14:
            num_above_14 += 1
    return num_above_14 / run_simulation_num_times

print(determine_probability_15_or_higher())
