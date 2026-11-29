
import numpy as np

N = int(input("Enter number of wolves: "))
Max_iter = int(input("Enter maximum iterations: "))
dim = int(input("Enter number of features: "))

if N < 3 or Max_iter < 1 or dim < 1:
    raise ValueError("N must be >= 3, iterations and features must be positive")

lb = 0
ub = 1

wolves = np.random.randint(0, 2, (N, dim))

def fitness(x):
    selected = np.sum(x)

    if selected == 0:
        return 1

    accuracy = 0.90 + 0.02 * selected / dim

    error = 1 - accuracy

    return error + 0.01 * selected / dim

print("\nInitial Population:")
print(wolves)

for t in range(Max_iter):

    scores = np.array([fitness(w) for w in wolves])
    idx = np.argsort(scores)

    Alpha = wolves[idx[0]].copy()
    Beta = wolves[idx[1]].copy()
    Delta = wolves[idx[2]].copy()

    a = 2 - 2 * t / Max_iter

    new_wolves = wolves.copy()

    for i in range(N):

        X = wolves[i].copy()

        r1, r2 = np.random.rand(dim), np.random.rand(dim)
        A1 = 2 * a * r1 - a
        C1 = 2 * r2
        X1 = Alpha - A1 * abs(C1 * Alpha - X)

        r1, r2 = np.random.rand(dim), np.random.rand(dim)
        A2 = 2 * a * r1 - a
        C2 = 2 * r2
        X2 = Beta - A2 * abs(C2 * Beta - X)

        r1, r2 = np.random.rand(dim), np.random.rand(dim)
        A3 = 2 * a * r1 - a
        C3 = 2 * r2
        X3 = Delta - A3 * abs(C3 * Delta - X)

        position = (X1 + X2 + X3) / 3

        new_wolves[i] = (position > np.random.rand(dim)).astype(int)

    wolves = new_wolves

scores = np.array([fitness(w) for w in wolves])
idx = np.argsort(scores)

Alpha = wolves[idx[0]].copy()
Beta = wolves[idx[1]].copy()
Delta = wolves[idx[2]].copy()
Omega = wolves[idx[3:]].copy()

print("\nFinal Results")

print("Number of Wolves:", N)

print("Alpha Wolf:", Alpha)
print("Alpha Fitness:", fitness(Alpha))

print("Beta Wolf:", Beta)
print("Beta Fitness:", fitness(Beta))

print("Delta Wolf:", Delta)
print("Delta Fitness:", fitness(Delta))

print("Omega Wolves:")
print(Omega)

print("Best Selected Features:", np.where(Alpha == 1)[0])
print("Minimum Fitness:", fitness(Alpha))
