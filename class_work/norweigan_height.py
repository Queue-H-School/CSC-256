import random

rounds = 100_000

women_mu = 166.6
women_sigma = 6

men_mu = 179.7
men_sigma = 6.3

women_taller = 0
men_taller = 0

for i in range (0, rounds):
    random_man = random.gauss(men_mu, men_sigma)
    random_women = random.gauss(women_mu, women_sigma)

    if random_man - random_women > 0:
        men_taller += 1
    else:
        women_taller += 1

print(f"Women:\tCount = {women_taller}\tProportion = {women_taller/rounds}")
print(f"Men:\tCount = {men_taller}\tProportion = {men_taller/rounds}")