
import numpy as np

grid_size = int(input("Enter grid size: "))
Max_iter = int(input("Enter maximum iterations: "))
n = int(input("Enter number of jobs: "))

processing_time = []

for i in range(n):
    p = int(input("Enter processing time of J" + str(i + 1) + ": "))
    processing_time.append(p)

processing_time = np.array(processing_time)

grid = np.zeros((grid_size, grid_size, n), dtype=int)

for i in range(grid_size):
    for j in range(grid_size):
        grid[i][j] = np.random.permutation(n)

def fitness(schedule):
    completion = 0
    total = 0

    for job in schedule:
        completion += processing_time[job]
        total += completion

    return total

print("\nInitial Population:")

for i in range(grid_size):
    for j in range(grid_size):
        print(grid[i][j] + 1, end="  ")
    print()

best = None
best_fitness = float('inf')

for t in range(Max_iter):

    new_grid = grid.copy()

    for i in range(grid_size):
        for j in range(grid_size):

            neighbors = []

            for di in range(-1, 2):
                for dj in range(-1, 2):

                    ni = i + di
                    nj = j + dj

                    if 0 <= ni < grid_size and 0 <= nj < grid_size:
                        neighbors.append(grid[ni][nj])

            best_neighbor = min(neighbors, key=fitness)

            new_grid[i][j] = best_neighbor.copy()

    grid = new_grid

    for i in range(grid_size):
        for j in range(grid_size):

            current_fitness = fitness(grid[i][j])

            if current_fitness < best_fitness:
                best_fitness = current_fitness
                best = grid[i][j].copy()

print("\nFinal Results")

print("Number of Jobs:", n)
print("Best Schedule:", best + 1)
print("Minimum Total Completion Time:", best_fitness)

print("\nJob Completion Times:")

completion = 0

for job in best:
    completion += processing_time[job]
    print("J" + str(job + 1), ":", completion)
