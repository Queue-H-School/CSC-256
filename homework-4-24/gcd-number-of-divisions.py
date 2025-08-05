import random
from euclidean.euclidean_speed_test import euclidean_speed_test
from matplotlib import pyplot as plot

divisions = []
digits = []

for k in range (2, 21):
    num1 = random.randrange(10 ** (k - 1), 10 ** k)
    num2 = random.randrange(10 ** (k - 1), 10 ** k)
    gcd, divs = euclidean_speed_test(num1, num2)

    divisions.append(divs)
    digits.append(k)


plot.scatter(digits, divisions)
plot.show()

def euclidean_speed_test (a, b):
    divisions = 0

    # make positive
    a = abs(a)
    b = abs(b)

    # order correctly
    if (a < b):
        temp = b
        b = a
        a = temp

    while(b != 0):
        a, b = b, a % b
        divisions += 1

    return a, divisions