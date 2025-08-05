import math


def fibonacci(n):
    m = (1 + math.sqrt(5)) / 2
    bar_m = (1 - math.sqrt(5)) / 2

    return (1 / math.sqrt(5)) * (math.pow(m, n) - math.pow(bar_m, n))

print(fibonacci(20))
print(fibonacci(40))
print(fibonacci(60))