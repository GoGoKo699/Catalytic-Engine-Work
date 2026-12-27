# A heat engine with a three-level catalyst

[Overview](../README.md) · [30 milestones](MILESTONES.md) · [Theorems and proofs](../science/frontier.md)

Imagine two qubits with the same energy gap, one prepared by a hot bath and one by a cold bath. Exchanging their states merely moves an excitation from one qubit to the other. How can a drive take energy out of the pair and leave a reusable auxiliary system ready for the next round?

The key is that a catalyst can return to its original **marginal state** even while probability moves between its labels. We will build a three-level example and compare its output with three pairs driven together. All energies below are measured in units of one excitation.

## The connection to the review · M01–M10

The starting point is Patryk Lipka-Bartosik, Henrik Wilming and Nelly H. Y. Ng, [*Catalysis in Quantum Information Theory*, arXiv:2306.00798v2](https://arxiv.org/abs/2306.00798v2). Three passages give the background.

* **Sections III.A–B** distinguish strict and correlated catalysis. In Eq. (49), the system $`S`$ here is the hot–cold pair, and $`C`$ is the catalyst. Its initial state $`\omega_C`$ is independent of the pair. The joint output $`\sigma_{SC}`$ can contain correlations, but tracing out the pair must give back the **whole** state $`\omega_C`$. In our construction its diagonal entries are $`\tau_j`$.
* **Section V.C.2, Eqs. (142)–(143)** measures work by the mean energy decrease under a cyclic drive, first for a system alone and then with a returned catalyst. Our pair starts in $`\rho_S=P`$, ends in $`\sigma_S`$, and has Hamiltonian $`N_h+N_c`$, the sum of the hot and cold excitation counts. The catalyst Hamiltonian is zero. The drive can exchange work while the baths are disconnected.
* **Sections II.B.1–3** supply distinguishability, entropy and majorization. Here majorization constrains which populations can increase. Relative entropy bounds how far the output can move if the engine must run close to Carnot efficiency.

The review gives a work objective. This project fixes a level budget and also tracks **which bath** restores each qubit. If the hot count drops by $`Q`$ and the cold count rises by $`B`$, resetting the pair draws $`Q`$ from the hot bath and dumps $`B`$ into the cold bath. Hence

```math
W=Q-B,\qquad \eta=1-B/Q .
```

Two engines can have the same efficiency even if one moves a thousand times as much heat. Our comparison asks how much total mean work remains once the best ratio has been fixed.

## The first working budget · M11–M14

Set the cold inverse temperature to one and the hot inverse temperature to $`\alpha=(\sqrt5-1)/2\approx0.618034`$. Write the hot bit first. In the order 00, 01, 10, 11 the pair probabilities are proportional to

```math
1,\quad e^{-1},\quad e^{-\alpha},\quad e^{-1-\alpha}.
```

The largest probability already sits at energy zero and the smallest at energy two. The middle two energies coincide. Sorting cannot lower the mean energy of this pair. This is passivity.

Now consider a block of pairs. Suppose the more probable of two words has $`u`$ more hot excitations and $`v`$ fewer cold excitations. The log of its probability divided by the other's is $`v-\alpha u`$. A swap moves positive net mass in the desired direction only when this expression is positive. To gain work with positive hot loss, we also need $`v\lt u`$.

With at most two hot excitations, the only positive fraction below one is 1/2. That falls short of the temperature ratio. With three, the first choice is $`v/u=2/3`$. For example, swap **10 10 10** with **01 01 00**. The first word has energy three and is more probable. The second has energy two. For every unit of probability transferred, the hot count drops by three, the cold count rises by two, and the drive gains one energy unit.

Why should this arithmetic bound apply to every unitary? [Theorem 1](../science/frontier.md) uses majorization to account for a change of populations as transfers from larger to smaller initial weights. With a catalyst, each transfer also carries the ratio of two catalyst probabilities. Exact return balances each label, so the transfers can be decomposed into cycles. Multiplying ratios around a cycle cancels the catalyst factors. A simple cycle visits at most as many labels as the catalyst has levels. This gives the same integer constraint as the block. The argument even includes transfers that increase the hot count.

## A complete three-level cycle · M15–M19

Use one pair and labels 0, 1 and 2. The full permutation consists of four disjoint swaps. The entry (10, 0) denotes the hot-excited, cold-ground pair together with catalyst label 0.

| Direction of net flow | States exchanged | Cold gain per unit of flow |
|---|---|---|
| 0 to 1 | (10, 0) with (00, 1) | 0 |
| 0 to 1 | (11, 0) with (01, 1) | 0 |
| 1 to 2 | (10, 1) with (01, 2) | 1 |
| 2 to 0 | (10, 2) with (01, 0) | 1 |

Leave the other four states fixed. This is one permutation on twelve joint states. The three arrows describe the resulting probability currents. No fresh input or reset is needed between arrows.

### Choosing the catalyst state

Start with the first swap. Its forward mass is $`P_{10}\tau_0`$ and its reverse mass is $`P_{00}\tau_1`$. Equal catalyst probabilities would actually send net mass backwards because 00 is more likely than 10.

Let $`s_0=P_{10}+P_{11}`$ and $`s_1=P_{10}`$. Add the two currents from 0 to 1. The three net currents become

```math
\begin{aligned}
J_0&=s_0(\tau_0-e^\alpha\tau_1),\\
J_1&=s_1(\tau_1-e^{\alpha-1}\tau_2),\\
J_2&=s_1(\tau_2-e^{\alpha-1}\tau_0).
\end{aligned}
```

Label 0 changes by $`J_2-J_0`$, and the other changes follow by cycling the indices. Thus all three probabilities return precisely when the currents agree. The state stays diagonal, so this verifies the entire catalyst marginal.

Set each current to $`J`$ and solve with the probabilities summing to one. For example, the first equation gives $`\tau_0=J/s_0+e^\alpha\tau_1`$. Substituting the next two equations brings back $`\tau_0`$ multiplied by $`e^{3\alpha-2}`$, a factor below one. The [general cycle formula](../science/cycle.md#a-permutation-with-exact-return) does this substitution for each starting label. Here it gives, to the precision shown,

```math
\begin{aligned}
\tau_0&\approx0.445856624,\\
\tau_1&\approx0.234127414,\\
\tau_2&\approx0.320015962,\\
J&\approx0.0040225264.
\end{aligned}
```

Each edge removes one hot excitation per unit of current. Two edges also add one cold excitation. Thus $`Q=3J`$, $`B=2J`$, $`W=J`$ and $`\eta=1/3`$. These are means over all inputs, including those left fixed.

Dropping the second swap and recomputing the stationary state gives the basic cycle. Its work falls to about 0.0037704144, still at efficiency 1/3. [Theorem 2](../science/cycle.md) explains why the full cycle achieves the maximum work at this efficiency when the reduced denominator uses every available level. The proof must rule out alternative graphs, bound each channel by majorization and optimize the order of cold increments.

## How much can the block deliver? · M20–M24

The example above used only one block swap. For a fair comparison, allow any drive on all 64 words of three pairs. At efficiency 1/3, the score $`2h+3c`$ has unchanged mean, where $`h,c`$ count hot and cold excitations. The input already minimizes the mean score. The [block proof](../science/block.md#exact-block-work-at-maximum-efficiency) shows that the remaining optimization is to sort probabilities inside each tied score.

Two types of exchange can lower energy. Counts (3, 0) pair with (0, 2), and counts (3, 1) pair with (0, 3). Each exchange can use only one word on each side because one of its types occurs just once. Adding their probability differences gives

```math
\begin{aligned}
W_{\rm block}^*
&=(P_{10}^3-P_{01}^2P_{00})\\
&\quad +(P_{10}^2P_{11}-P_{01}^3)\\
&\approx0.003116828 .
\end{aligned}
```

This is the total optimum for all three pairs. It already trails the full cycle. The decisive feature for larger blocks is that both donors here require all hot bits excited.

## From the example to the separation · M25–M30

The two machines reach the same best slope by very different means. A catalyst can distribute integer changes around a ring. Keeping the cold gain along each part of the ring close to its average protects the current. In a block near the best efficiency, a large part of the heat must come from moves spanning widely separated hot counts for the temperature families below.

Two bounds make this picture precise.

* **Catalyst.** The total entropy is preserved and the catalyst entropy returns. Subadditivity then forces the pair entropy to stay the same or increase. If the allowed gap below Carnot is $`\varepsilon`$, relative entropy bounds the hot loss by $`Q\le\varepsilon/2`$. The balanced ring gives a matching order at the optimum.
* **Block.** A long move either starts in an unlikely high-count region or ends far below the initial mean. The second probability concerns the **output**. The [tail argument](../science/block.md#a-tail-bound-allowing-imperfect-efficiency) uses relative entropy to bound it before concluding that even a small relaxation of efficiency leaves the work exponentially small.

For the temperature ratio used here, the best efficiency approaches Carnot with a gap of order $`1/d^2`$. The same law applies to badly approximable irrational ratios. Fixed rational ratios instead give a gap of order $`1/d`$. In the corresponding feasible windows, the catalyst delivers work of the same order as the best gap and the block delivers exponentially little. Both amounts vanish. [Theorem 3](../science/rates.md) specifies the windows and the limitations for other irrationals.

At 21 levels or pairs, the optimal efficiency is 8/21. The full cycle gives about 6.97 million times the best total block work at that efficiency. The comparison concerns mean work per driven stroke. It makes no prediction about power or controller cost.

[Reproduce both cycles and the block](../verification/verify.py) · [Explore the milestones](MILESTONES.md) · [Read the efficiency proof](../science/frontier.md)
