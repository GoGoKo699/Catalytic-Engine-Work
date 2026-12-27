# How much current can a catalyst carry?

[Overview](../README.md) · [Efficiency theorem](frontier.md) · [Block work](block.md)

Use the [pair probabilities and sign conventions](frontier.md). Write $`r=r_d=b/q\lt1`$ in lowest terms, $`\Delta=b-\alpha q`$ and $`E=e^{-\Delta}`$. The construction below works whenever $`q\le d`$. Its optimality proof uses $`q=d`$.

## A permutation with exact return

Number the catalyst labels cyclically from zero to $`q-1`$. Spread the cold increments as evenly as possible,

```math
t_j=\lfloor(j+1)r\rfloor-\lfloor jr\rfloor.
```

For example, $`r=2/3`$ gives the word 011. The first step spends a hot excitation without heating the cold qubit. Each of the other two steps also deposits one cold excitation. Use a single permutation made of the following disjoint transpositions. Here the first bit denotes the hot state.

| Increment | Swap between labels j and j+1 | Total input pair weight on the hot-excited side |
|---|---|---|
| 0 | 10 with 00, and 11 with 01 | $`s_0=P_{10}+P_{11}`$ |
| 1 | 10 with 01 | $`s_1=P_{10}`$ |

Leave all other basis states fixed. A label receives only hot-ground endpoints and supplies only hot-excited endpoints. At zero increment, using just the first swap gives the **basic** version, with $`s_0=P_{10}`$. The **full** version uses both channels. For either choice, the total recipient weight on edge $`j`$ before multiplying by its catalyst probability is $`a_j s_{t_j}`$, where $`a_j=e^{\alpha-t_j}`$.

For catalyst probabilities $`\tau_j`$, the net forward current is $`s_{t_j}(\tau_j-a_j\tau_{j+1})`$. The ring returns its marginal if this is a common value $`J`$. Define cyclic prefix sums and weights

```math
\begin{aligned}
S_{j,k}&=\sum_{\ell=0}^{k-1}t_{j+\ell},\qquad S_{j,0}=0,\\
D_j&=\sum_{k=0}^{q-1}\frac{e^{k\alpha-S_{j,k}}}{s_{t_{j+k}}},\qquad D=\sum_j D_j .
\end{aligned}
```

The product of all the $`a_j`$ equals $`E`$. Shifting the sum by one term therefore gives

```math
D_j-a_jD_{j+1}=\frac{1-E}{s_{t_j}} .
```

Choose $`\tau_j=D_j/D`$. All entries are positive. The diagonal input stays diagonal, and the common current returns the complete catalyst state. Hence

```math
J=\frac{1-E}{D},\qquad
Q=qJ,\quad B=bJ,\quad W=(q-b)J .
```

This proves attainment in Theorem 1. It specifies the initial state and a permutation of $`4q`$ labels with $`2q-b`$ swaps for the full version. The sequence indexes a circulation in the population accounting. One stroke implements the disjoint swaps without requiring an intermediate reset at each label.

## Theorem 2 · Exact work when the denominator uses the budget

If $`q=d`$, the **full** permutation above maximizes mean work at maximum efficiency over every allowed unitary and catalyst. Its exact value is $`(q-b)(1-E)/D`$. There are three obstacles to proving this. The unitary need not be a swap, a population loss can have several destinations in general, and the order of cold steps changes the current.

### 1. Every active transfer follows one ring

Take any strictly descending donor-to-recipient accounting from [Theorem 1](frontier.md) for an optimal-efficiency operation. Every simple cycle must lose at least $`q`$ hot excitations by the equality rule. With only $`q`$ available vertices and at most one hot loss per step, every cycle visits all vertices and loses one hot excitation on every edge.

Fix one such cycle. An arc to any label other than the chosen successor would close a shorter cycle along the original ring. Thus all arcs follow that successor map. Parallel arcs must have the same cold increment, since substituting one for another leaves the total cold gain equal to $`b`$. Denote this integer by $`t_j\in\{-1,0,1\}`$, with sum $`b`$. For now the order and even the signs are free. Balance fixes the total mass per edge to some $`J`$. Each active basis source has just one possible target and conversely, since the cold change, hot change and successor are all fixed.

### 2. A capacity bound from majorization

Let $`x,y`$ be the initial and final joint diagonals. To each distinct active pair $`s\to t`$ associate the open interval $`(x_t,x_s)`$. **These intervals have disjoint interiors.** If two overlap, reroute a small equal amount of both transfers by exchanging their targets. Both new transfers still descend strictly. Choose the amount small enough to retain both old arcs. This realizes the same diagonal change but adds either an arc to a different successor or a parallel arc with a different cold increment. Step 1 excludes both. Shared endpoints cause no problem.

For a fixed transfer, form the set $`A`$ of levels strictly above $`x_s`$ together with recipients tied at $`x_s`$. A transfer starting strictly above that cut cannot end strictly below it, since its interval would overlap the selected interval. All transfers ending in $`A`$ start in it. Hence $`y(A)=x(A)`$. This set contains the largest initial entries up to ties, excludes $`s,t`$, and the largest remaining initial entry is $`x_s`$. Applying the majorization bound to $`A\cup\{t\}`$ gives $`y_t\le x_s`$. The amount transferred is at most $`x_s-x_t`$.

Sum over the allowed channels on an edge, including $`s_{-1}=P_{11}`$ for the possible swap of 11 with 00. The difference is positive for every available channel on that edge because the ratio of weights depends only on the increment and the catalyst labels. Therefore

```math
J\le s_{t_j}(\tau_j-a_j\tau_{j+1}).
```

Iterate $`\tau_j\ge J/s_{t_j}+a_j\tau_{j+1}`$ once around the ring. This yields $`(1-E)\tau_j\ge JD_j`$, and summation gives $`J\le(1-E)/D`$. This bound came from the final diagonal of an arbitrary quantum stroke.

### 3. The best order of cold steps

It remains to minimize $`D`$ over signed words with the fixed sum. Write $`\mu=P_{10}+P_{11}`$ and $`A_k=\sum_j e^{k\alpha-S_{j,k}}`$. Direct substitution gives

```math
\frac{\mu}{s_t}\ge\frac{e-e^{-t}}{e-1},
```

with equality for 0 and 1 and strict inequality for −1. In the sum defining $`D`$, multiplication by $`e^{-t_{j+k}}`$ extends a prefix by one step and introduces a factor $`e^{-\alpha}`$. Using $`A_0=q`$ and $`A_q=qE`$ gives

```math
\mu(e-1)D\ge
(e-e^{-\alpha})\sum_{k=0}^{q-1} A_k
+e^{-\alpha}q(1-E).
```

For fixed $`k`$ the $`q`$ integers $`S_{j,k}`$ sum to $`kb`$. Moving one unit from the larger to the smaller of two entries at distance at least two strictly decreases the sum of their negative exponentials. Thus the minimum requires entries differing by at most one. The floor-difference word achieves this simultaneously for every length, since its prefix is $`\lfloor(j+k)r\rfloor-\lfloor jr\rfloor`$. It also saturates the inequality for each increment. This proves Theorem 2.

For $`q\lt d`$ additional levels could support other graphs. The permutation still attains the optimum efficiency and the work scaling proved [below](rates.md). We leave the exact maximum catalytic work at such budgets open.

[Next · Work in a collective block](block.md)
