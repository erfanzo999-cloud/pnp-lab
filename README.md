# P vs NP Lab

I'm learning to build AI from scratch by teaching it to solve 3-SAT puzzles, one of the hardest kinds of problems in computer science.

I started with the smallest AI there is, one neuron, trained it on 12,522 examples and raced it against WalkSAT, a famous solver from 1994. The neuron lost.

## Results so far

A 3-SAT puzzle is a set of on/off switches and a list of rules. You win when every rule is happy at the same time. A solver flips one switch at a time, so fewer flips is better.

100 puzzles from SATLIB uf50-218, 50 switches and 218 rules each, average of 3 runs:

| Solver | Average flips |
|---|---|
| WalkSAT (1994) | 1,024 |
| One neuron, trained on 12,522 examples | 1,580 |

From one earlier run on the same puzzles:

| Solver | Average flips | Solved |
|---|---|---|
| My own simpler solver | 1,616 | 100 / 100 |
| Random flips | 27,177 | 89 / 100 |

## The mistake I caught

In my first race the neuron came out a little ahead of the solver I called "WalkSAT", 5 runs out of 5. Then I found out that solver wasn't really WalkSAT, it was my own simpler version. I wrote the real one, ran the race again, and the neuron lost.

Even that first win was mostly luck. In a later rerun the neuron only beat my simpler solver in 3 runs out of 5, so those two are about tied.

My own puzzles were also too easy. I made them by picking the answer first, and they took 5 to 26 times fewer flips than the SATLIB ones. That's why the results above are on SATLIB.

This chart is from those easier puzzles. "Smart flips" is my own solver.

![Steps to solve at 20, 50 and 100 switches for brute force, random flips and smart flips](race.png)

## Why I'm doing this

I have always been interested in how people learn through metaphors. If you learn a skill in basketball, like footwork, it carries over to other sports and only changes slightly.

Since a young age I have been obsessed with the "impossible", like aliens, or anything a human genuinely could not believe or comprehend, so naturally I gravitated towards AI. With the whole AI boom everyone is using it, so I wanted to look at it from a different perspective. What if I built an AI model the traditional way, just to learn the basics, then used what I learned to build one that's completely different from every other model?

## Run it

```
python3 -m venv .venv
source .venv/bin/activate
pip install matplotlib
python3 race.py
```

To run the SATLIB race, download the puzzles into a `satlib` folder:

```
mkdir satlib
cd satlib
curl -O https://www.cs.ubc.ca/~hoos/SATLIB/Benchmarks/SAT/RND3SAT/uf50-218.tar.gz
tar -xzf uf50-218.tar.gz
cd ..
python3 race_satlib.py
```

## Next

Give the neuron a third input, then try reinforcement learning.
