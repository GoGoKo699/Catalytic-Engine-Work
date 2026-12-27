# What is inherited and what changes

[Overview](../README.md) · [Bibliography](references.bib) · [Review bridge](../learning/CATALYSIS_BRIDGE.md)

## Catalysts and copies

[Sparaciari, Jennings and Oppenheim](https://arxiv.org/abs/1701.01703) show how a returned machine can activate passive states. Section IV.B of the preprint relates a particular qutrit cycle to activation by a corresponding number of copies. That motivates comparing the two resources. We optimize over the catalyst state and all driven unitaries for a two-temperature pair. Our [equality of efficiencies](../science/frontier.md) concerns that optimization, and does not assert an equivalence for a prescribed qutrit cycle.

[Lipka-Bartosik, Wilming and Ng](https://arxiv.org/abs/2306.00798v2) distinguish strict and correlated catalysis and discuss catalytic ergotropy. We use exact marginal return with correlations. Requiring a product at the output changes the problem. Indeed for product return the power traces of the joint state factor, and cancellation of the equal catalyst factors would preserve every power trace of the working state. Its spectrum would be unchanged. A single pair is already passive for the sum of the two unit-gap Hamiltonians.

## Two-stroke engines

[Łobejko and collaborators](https://doi.org/10.1103/PhysRevLett.132.260403) established that a finite catalyst can improve the efficiency and work tradeoff in an Otto-like qubit engine. [Biswas and collaborators](https://arxiv.org/abs/2402.10384v2) develop the permutation description, equal currents and rational families of efficiencies. In particular, their Theorem 1 treats the uncatalyzed optimization, Theorem 4 addresses a class of simple permutations in its parameter regime, and Theorem 5 constructs an advantage for unequal gaps under its stated conditions. These results supply essential precedents for the cycle approach. [Later work](https://arxiv.org/abs/2510.24253) connects discrete protocols with continuous engines. Here the work stroke is driven and no duration is specified.

Our question fixes the level or copy budget and compares the two optimized machines at equal efficiency. The [descending transfers](../science/frontier.md) bound arbitrary unitaries even if some transfers reverse the heat direction. At a reduced denominator equal to the budget, the [capacity argument](../science/cycle.md) restricts all active transfers to one ring and optimizes the signed ordering and parallel channels. The [output-tail bound](../science/block.md) keeps the separation under a finite relaxation of efficiency. The comparison is specific to the access model and temperatures stated in the [theorems](../science/rates.md).

## Related work on collective control

[Quantum Work Activation](https://github.com/GoGoKo699/Quantum-Work-Activation/blob/64bcd8d61fea7ead061a137c65261c75e7ac7c6c/science/converses.md) uses arithmetic separation and concentration to study useful work from nearly thermal qutrits. [Collective Work Thresholds](https://github.com/GoGoKo699/Collective-Work-Thresholds/blob/79689300d19dc8cda1d8ddd3f02fd755ef1d0ee8/science/passive_clipping.md) controls all-unitary work through passive approximations. These methods motivate separating typical populations from rare ones. Here the input temperatures stay fixed. A small efficiency gap constrains the allowed hot-count displacements, and relative entropy controls the final low-count tail.

[Catalytic Work Depth](https://github.com/GoGoKo699/Catalytic-Work-Depth/blob/7a1852e6045e02063c6fc183716ea70be0a84cfd/science/model.md) studies exact catalyst return under spatial circuit restrictions on a correlated battery. Our drive has unrestricted connectivity and starts with independent Gibbs inputs. We make no claim about an optimal implementation depth.

## Mathematical inputs

The proofs use the doubly stochastic matrix theorem, the rearrangement inequality, elementary relative entropy bounds and the [Hoeffding inequality](https://doi.org/10.1080/01621459.1963.10500830) for a sum of independent Bernoulli variables. The [temperature analysis](../science/rates.md) gives the needed fraction and Fibonacci arguments explicitly. These comparisons concern the stated results and assumptions. They do not establish exhaustive priority.
