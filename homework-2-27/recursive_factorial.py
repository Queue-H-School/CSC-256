def recursive_factorial(n):
    if(n == 1):
        return 1
    else:
        return n * recursive_factorial(n-1)

print(f"10! is {recursive_factorial(10)}")
print(f"6! is {recursive_factorial(6)}")
print(f"4! is {recursive_factorial(4)}")