
import numpy as np
import math

n = int(input("Enter number of nests: "))
Max_iter = int(input("Enter maximum iterations: "))
Pa = float(input("Enter abandonment probability: "))

if n < 1 or Max_iter < 1 or not 0 <= Pa <= 1:
    raise ValueError("Enter valid parameters")

cities = np.array([
    [0, 0],
    [2, 4],
    [5, 2],
    [7, 7],
    [1, 8]
])

num_cities = len(cities)

distance = np.zeros((num_cities, num_cities))

for i in range(num_cities):
    for j in range(num_cities):
        distance[i][j] = np.linalg.norm(cities[i] - cities[j])

def fitness(route):
    total = 0

    for i in range(num_cities):
        total += distance[route[i]][route[(i + 1) % num_cities]]

    return total

def levy_flight():
    beta = 1.5

    sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2) /
             (math.gamma((1 + beta) / 2) * beta *
              2 ** ((beta - 1) / 2))) ** (1 / beta)

    u = np.random.normal(0, sigma, num_cities)
    v = np.random.normal(0, 1, num_cities)

    return u / (np.abs(v) ** (1 / beta))

def decode(x):
    return np.argsort(x)

nests = np.random.uniform(-5, 5, (n, num_cities))

best = decode(nests[0]).copy()

for i in range(n):
    route = decode(nests[i])

    if fitness(route) < fitness(best):
        best = route.copy()

print("\nInitial Best Route:", best)
print("Initial Distance:", fitness(best))

for t in range(Max_iter):

    for i in range(n):

        new = nests[i] + 0.1 * levy_flight()
        new = np.clip(new, -5, 5)

        new_route = decode(new)

        j = np.random.randint(n)
        old_route = decode(nests[j])

        if fitness(new_route) < fitness(old_route):
            nests[j] = new

    count = int(Pa * n)

    if count > 0:
        scores = np.array([fitness(decode(x)) for x in nests])
        worst = np.argsort(scores)[-count:]

        nests[worst] = np.random.uniform(
            -5, 5, (count, num_cities)
        )

    for i in range(n):
        route = decode(nests[i])

        if fitness(route) < fitness(best):
            best = route.copy()

print("\nFinal Results")

print("Best Route:", best)
print("Best Distance:", fitness(best))

print("Complete Route:")
print(" -> ".join(map(str, list(best) + [best[0]])))
