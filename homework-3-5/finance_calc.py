def finance_calc(p0, r, m, n) :
    # p0: Initial loan amount
    # r:  Monthly interest rate (as a percent)
    # m:  Monthly payment (positive)
    # n:  Number of months into the life of the loan

    # r to proportion
    r /= 100

    # m = -m because we're subtracting it from the balance
    m = -m

    # f(n + 1) = (1 + r) * f(n) + m
    # f(0) = p0

    # k = -m / r
    k = -m / r

    return k + (p0 - k) * pow(1 + r, n)


print(finance_calc(600000,2.5, 3000, 0))
print(finance_calc(600000,2.5, 3000, 10))
print(finance_calc(600000,2.5, 3000, 20))

print(finance_calc(700000,0.1, 2500, 0))
print(finance_calc(700000,0.1, 2500, 10))
print(finance_calc(700000,0.1, 2500, 20))

print(finance_calc(800000,0.3, 2400, 0))
print(finance_calc(800000,0.3, 2400, 10))
print(finance_calc(800000,0.3, 2400, 20))

print(finance_calc(900000,0.4, 4000, 0))
print(finance_calc(900000,0.4, 4000, 10))
print(finance_calc(900000,0.4, 4000, 20))
