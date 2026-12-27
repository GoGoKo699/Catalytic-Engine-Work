# Catalytic engine work

**Can two engines have exactly the same best efficiency and deliver exponentially different amounts of work?** Yes. At a common efficiency of 8/21, one pair of qubits with a 21-level catalyst produces **6.97 million times** as much mean work as the best joint operation on 21 fresh pairs alone.

The two machines draw heat from the same temperatures. Each qubit has unit gap. The catalyst returns to exactly its initial state, with correlations allowed. Both machines can use an arbitrary driven unitary. The comparison counts **total work per stroke**, including all pairs used in the collective machine.

## A common efficiency limit

Fix the cold inverse temperature at one and the hot inverse temperature at $`0\lt\alpha\lt1`$. Compare a single hot–cold pair with at most $`d`$ catalyst levels against $`d`$ independent pairs without a catalyst. Find the smallest fraction $`b/q`$ strictly larger than $`\alpha`$ with denominator at most $`d`$. Both machines reach the same maximum efficiency

```math
\eta_{\max}=1-\frac bq
```

when the fraction is below one. Otherwise neither produces positive work. At this efficiency the catalyst can distribute the required excitation changes around a cycle. The block must realize the same ratio in transfers between entire configurations, which can be very rare.

## The size of the difference

Take $`\alpha=(\sqrt5-1)/2`$. At the budgets shown, the fraction in lowest terms requires every catalyst level. Both work columns are optima at maximum efficiency, in units of the qubit gap.

| Budget | Efficiency | Catalyst work | Block work | Ratio |
|---:|---:|---:|---:|---:|
| 3 | 1/3 | 4.02253e−3 | 3.11683e−3 | 1.29 |
| 8 | 3/8 | 6.61807e−4 | 1.52427e−5 | 43.42 |
| 21 | 8/21 | 9.81222e−5 | 1.40687e−11 | 6.97 million |
| 55 | 21/55 | 1.43491e−5 | 1.62553e−27 | 8.83e21 |

The separation persists if each machine maximizes work anywhere within $`8/d^2`$ of Carnot. As the budget grows, the best catalytic work is $`\Theta(d^{-2})`$ and the best total block work is $`e^{-\Theta(d)}`$. **Both vanish.** The result concerns work, with no claim about power, control cost or the speed of rethermalization.

## Read the argument

1. [The model and efficiency theorem](science/frontier.md) derive the integer constraint for arbitrary unitaries.
2. [The catalyst permutation](science/cycle.md) gives the state, swaps and exact work optimum when $`q=d`$.
3. [The collective optimum](science/block.md) explains how to compute it and why a little slack in efficiency still costs exponentially.
4. [Temperature dependence](science/rates.md) covers badly approximable irrational and rational ratios. The exact catalytic work with spare levels remains open.

For a guided start, see the [review bridge](learning/CATALYSIS_BRIDGE.md) and [30 milestones](learning/MILESTONES.md). The [related work](references/RELATED_WORK.md) distinguishes earlier catalytic cycles from the finite-budget bounds. A [reading guide](llms.txt) maps specific questions to files.

## Reproduce the comparison

Run `python3 verification/verify.py` with Python 3.8 or later. The [verification guide](verification/README.md) explains the independent stationary calculation, the full and basic cycles, and the block optimization.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
