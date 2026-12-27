# Reproducing the engine comparison

From the repository root, use Python 3.8 or later with its standard library. Leave assertions enabled.

```sh
python3 verification/verify.py
python3 verification/verify.py 3 4 5 6 7 8 9 13 17 20 21 30 54 55 144
```

The first command reproduces [the saved output](expected.txt). The second tests additional budgets, including an optimum denominator smaller than the budget. The script uses 70-digit decimal arithmetic and integer comparisons for the golden temperature ratio. It targets modest budgets. A dense stationary solve takes cubic time in the cycle length.

## What the columns mean

* **basic** uses a single swap on each edge of the balanced word.
* **full** adds the other cold channel on zero-increment edges. The [optimality proof](../science/cycle.md) applies when the reduced denominator equals the level budget.
* **block** is the [maximum total work](../science/block.md) of all the pairs together, at their maximum efficiency. The last two columns divide each cycle's work by that value.

At 21 levels the basic ratio is about 6.47 million. The full permutation raises it to 6.97 million. At budget six the best fraction is still 2/3. The displayed three-level construction then delivers less than the six-pair block. This row compares a feasible cycle to an optimum and illustrates why the table in the [overview](../README.md) uses budgets where both optima are known.

## What is tested

The [program](verify.py) scans upper fractions by integer square roots and checks the Fibonacci recurrence. It builds the actual basis permutation, solves its stationary marginal map by elimination, applies the permutation to joint probabilities, and checks the returned marginal and both energy changes against the cyclic formula. The absolute tolerance on marginal trace distance and the relative tolerances on predicted heats are $`10^{-48}`$. The signed-word search compares every allowed ordering at denominators three and eight.

For a block, the program sorts by tied score and matches opposite ends with binomial multiplicities. Independent raw-word sorting checks the 64- and 4096-word cases. At budget three it also checks every downhill move and rejects a proposed lower bound of 3/4 on cold gain per hot loss. These finite comparisons test calculations. The general unitary bounds and the asymptotic conclusions rely on the proofs.

[Overview](../README.md) · [Efficiency theorem](../science/frontier.md)
