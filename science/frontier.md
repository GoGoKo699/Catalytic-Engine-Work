# The same efficiency from two resources

[Overview](../README.md) · [Optimal catalyst](cycle.md) · [Block work](block.md) · [Temperature dependence](rates.md)

## One work stroke

Give each qubit Hamiltonian $`|1\rangle\langle1|`$. Use natural logarithms, unit energy gap and Boltzmann constant one. The two inverse temperatures in these units are $`\beta_c=1`$ and $`\beta_h=\alpha`$ with $`0\lt\alpha\lt1`$. A hot–cold pair starts diagonal with weights

```math
P_{hc}=e^{-\alpha h-c}/Z,\qquad
Z=(1+e^{-\alpha})(1+e^{-1}),\qquad h,c\in\{0,1\}.
```

Compare two kinds of access at positive integer budget $`d`$.

* **Catalyst.** One pair and an independent state on at most $`d`$ levels with zero Hamiltonian. Choose the state and a joint unitary. Its catalyst marginal must return exactly. Correlations with the spent pair are allowed.
* **Block.** A product of $`d`$ fresh pairs and one joint unitary on them alone. The controller can leave any pairs idle.

The drive is cyclic in the Hamiltonian, with interactions off at the endpoints. It can exchange work. There is no bath, measurement, discard or further ancillary system during this stroke. The second stroke replaces the working qubits with fresh Gibbs inputs. Only the catalyst is kept. Its marginal suffices to repeat the same mean performance on an independent pair. Outputs from different rounds need not be independent.

Write $`N_h,N_c`$ for total excitation counts. With primes denoting outputs, define the heat drawn from the hot bath on reset, the heat dumped to the cold bath, and the work delivered to the drive by

```math
\begin{aligned}
Q&=\langle N_h\rangle-\langle N_h\rangle',\\
B&=\langle N_c\rangle'-\langle N_c\rangle,\\
W&=Q-B,\qquad \eta=W/Q .
\end{aligned}
```

Require $`Q,W\gt0`$. We compare **total mean work per stroke**. A level budget and a copy count are different resources. In particular, the joint dimensions are at most $`4d`$ and exactly $`4^d`$, respectively. No equivalence of gate cost, cycle time, preparation, fluctuations or power is assumed. A zero catalyst Hamiltonian removes any direct energy contribution.

## Theorem 1 · Efficiency at every budget

Define the smallest rational strictly above the temperature ratio with denominator at most the budget,

```math
r_d=\min_{1\le m\le d}
\frac{\lfloor\alpha m\rfloor+1}{m}=\frac bq
```

in lowest terms. If $`r_d=1`$, neither machine produces positive work. Otherwise each attains exactly $`\eta_{\max}=1-r_d`$. This gives a gap $`r_d-\alpha`$ below the Carnot efficiency $`1-\alpha`$. The strict rounding matters even for rational temperatures.

### From a unitary to directed transfers

Diagonalize the input catalyst in its own basis. In the resulting product basis let $`x,y`$ be the joint input and output diagonals. The matrix of squared unitary moduli is doubly stochastic, so the sum of any $`k`$ entries of $`y`$ cannot exceed the sum of the $`k`$ largest entries of $`x`$. Indeed, those rows take a weighted sum of the inputs with weights in the unit interval summing to $`k`$.

Consequently one can account for the change by transfers from true donors $`x_i\gt y_i`$ to true recipients $`y_j\gt x_j`$, with **strictly decreasing initial weight** $`x_i\gt x_j`$. Process initial weights from high to low. At level $`u`$ let $`H`$ contain all indices strictly above it and $`R`$ the recipients tied at it. The set $`H\cup R`$ maximizes initial mass for its size. Hence

```math
\sum_{j\in R}(y_j-x_j)\le\sum_{i\in H}(x_i-y_i).
```

The right side is precisely unused supply from higher levels. Serve these recipients before adding donors at the tie. Total mass balances at the end. This decomposition accounts for the diagonal change even if the final state has coherences. It need not describe the actual microscopic transitions of the drive.

### The integer constraint

Use $`u`$ for hot count lost and $`v`$ for cold count gained on a move. In the block, strict descent gives $`v-\alpha u\gt0`$ by taking the log of the initial probability ratio. Also $`|u|,|v|\le d`$.

In the catalyst model draw each transfer from its initial catalyst label to its final label, keeping its qubit endpoints. Vertices of zero initial weight have zero final mass and can be omitted. The return condition makes incoming and outgoing masses equal at every vertex. Follow positive arcs to a repeated vertex and subtract the smallest arc weight on the resulting simple cycle. Repeating decomposes the flow into cycles, including any self-loops. Each subtraction retires an arc.

Now let $`u,v`$ be the **sums** on such a cycle. Each arc contributes the log ratio of its catalyst weights as well as the qubit term. The former telescope to zero. Again $`v-\alpha u\gt0`$, and the cycle length is at most $`d`$, bounding both integers in magnitude. Thus both models give nonnegative weighted sums of the same kind of integer vectors.

If $`u\gt0`$, then $`v/u\ge r_d`$. If $`u\le0`$, then $`v\gt\alpha u\ge r_du`$. Summation gives $`B\ge r_d Q`$ even when some moves absorb hot excitations. This proves the converse and excludes a gain at unit slope.

**Equality rule.** At maximum efficiency each positive component obeys $`(u,v)=m(q,b)`$ for a positive integer $`m`$. Every simple cycle in the support of any valid descending transfer plan obeys this rule. One can subtract that cycle first. This observation will also constrain alternative plans representing the same diagonal change.

### Attainment

For $`b\lt q`$, exchange one block word with $`q`$ hot excitations and no cold ones with a word with no hot excitations and $`b`$ cold ones. Leave unused sites in the same configuration in both words. The first word is more probable because $`b-\alpha q\gt0`$. This swap has the required ratio and positive work.

The [stationary permutation](cycle.md) constructs the other engine on just $`q`$ levels. It achieves the same ratio by moving equal probability around a ring. The remaining question concerns the **amount** of that probability. The answer depends on how the machine realizes the integer vector.

[Next · Building and optimizing a catalyst](cycle.md)
