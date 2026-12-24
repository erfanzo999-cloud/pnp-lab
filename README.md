# P vs NP Lab

Learning to build AI from scratch by teaching it to solve 3-SAT puzzles, one of the hardest kinds of problems in computer science.

## Why

I have always had an interest in how people can use metaphors in a learning context, for example if you learn a skill in basketball that skill can be transferable like footwork or something very fundamental but slightly changes by the sport. Since a young age i have been obsessed with the "impossible" like aliens or just anything that a human genuinely could not believe or comprehend so naturally i gravitated towards AI and with the whole AI boom everyone is also using it, so i wanted to look at it from a whole different perspective, what if i built an ai model in the most traditional "frontier" way possible just to learn the basics then apply my learnings into building an ai model thats completely different than every other model in world, which would potentially be a whole new technology.

## Results so far

SATLIB uf50-218 (100 natural puzzles, 50 switches, 218 rules each), average of 3 runs:

| Solver | Average flips |
|---|---|
| WalkSAT (1994) | 1,024 |
| One neuron, trained on 12,522 examples | 1,580 |

The neuron lost.

From one earlier run: my own simpler solver averaged 1,616 flips and solved all 100. Random flips averaged 27,177 and solved 89.

Correction: this table used to call my simpler solver "WalkSAT". It wasn't.

Planted puzzles of the same size were 5 to 26 times easier, which is why
results are reported on SATLIB.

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
