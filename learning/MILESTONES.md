# From one thermal pair to two work laws

[Overview](../README.md) · [Worked introduction](CATALYSIS_BRIDGE.md) · [Efficiency theorem](../science/frontier.md)

Why can two engines agree on efficiency while disagreeing sharply on work? The first ten milestones build a common description of one stroke. The remaining twenty follow a single transfer into a cycle or a collective block. More space goes to this second phase because each machine needs its own argument for the amount of probability it can move, even after the common efficiency bound is known.

Section numbers for the review refer to Lipka-Bartosik, Wilming and Ng, [*Catalysis in Quantum Information Theory*, v2](https://arxiv.org/abs/2306.00798v2). The project links give the specific assumptions, derivations and checks used here.

## Phase I · Background and preliminaries

### M01 · What does one excitation cost?

Both qubits have unit energy gaps. Count excitations in the two positions separately, so that 10 and 01 have the same energy but represent distinct exchanges with the baths.

**Starting point.** This distinction gives the two readings needed to track heat. See [One work stroke](../science/frontier.md#one-work-stroke).

### M02 · Why can two equally energetic states have unequal probabilities?

Build the pair distribution from two independent Gibbs factors. A hot excitation carries the factor $`e^{-\alpha}`$ and a cold excitation carries $`e^{-1}`$. The ratio of probabilities survives cancellation of the common normalization.

**From M01.** Separate counts now determine a probability as well as an energy. See [Pair weights](../science/frontier.md#one-work-stroke).

### M03 · What does a cyclic drive restore?

Distinguish the Hamiltonian at the endpoints from the state at the endpoints. A drive can return the Hamiltonian to its original form while gaining the mean energy lost by the qubits.

**From M01–M02.** This turns a redistribution of populations into a work calculation. See the review, §V.C.2, Eq. (142), and [Stroke boundaries](../science/frontier.md#one-work-stroke).

### M04 · What does exact catalyst return preserve?

Distinguish restoring the entire catalyst marginal from restoring a product with the spent pair. A fresh independent pair sees the original catalyst state, although the sequence of spent pairs may be correlated.

**From M03.** This specifies which joint drives are admissible and how the engine can be reused. See the review, §§III.A–B, and [Catalyst access](../science/frontier.md#one-work-stroke).

### M05 · Why are work and efficiency separate objectives?

On reset, the hot bath replaces the loss $`Q`$ and the cold bath receives the gain $`B`$. The difference is work. Dividing by the positive hot loss removes the overall scale of the exchange.

**From M02–M04.** This explains why maximizing ergotropy alone cannot settle a question at a required efficiency. See the review, §V.C.2, Eqs. (142)–(143), and [Signs and units](../science/frontier.md#one-work-stroke).

### M06 · How can populations constrain a coherent drive?

Diagonalize the independent input in a basis that also reads the qubit energies. The squared moduli of a unitary give a matrix with unit row and column sums. Any chosen set of output entries can receive at most the sum of that many largest input weights.

**From M02–M04.** This gives a majorization bound even when the final state has coherences. See the review, §II.B.3, and [From a unitary to directed transfers](../science/frontier.md#from-a-unitary-to-directed-transfers).

### M07 · When does sorting recover the least mean energy?

A larger probability assigned to a higher energy than a smaller probability can be swapped down to reduce mean energy. Within an energy tie, exchanging the two weights does no work. Apply this to the four pair weights to see why the single pair is passive.

**From M02, M03 and M06.** Sorting supplies the benchmark that a larger machine must improve. See the review, §V.C.2, and [Rearrangement within score groups](../science/block.md#exact-block-work-at-maximum-efficiency).

### M08 · How does relative entropy constrain heat flow?

For natural logarithms, the negative log of a Gibbs weight is linear in the excitation counts up to a constant. Track how its expectation changes and why a nondecreasing entropy bounds the relative entropy by $`B-\alpha Q`$.

**From M02, M05 and M06.** This connects distance from the initial state to the amount of irreversibility the efficiency target allows. See the review, §§II.B.1–2, and [How efficiency controls catalytic work](../science/rates.md#how-efficiency-controls-catalytic-work).

### M09 · Why distinguish a word from a type?

A block word specifies every qubit. A type fixes only the two excitation counts. All words of a given type have the same probability, but their number controls how much total mass the type can supply.

**From M02 and M07.** This separates the probability of one swap from the capacity of an entire group. See [Block multiplicities](../science/block.md#exact-block-work-at-maximum-efficiency).

### M10 · Which comparison puts the two machines on common ground?

Specify one pair with up to $`d`$ auxiliary levels versus $`d`$ independent pairs without an auxiliary system. Each gets one joint unitary. First compare maximum efficiency, then total mean work at that efficiency or within a stated gap below Carnot.

**From M04–M09.** The common observable is total work per stroke. The two resources have different joint dimensions and carry no common time or control-cost model. See [One work stroke](../science/frontier.md#one-work-stroke) and [Interpretation and limits](../science/rates.md#interpretation-and-limits).

## Phase II · Narrative and innovation

### M11 · How can a net change be split into strictly descending transfers?

At each initial weight, supply recipients from unused mass at strictly higher weights before adding donors at the current tie. The majorization bound on the higher entries together with these recipients guarantees enough supply.

**From M06 and M10.** This yields a way to account for the actual diagonal change without guessing which microscopic transitions the drive used. See [Directed transfers](../science/frontier.md#from-a-unitary-to-directed-transfers).

### M12 · Which probability costs cancel around a cycle?

Draw a transfer between its catalyst labels. Exact return balances incoming and outgoing mass. Split the resulting circulation into simple cycles and sum log probability ratios around each cycle. The catalyst factors cancel.

**From M02, M04 and M11.** The resulting condition $`v-\alpha u\gt0`$ for hot loss and cold gain also holds on a single block transfer. See [The integer constraint](../science/frontier.md#the-integer-constraint).

### M13 · Why does the best efficiency involve a strict upper fraction?

Positive hot losses are integers bounded by the block size or cycle length. Their cold-to-hot ratios must exceed the temperature ratio. Check that moves with zero or negative hot loss cannot lower the resulting bound on the total cold gain.

**From M05 and M12.** The least admissible slope $`r_d=b/q`$ in lowest terms now constrains both machines, including mixtures of moves. See [Theorem 1 and its proof](../science/frontier.md).

### M14 · What must every active component do at equality?

Each component has nonnegative slack in the slope bound. If total slack vanishes, each must contribute a positive integer multiple of $`(q,b)`$. In a block a single swap with this count difference already achieves the optimal ratio when $`b\lt q`$.

**From M11–M13.** Equality turns a mean constraint into a restriction on individual transfers or cycles. See [Equality rule](../science/frontier.md#the-integer-constraint) and [Attainment](../science/frontier.md#attainment).

### M15 · How can one pair realize a loss of several hot excitations?

Spread the required cold increments over a ring of $`q`$ labels. Each edge supplies one hot loss per unit of transferred mass. The distinct hot-excited and hot-ground endpoints let all swaps form a single permutation.

**From M04 and M14.** The integer counts now refer to sums around the ring, with one pair in the actual stroke. See [A permutation with exact return](../science/cycle.md#a-permutation-with-exact-return).

### M16 · How does a stationary ring set the scale of work?

Require equal net current on successive edges. Iterate the resulting recursion around the ring, normalize the catalyst weights and recover $`Q=qJ`$ and $`W=(q-b)J`$. On a zero-increment edge the full cycle uses both available channels.

**From M05 and M15.** The basic and full cycles show how work can change at fixed efficiency. See [Stationary weights](../science/cycle.md#a-permutation-with-exact-return) and [the independent marginal solve](../verification/verify.py) in `stationary`.

### M17 · When is every optimal-efficiency flow confined to one ring?

If $`d=q`$, equality forces every simple cycle to visit all labels and spend a hot excitation at every step. A different successor would close a shorter cycle. On a fixed edge, different cold increments would change the sum around the cycle.

**From M12 and M14–M16.** The level budget now constrains even drives that were never specified as swaps. See [Every active transfer follows one ring](../science/cycle.md#1-every-active-transfer-follows-one-ring).

### M18 · What limits the probability moved on a single edge?

If two active probability intervals overlap, exchanging a little of their destinations gives a forbidden route on the same ring. Disjoint interiors then permit a majorization cut bounding the flow on each channel by its initial probability difference.

**From M06, M11 and M17.** The current of a general engine is bounded by the full swap capacity, even when a step has negative cold increment. See [A capacity bound from majorization](../science/cycle.md#2-a-capacity-bound-from-majorization).

### M19 · Why spread the cold increments evenly?

Convert the current bound into a sum over cyclic prefixes. At fixed length their integer totals have a fixed sum, and convexity favors totals differing by at most one. Floor differences attain this condition for every length at once.

**From M16–M18.** This proves optimality of the full cycle when the denominator uses all levels. Extra levels leave room for other graphs. See [The best order of cold steps](../science/cycle.md#3-the-best-order-of-cold-steps) and [`check_order`](../verification/verify.py).

### M20 · Which rearrangements keep a block at maximum efficiency?

Assign score $`bh+qc`$ to a word with counts $`h,c`$. The starting distribution already minimizes mean score. Decomposing a doubly stochastic map into permutations shows why only tied scores can be rearranged at equality, apart from exchanges of identical weights.

**From M06, M07 and M14.** This identifies the exact freedom left for optimizing the block. See [Exact block work](../science/block.md#exact-block-work-at-maximum-efficiency).

### M21 · How much work is inside those ties?

Within each score group, place the largest individual weights at the smallest physical energies. Track the number of words available at each end. When $`d=q`$, every productive donor has all hot qubits excited.

**From M09 and M20.** The block may move very little probability even at precisely the right ratio. See [The tied-type formula](../science/block.md#exact-block-work-at-maximum-efficiency) and [`block_work` and `check_words`](../verification/verify.py).

### M22 · Can slightly lower efficiency avoid the rare donors?

Give the block an allowed efficiency gap $`\varepsilon`$ below Carnot. Each transfer consumes positive entropy production. Positive hot losses with slope more than $`2\varepsilon`$ above the temperature ratio can account for at most half the net hot loss.

**From M08, M12 and M21.** A large share of the heat still has to move close to the reversible slope. See [A tail bound allowing imperfect efficiency](../science/block.md#a-tail-bound-allowing-imperfect-efficiency).

### M23 · Where can a large change in hot count begin or end?

If every eligible move spans a fixed fraction of the block, the donor must lie high above the original hot mean or the recipient far below it. The initial binomial distribution places exponentially little probability in either region.

**From M09 and M22.** The bound on heat involves the initial high tail and the **final** low tail. The latter needs an additional argument. See [The long transfers](../science/block.md#a-tail-bound-allowing-imperfect-efficiency).

### M24 · What prevents a drive from filling the final low tail?

Use the entropy budget to compare the output with an input distribution reweighted on the low tail. A suitable fixed tilt lets the term proportional to heat move to the left of the bound when $`d\varepsilon`$ stays bounded.

**From M08 and M23.** The resulting exponential upper bound covers arbitrary quantum drives despite the unknown output distribution. See [Control of the output tail](../science/block.md#a-tail-bound-allowing-imperfect-efficiency).

### M25 · How much heat can the returned catalyst extract?

The entropy of the working pair cannot decrease because the catalyst entropy returns and the total entropy stays fixed. Apply the binary relative entropy bound to the hot marginal to obtain $`Q\le\varepsilon/2`$.

**From M04, M05 and M08.** This gives the catalyst its own upper bound at the required efficiency, independent of the number of spare levels. See [How efficiency controls catalytic work](../science/rates.md#how-efficiency-controls-catalytic-work).

### M26 · Why does the ring attain the scale of the efficiency gap?

Every balanced prefix misses its mean by less than one. A geometric sum then bounds the current denominator. For fixed temperature ratio and growing budget, work at maximum efficiency is of the same order as $`r_d-\alpha`$.

**From M16, M19 and M25.** The scaling survives spare levels even where exact finite work remains open. See [The catalytic lower bound](../science/rates.md#how-efficiency-controls-catalytic-work).

### M27 · Which irrational temperatures force long transfers?

For a badly approximable ratio, each rational approximation has error bounded below by a constant over its squared denominator. Neighboring fractions bracketing the ratio give the matching upper order. Hence moves in a feasible inverse-square window have hot changes proportional to the budget.

**From M13, M22–M24 and M26.** This supplies the missing length condition for the block bound and fixes the catalyst scale. See [Badly approximable ratios](../science/rates.md#badly-approximable-ratios).

### M28 · What changes when the temperature ratio is rational?

An exact fraction gives zero driving imbalance. The closest strictly larger fraction has a nonzero integer determinant with the temperature ratio. Its gap is of inverse-budget order, and near-optimal transfers still require macroscopic changes.

**From M13, M22–M24 and M26.** The rational case has a different feasible window and the same exponential block penalty. See [Rational ratios](../science/rates.md#rational-ratios) and [Matching exponential order](../science/block.md#matching-exponential-order).

### M29 · How can a finite calculation test both machines?

At the golden ratio conjugate, consecutive Fibonacci fractions locate the optimal slope. For 21 levels or pairs, the slope is 13/21. Compare the stationary permutation on 84 labels with the block optimum obtained by multiplicities at efficiency 8/21.

**From M16, M19–M21 and M27.** The finite comparison tests normalization and the sizes of the gains. The scaling proof rests on the preceding bounds. See [A fully explicit example](../science/rates.md#a-fully-explicit-example) and [the verification script](../verification/verify.py).

### M30 · Why does matching efficiency leave room for an exponential work gap?

Both machines face the same integer restriction. The catalyst realizes it with a common current across ordinary pair states. The block needs transitions spanning unlikely counts, even with the allowed slack. A single word swap supplies the complementary exponential lower bound. Both outputs tend to zero.

**From M10, M14 and M24–M29.** State the distinction between an exact efficiency theorem for all ratios and work laws for the two specified families. Keep fixed temperatures, feasible windows, total mean work and the open case of spare levels explicit. See [Theorem 3 and its scope](../science/rates.md), [Matching exponential order](../science/block.md#matching-exponential-order) and [the full-cycle optimum](../science/cycle.md).

[Worked introduction](CATALYSIS_BRIDGE.md) · [Return to the results](../README.md)
