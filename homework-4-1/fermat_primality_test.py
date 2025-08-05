# Higher value of k indicates probability of correct results for composite inputs become higher.
# For prime inputs, result is always correct

# 1)  Repeat following k times:
#      a) Pick a randomly in the range [2, n - 2]
#      b) If gcd(a, n) ? 1, then return false
#      c) If an-1 &nequiv; 1 (mod n), then return false
# 2) Return true [probably prime].

# source: https://www.geeksforgeeks.org/fermat-method-of-primality-test/

import random
import math

def fermat_primality(p):
    for x in range (0, 30): # seems I can go as low as 1 and it'll still work, but we'll stick with 30
        a = random.randint(2, p - 2)

        if (math.gcd(a, p) != 1):
            return "Composite"
        if(pow(a, (p - 1), p) != 1):
            return "Composite"
    return "Prime"

# test
print(fermat_primality(100))
print(fermat_primality(7))
print(fermat_primality(36))
print(fermat_primality(53))

print(f"\n{fermat_primality(43132043704359886530264200959179023)}")