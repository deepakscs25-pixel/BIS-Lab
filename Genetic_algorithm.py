
import random

distance = [
    [0, 10, 15, 20, 25],
    [10, 0, 35, 25, 17],
    [15, 35, 0, 30, 20],
    [20, 25, 30, 0, 12],
    [25, 17, 20, 12, 0]
]

cities = ['A', 'B', 'C', 'D', 'E']

POPULATION_SIZE = 10
GENERATIONS = 100
MUTATION_RATE = 0.2
CROSSOVER_RATE = 0.8

def create_population():
    population = []

    for i in range(POPULATION_SIZE):
        individual = list(range(len(cities)))
        random.shuffle(individual)
        population.append(individual)

    return population

def calculate_distance(individual):
    total = 0

    for i in range(len(individual)):
        current = individual[i]
        next_city = individual[(i + 1) % len(individual)]
        total += distance[current][next_city]

    return total

def fitness(individual):
    return 1 / calculate_distance(individual)

def selection(population):
    selected = random.sample(population, 3)
    return max(selected, key=fitness).copy()

def crossover(parent1, parent2):

    if random.random() < CROSSOVER_RATE:

        start, end = sorted(random.sample(range(len(cities)), 2))

        child = [-1] * len(cities)
        child[start:end + 1] = parent1[start:end + 1]

        remaining = [x for x in parent2 if x not in child]

        j = 0

        for i in range(len(child)):
            if child[i] == -1:
                child[i] = remaining[j]
                j += 1

        return child

    return parent1.copy()

def mutation(individual):

    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(len(cities)), 2)
        individual[i], individual[j] = individual[j], individual[i]

    return individual

def create_new_population(population):

    new_population = []

    best = min(population, key=calculate_distance)
    new_population.append(best.copy())

    while len(new_population) < POPULATION_SIZE:

        p1 = selection(population)
        p2 = selection(population)

        child = crossover(p1, p2)
        child = mutation(child)

        new_population.append(child)

    return new_population

def genetic_algorithm():

    population = create_population()

    print("\nCities:", cities)

    print("\nDistance Matrix:")
    for row in distance:
        print(row)

    print("\nInitial Population:")

    for i, individual in enumerate(population):
        route = [cities[x] for x in individual]
        route.append(route[0])

        print("Route", i + 1, ":", route,
              "| Distance:", calculate_distance(individual))

    best = min(population, key=calculate_distance).copy()

    print("\nInitial Best Distance:", calculate_distance(best))

    for generation in range(1, GENERATIONS + 1):

        population = create_new_population(population)

        current = min(population, key=calculate_distance)

        if calculate_distance(current) < calculate_distance(best):
            best = current.copy()

        if generation % 10 == 0:
            print("Generation:", generation,
                  "| Best Distance:", calculate_distance(best))

    route = [cities[x] for x in best]
    route.append(route[0])

    print("\nFinal Results")
    print("Best Route:", " -> ".join(route))
    print("Minimum Distance:", calculate_distance(best))

genetic_algorithm()
