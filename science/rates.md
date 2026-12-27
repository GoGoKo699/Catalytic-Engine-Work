# Temperature ratios and the work separation

[Overview](../README.md) · [Efficiency](frontier.md) · [Catalyst](cycle.md) · [Block](block.md)

Set $`\delta_d=r_d-\alpha`$ and $`\eta_C=1-\alpha`$. For a permitted gap $`\varepsilon`$ below Carnot, maximize total mean work subject to $`\eta\ge\eta_C-\varepsilon`$. This is feasible precisely when $`r_d\lt1`$ and $`\varepsilon\ge\delta_d`$. Equality in the second condition fixes efficiency at its best value.

## Theorem 3 · Work at and near the frontier

Fix the temperatures as $`d`$ grows. The exponents and constants below need not be uniform as the ratio changes. In each row the conclusion holds for every feasible gap up to the stated ceiling, for any fixed $`C\gt0`$. Choosing a large enough constant includes the optimum for all sufficiently large budgets.

| Hot inverse temperature | Gap at best efficiency | Gap ceiling | Best catalyst work | Best total block work |
|---|---|---|---|---|
| Badly approximable irrational | $`\Theta(d^{-2})`$ | $`C/d^2`$ | $`\Theta(d^{-2})`$ | $`e^{-\Theta(d)}`$ |
| Rational | $`\Theta(d^{-1})`$ | $`C/d`$ | $`\Theta(d^{-1})`$ | $`e^{-\Theta(d)}`$ |

These are comparisons of maxima. The [full permutation](cycle.md) already attains the indicated order while meeting the tightest possible efficiency requirement.

### How efficiency controls catalytic work

Let the pair start in $`P`$ and end in $`\rho'`$. The marginal return condition and subadditivity imply $`S(\rho')\ge S(P)`$, since the total entropy is conserved and the catalyst entropy is unchanged. The quantum relative entropy to $`P`$ is therefore at most $`B-\alpha Q`$. Measuring the hot excitation and applying binary Pinsker gives

```math
2Q^2\le D(\rho'\Vert P)\le B-\alpha Q\le\varepsilon Q .
```

Equivalently one can apply the same calculation directly to the dephased joint distribution, whose entropy cannot decrease and whose catalyst marginal is unchanged. The binary inequality follows by differentiating relative entropy twice in its first argument, giving curvature at least four. Thus $`W\le Q\le\varepsilon/2`$.

For a lower bound take the balanced word in [Theorem 2](cycle.md). Each prefix differs from its average $`kr_d`$ by less than one. Therefore

```math
D\le \frac{eq}{P_{10}}\sum_{k=0}^{q-1}e^{-k\delta_d}
=\frac{eq(1-e^{-q\delta_d})}{P_{10}(1-e^{-\delta_d})}.
```

Here $`D`$ without arguments is the cycle denominator. Substitution gives $`W\ge(1-r_d)P_{10}(1-e^{-\delta_d})/e`$. As $`r_d\to\alpha`$, the best catalytic work at the exact optimum is consequently $`\Theta(\delta_d)`$ for every fixed ratio. Indeed, the candidate with denominator $`d`$ already gives $`\delta_d\le1/d`$.

### Badly approximable ratios

By definition there exists a fixed $`\gamma\gt0`$ such that $`|\alpha-v/u|\ge\gamma/u^2`$ for all integers $`v`$ and positive integers $`u`$. Hence $`\delta_d\ge\gamma/d^2`$. To bound it above, bracket the ratio by its lower and upper neighbors among reduced fractions in the unit interval with denominators at most $`d`$. For denominators $`m,n`$ their distance is $`1/(mn)`$ and $`m+n\gt d`$.

Here is a short justification. Start with 0/1 and 1/1. For determinant-one neighbors every intervening reduced numerator-denominator vector is a positive integer combination of their vectors, by inversion of the integer basis. The smallest possible denominator is the sum, attained by the mediant. Inserting that fraction preserves determinant one on both sides. Continue on the side containing the irrational until the sum exceeds the budget.

Each endpoint has distance at least $`\gamma`$ divided by the square of its own denominator, and at most the bracket length. Thus $`m\ge\gamma n`$ and $`n\ge\gamma m`$, so both grow linearly with the budget. This proves the upper bound. Moreover any positive move in the [tail criterion](block.md) has $`\gamma/u^2\le 2C/d^2`$, forcing $`u\ge d\sqrt{\gamma/(2C)}`$. The lower swap has $`b-\alpha q\ge\gamma/d`$. These estimates and the two general work bounds prove the first row.

### A fully explicit example

Take $`\alpha=(\sqrt5-1)/2`$. For ratios in the unit interval the nonzero integer $`v^2+uv-u^2`$ and the other root $`-1-\alpha`$ give $`|\alpha-v/u|\ge 1/(3u^2)`$. Fractions outside that interval also satisfy the bound.

Let $`F_0=0,F_1=1`$ and add successive terms to obtain the Fibonacci sequence. Take the largest even $`k`$ with $`F_k\le d`$. The upper neighbor is $`F_{k-1}/F_k`$ and a lower bound on the ratio is $`F_k/F_{k+1}`$. Indeed $`F_{k-1}-\alpha F_k=\alpha^k`$ for even indices, with the opposite sign at odd indices, by induction. Consecutive fractions have determinant of absolute value one by the same recursion. The sum of denominators is $`F_{k+2}\gt d`$, so the upper fraction is best even when the lower denominator exceeds the budget. For $`d\ge3`$ this gives a working engine. With $`q=F_k`$,

```math
q^2\delta_d=q\alpha^k=(1-\alpha^{2k})/\sqrt5 .
```

The last identity follows from the two roots of the Fibonacci recurrence. Since $`d\lt3q`$, the choice $`C=8`$ always suffices. This is a convenient window, without an optimality claim for its width.

### Rational ratios

For $`\alpha=a/m`$ reduced, a strictly larger fraction with denominator $`u`$ is separated by at least $`1/(mu)`$. Choose the largest $`q\le d`$ satisfying $`aq\equiv-1\pmod m`$. For large enough $`d`$, it exceeds $`d-m`$ and $`d/2`$. Then $`b=(aq+1)/m`$ is integral, and every candidate with determinant at least two has gap at least $`2/(md)\gt1/(mq)`$. Among determinant-one candidates the largest denominator wins. Hence $`\delta_d=1/(mq)`$. A positive move in the tail criterion must have $`u\ge d/(2mC)`$, and the lower swap has $`b-\alpha q=1/m`$. This proves the second row. A window of fixed width times inverse budget squared eventually contains no working rational-ratio engine.

## Interpretation and limits

The efficiency identifies a ratio of integer changes. The catalyst can distribute them over steps with appreciable input weight. In a block, a near-reversible move must transport population across a macroscopic span of hot counts. Even allowing arbitrary output states, entropy limits the probability that can arrive in the remote tail. Both outputs vanish, at very different rates.

The finite efficiency result covers every temperature ratio in this model. Irrationals with arbitrarily good approximations need separate control of the integer changes. Nothing here establishes a uniform exponential separation for them. The bound also leaves open the exact work with spare catalyst levels and the optimal tradeoff at efficiencies far from the frontier.

[Reproduce the examples](../verification/README.md) · [Context and prior work](../references/RELATED_WORK.md)
