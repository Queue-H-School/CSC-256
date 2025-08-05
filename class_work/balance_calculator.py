def calc_balance(rate, principal, payment, months):
    balance = 0

    if rate == 0:
        balance = principal - (payment * months)
        return balance

    rate += 1
    constant = payment / (rate - 1)

    balance = constant - (pow(rate, months) * principal)
    return balance


print(f"{calc_balance(0, 600000, 4000, 20):.2f}")
print(f"{calc_balance(0.003, 700000, 4000, 200):.2f}")
print(f"{calc_balance(0.0025, 600000, 3000, 277):.2f}")