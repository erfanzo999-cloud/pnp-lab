import time
from puzzles import make_solvable_puzzle
from flip_solver import flip_solver, smart_solver
from brute_force import brute_force
import matplotlib.pyplot as plt

sizes = [10, 15, 20, 30, 40, 50, 75, 100]
runs = 20

random_results = []
smart_results = []
brute_sizes = []
brute_results = []

for n in sizes:
    random_flips = 0
    random_secs = 0
    smart_flips = 0
    smart_secs = 0
    brute_tries = 0

    for run in range(runs):
        puzzle = make_solvable_puzzle(n, round(4.2 * n))

        start = time.time()
        answer, flips = flip_solver(puzzle, n, 100000)
        random_secs += time.time() - start
        random_flips += flips

        start = time.time()
        answer, flips = smart_solver(puzzle, n, 100000)
        smart_secs += time.time() - start
        smart_flips += flips


        if n <= 20:
            answer, tries = brute_force(puzzle, n)
            brute_tries += tries

    print(n, "switches")
    print("  random:", round(random_flips / runs), "flips,", round(random_secs / runs, 3), "sec")
    print("  smart: ", round(smart_flips / runs), "flips,", round(smart_secs / runs, 3), "sec")
    if n <= 20:
        print("  brute: ", round(brute_tries / runs), "tries")

    random_results.append(random_flips / runs)
    smart_results.append(smart_flips / runs)   
    if n <= 20:
            brute_sizes.append(n)
            brute_results.append(brute_tries / runs)


plt.plot(sizes, random_results, marker="o", label="Random flips")
plt.plot(sizes, smart_results, marker="o", label="Smart flips")
plt.plot(brute_sizes, brute_results, marker="o", label="Brute force tries")
plt.yscale("log")
plt.xlabel("Switches")
plt.ylabel("Steps to solve (log scale)")
plt.title("The race: brute force vs random flips vs smart flips")
plt.legend()
plt.savefig("race.png")
plt.show()