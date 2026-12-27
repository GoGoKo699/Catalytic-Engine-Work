# Why collective work is scarce near Carnot

[Overview](../README.md) · [Efficiency theorem](frontier.md) · [Catalyst](cycle.md) · [Temperature dependence](rates.md)

## Exact block work at maximum efficiency

Use $`r_d=b/q\lt1`$ from [Theorem 1](frontier.md). Assign each block basis word with hot and cold counts $`h,c`$ the score $`bh+qc`$. Its probability is $`e^{-\alpha h-c}/Z^d`$, and the type has multiplicity $`\binom dh\binom dc`$.

At maximum efficiency, every transfer in the descending plan preserves the score by Theorem 1. More strongly, the initial probabilities are nonincreasing with increasing score. A strictly more probable word at larger score would violate the bound on an individual downhill move. Thus the initial assignment minimizes mean score over all permutations.

For completeness, any output diagonal is a convex combination of permutations of the input by the doubly stochastic matrix theorem. One proof finds a perfect matching on its positive entries. Any set of rows has at least that many neighboring columns by the unit row and column sums, so Hall's condition holds. Subtract the smallest matched entry times the permutation and repeat on the residual common row sum until zero. Equality of mean score forces every permutation used to minimize that score. Such permutations differ from the initial assignment only by rearranging weights within score ties, up to exchanging identical weights. Otherwise swapping an inversion improves the score.

Consequently the following prescription is exact at every budget.

1. Group the types by score, retaining multiplicities.
2. In each group place the largest per-word probabilities on the smallest physical energies $`h+c`$. Exchange whole batches until one end empties, then advance that end.
3. Sum the energy decreases over groups. The rearrangement minimizes energy by pairwise exchanges. It preserves the score, and positive work implies positive hot loss because $`B=r_dQ`$.

When $`d=q`$ the only nontrivial ties pair $`(d,c)`$ with $`(0,c+b)`$. Write $`M_c=\min\{\binom dc,\binom d{c+b}\}`$. The exact optimum is then

```math
W_{\rm block}^*=
\frac{(d-b)e^{-\alpha d}(1-e^{-\Delta})}{Z^d}
\sum_{c=0}^{d-b} M_c e^{-c},
\qquad \Delta=b-\alpha d.
```

All donor words in this expression have every hot qubit excited. The next argument shows why allowing a small efficiency loss still leaves an exponential penalty.

## A tail bound allowing imperfect efficiency

Let $`\varepsilon\gt0`$ and require $`\eta\ge1-\alpha-\varepsilon`$. Suppose all integer moves with $`1\le u\le d`$ and

```math
0\lt v-\alpha u\le 2\varepsilon u
```

obey $`u\ge\kappa d`$ for some fixed $`\kappa\gt0`$. Suppose also $`d\varepsilon\le L`$ for a fixed constant. Under these two assumptions the block work is exponentially small in $`d`$, uniformly over all allowed drives.

**A large part of the heat must travel far.** Decompose the diagonal change as in [Theorem 1](frontier.md). A transfer of mass $`m`$ and counts $`u,v`$ contributes $`m(v-\alpha u)\gt0`$ to the entropy production $`B-\alpha Q\le\varepsilon Q`$. Positive-hot-loss transfers violating the upper inequality displayed above account for at most half of $`Q`$. Transfers with nonpositive hot loss can only raise the amount needed from the others. Thus transfers meeting the displayed condition carry at least $`Q/2`$.

Under the initial distribution $`x`$, the hot count is binomial with mean $`d\mu`$, where $`\mu=1/(1+e^\alpha)`$. A move losing at least $`\kappa d`$ either starts at or above $`d(\mu+\kappa/2)`$ or ends at or below $`d(\mu-\kappa/2)`$. Call these events $`H`$ and $`T`$. Both input probabilities are at most $`a=\exp(-\kappa^2 d/2)`$ by Hoeffding's bound. Since donors and recipients pay only their net changes, for final diagonal $`y`$ we have

```math
Q/2\le d[x(H)+y(T)] .
```

**Control the output tail.** The recipient term is a final probability. Replacing it by the initial probability without proof would lose the converse. For natural logarithms, the diagonal entropy cannot decrease under a doubly stochastic map by concavity. Substituting the Gibbs weights into relative entropy yields

```math
D(y\Vert x)=B-\alpha Q+H(x)-H(y)\le\varepsilon Q .
```

For any $`\lambda\gt0`$, compare $`y`$ to $`x`$ reweighted on $`T`$ by $`e^\lambda`$ and normalized. Nonnegativity of relative entropy and $`\log(1+z)\le z`$ give

```math
\lambda y(T)\le \varepsilon Q+(e^\lambda-1)x(T).
```

Take $`\lambda=4L+1`$. Combining bounds absorbs less than a quarter of $`Q`$ on the right and gives

```math
W\le Q\le4d\,a\left(1+\frac{e^\lambda-1}{\lambda}\right).
```

This estimate applies to all coherent and incoherent outputs. It controls mixtures of inefficient and efficient moves as well as individual swaps.

## Matching exponential order

For any feasible efficiency requirement the two-word swap at the frontier supplies at least

```math
(q-b)P_{10}^d(1-e^{-(b-\alpha q)})
```

by using all hot excitations on the donor and leaving the last $`d-q`$ hot qubits equally excited on the receiver. The temperature families [considered next](rates.md) have $`b-\alpha q`$ bounded below by a constant times $`1/d`$ or larger. The displayed lower bound is therefore $`e^{-O(d)}`$. We identify exponential order, without claiming a common limiting exponent.

[Next · Which temperatures exhibit the separation?](rates.md)
