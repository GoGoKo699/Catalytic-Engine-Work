"""Check the equal-gap engine at beta_c = 1 and beta_h = (sqrt(5) - 1)/2.

Run with Python 3.8+ and optional integer budgets, for example
    python3 verification/verify.py 3 8 21 55
The efficiency comparisons use integers. Work and return checks use Decimal.
The basic and full columns both use the reduced denominator q levels. The
full cycle is optimal for d = q. The block column is the total optimum at
maximum efficiency, with no division by the number of pairs.
"""

from collections import defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, isqrt
import sys

getcontext().prec = 70
ALPHA = (D(5).sqrt() - 1) / 2
TOL = D("1e-48")
WEIGHTS = [(-ALPHA * h - c).exp() for h, c in product(range(2), repeat=2)]
P = [w / sum(WEIGHTS) for w in WEIGHTS]  # 00, 01, 10, 11


def frontier(d):
    """Scan strict upper rationals and cross-check the Fibonacci prediction."""
    if d < 3:
        raise ValueError("No positive-work engine for this ratio at d < 3")
    r = min(Fraction((isqrt(5 * i * i) - i) // 2 + 1, i)
            for i in range(1, d + 1))
    b, q = 1, 1
    while b + 2 * q <= d:
        b, q = b + q, b + 2 * q
    assert (r.numerator, r.denominator) == (b, q)
    assert b * b + b * q - q * q == 1
    return b, q


def stationary(matrix):
    """Solve Mc = c, replacing the last equation by normalization."""
    n = len(matrix)
    a = [[x - int(i == j) for j, x in enumerate(row)] + [D(0)]
         for i, row in enumerate(matrix)]
    a[-1] = [D(1)] * (n + 1)
    for k in range(n):
        pivot = max(range(k, n), key=lambda i: abs(a[i][k]))
        a[k], a[pivot] = a[pivot], a[k]
        scale = a[k][k]
        a[k] = [x / scale for x in a[k]]
        for i in range(k + 1, n):
            factor = a[i][k]
            if factor:
                a[i] = [x - factor * y for x, y in zip(a[i], a[k])]
    c = [D(0)] * n
    for i in reversed(range(n)):
        c[i] = a[i][-1] - sum(a[i][j] * c[j] for j in range(i + 1, n))
    assert min(c) > 0 and abs(sum(c) - 1) < TOL
    return c


def balanced(b, q):
    return tuple((j + 1) * b // q - j * b // q for j in range(q))


@lru_cache(maxsize=None)
def factor(k, s):
    """Repeated prefix sums share the same Boltzmann factor."""
    return (k * ALPHA - s).exp()


def denominator(word, full=True):
    """Sum exp(k*alpha - S[j,k]) / s[t[j+k]] over all cyclic prefixes."""
    supply = {-1: P[3], 0: P[2] + P[3] if full else P[2], 1: P[2]}
    q = len(word)
    total = D(0)
    for j in range(q):
        s = 0
        for k in range(q):
            t = word[(j + k) % q]
            total += factor(k, s) / supply[t]
            s += t
    return total


def check_order(b, q):
    """Compare the balanced word against every signed word at this slope."""
    best = denominator(balanced(b, q))
    for word in product((-1, 0, 1), repeat=q):
        if sum(word) == b:
            assert denominator(word) >= best - TOL


def catalyst_work(b, q, full=False):
    """Solve the marginal map for one or both available swaps on zero steps."""
    word = balanced(b, q)
    perm = list(range(4 * q))
    for j, t in enumerate(word):
        x, y = 2 * q + j, t * q + (j + 1) % q
        perm[x], perm[y] = perm[y], perm[x]
        if full and t == 0:
            # The 11 -> 01 transition also leaves the cold count unchanged.
            perm[x + q], perm[y + q] = perm[y + q], perm[x + q]
    assert all(perm[y] == x for x, y in enumerate(perm))

    matrix = [[D(0)] * q for _ in range(q)]
    for x, y in enumerate(perm):
        matrix[y % q][x % q] += P[x // q]
    c = stationary(matrix)
    pair, returned = [D(0)] * 4, [D(0)] * q
    for x, y in enumerate(perm):
        mass = P[x // q] * c[x % q]
        pair[y // q] += mass
        returned[y % q] += mass
    assert sum(abs(x - y) for x, y in zip(c, returned)) / 2 < TOL
    hot = P[2] + P[3] - pair[2] - pair[3]
    cold = pair[1] + pair[3] - P[1] - P[3]
    assert hot > cold > 0 and abs(cold / hot - D(b) / q) < TOL

    # Predict the common current from the word alone.
    current = (1 - (ALPHA * q - b).exp()) / denominator(word, full)
    assert abs(hot / (q * current) - 1) < TOL
    assert abs(cold / (b * current) - 1) < TOL
    gap = D(b) / q - ALPHA
    lam = (-gap).exp()
    g = [(-D(j * b % q) / q).exp() for j in range(q)]
    assert current >= (1 - lam) * min(g) * P[2] / sum(g) - TOL
    assert hot <= gap / 2 + TOL
    return hot - cold


def block_work(d, b, q):
    """Rearrange only within ties of b*N_hot + q*N_cold.

    Within a tie, both probability per word and energy increase with hot
    count. Swap opposite ends in batches, retaining the unpaired multiplicity.
    This also handles ties with three or more types when d exceeds q.
    """
    groups = defaultdict(list)
    for h in range(d + 1):
        for c in range(d + 1):
            groups[b * h + q * c].append([h, c, comb(d, h) * comb(d, c)])
    total = D(0)
    norm = sum(WEIGHTS) ** d
    for types in groups.values():
        lo, hi = 0, len(types) - 1
        while lo < hi:
            h1, c1, n1 = types[lo]
            h2, c2, n2 = types[hi]
            count = min(n1, n2)
            p1, p2 = (-ALPHA * h1 - c1).exp(), (-ALPHA * h2 - c2).exp()
            assert p2 > p1
            total += count * (h2 + c2 - h1 - c1) * (p2 - p1)
            types[lo][2] -= count
            types[hi][2] -= count
            if n1 == count:
                lo += 1
            if n2 == count:
                hi -= 1
    return total / norm


def check_words(d):
    """Verify the 2/3 frontier at d = 3 and 6 by enumerating raw words."""
    words = []
    for bits in product(range(2), repeat=2 * d):
        h, c = sum(bits[::2]), sum(bits[1::2])
        words.append((h, c, (-ALPHA * h - c).exp() / sum(WEIGHTS) ** d))
    if d == 3:
        # All downhill transfers satisfy the sharp bound. A stronger one fails.
        moves = [(h - i, j - c) for h, c, x in words for i, j, y in words if x > y]
        assert all(3 * cold >= 2 * hot for hot, cold in moves)
        assert any(4 * cold < 3 * hot for hot, cold in moves)

    groups = defaultdict(list)
    for h, c, mass in words:
        groups[2 * h + 3 * c].append((h + c, mass))
    before = sum((h + c) * mass for h, c, mass in words)
    after = D(0)
    for group in groups.values():
        energies = sorted(e for e, _ in group)
        masses = sorted((x for _, x in group), reverse=True)
        after += sum(e * x for e, x in zip(energies, masses))
    assert abs(before - after - block_work(d, 2, 3)) < TOL


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable the verification checks.")
    check_words(3)
    check_words(6)  # Includes a tie with three distinct excitation types.
    for slope in {frontier(d) for d in range(3, 9)}:
        check_order(*slope)
    budgets = list(map(int, sys.argv[1:])) or [3, 6, 8, 21, 55]
    print("   d    eta_max           basic            full           block"
          "    basic/block     full/block")
    for d in budgets:
        b, q = frontier(d)
        w = catalyst_work(b, q)
        u = catalyst_work(b, q, full=True)
        v = block_work(d, b, q)
        assert u > w > 0 and v > 0
        eta = Fraction(q - b, q)
        print(f"{d:4} {str(eta):>10} {w:15.8E} {u:15.8E} {v:15.8E}"
              f" {w / v:14.7E} {u / v:14.7E}")


if __name__ == "__main__":
    main()
