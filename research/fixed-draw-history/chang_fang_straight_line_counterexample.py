#!/usr/bin/env python3
"""Exact certificate: no uniform 3-block partition is a universal uphill ray.

The universe is {1,...,6} and packages have size 2.

p = (7/24)*Uniform(12,35,46) + (7/24)*Uniform(14,26,35)
    + (5/12)*Uniform(16,23,45).

For each of the 15 perfect matchings S, the code finds t in {3,4,5,6}
for which d/dtheta Pr_{(1-theta)p + theta S}(T<=t)|_{theta=0} < 0.

All arithmetic is integer-exact; no external libraries are required.
"""
from itertools import combinations
from fractions import Fraction

N = 6
FULL = (1 << N) - 1
DEN = 72
WEIGHTS = {
    (1, 2): 7,
    (1, 4): 7,
    (1, 6): 10,
    (2, 3): 10,
    (2, 6): 7,
    (3, 5): 14,
    (4, 5): 10,
    (4, 6): 7,
}
assert sum(WEIGHTS.values()) == DEN


def mask(coupons):
    return sum(1 << (i - 1) for i in coupons)


PACKAGES = [(mask(edge), w) for edge, w in WEIGHTS.items()]


def perfect_matchings():
    """Generate all 15 distinct partitions of six vertices into three pairs."""
    for a in combinations(range(1, 7), 2):
        if 1 not in a:
            continue
        remainder = set(range(1, 7)) - set(a)
        for b in combinations(sorted(remainder), 2):
            c = tuple(sorted(remainder - set(b)))
            if b < c:
                yield a, b, c


def advance(counts):
    """counts[U] = DEN^k * Pr(union of k p-draws equals U)."""
    updated = {}
    for union, count in counts.items():
        for package, weight in PACKAGES:
            new_union = union | package
            updated[new_union] = updated.get(new_union, 0) + count * weight
    return updated


def swap_numerator(partition, counts):
    """Returns the integer 3*DEN^(k+1)*G_S(0,k)."""
    blocks = tuple(mask(b) for b in partition)
    # Probability that k p-draws plus one uniform S-block cover everything.
    s_term = DEN * sum(
        count * sum((union | block) == FULL for block in blocks)
        for union, count in counts.items()
    )
    # Probability that k+1 p-draws cover everything.
    p_term = 3 * sum(
        count * weight
        for union, count in counts.items()
        for package, weight in PACKAGES
        if (union | package) == FULL
    )
    return s_term - p_term


def main():
    matchings = list(perfect_matchings())
    assert len(matchings) == 15
    witnesses = {}
    counts = {0: 1}
    for k in range(6):
        if k >= 2:
            for matching in matchings:
                if matching not in witnesses:
                    numerator = swap_numerator(matching, counts)
                    if numerator < 0:
                        witnesses[matching] = (k + 1, numerator)
        counts = advance(counts)
    assert len(witnesses) == 15, 'Some partition lacks a negative slope!'
    print('S       t    3*72^t*G_S(0,t-1)     exact G_S(0,t-1)')
    for matching in matchings:
        t, numerator = witnesses[matching]
        gap = Fraction(numerator, 3 * DEN ** t)
        label = ','.join(''.join(map(str, block)) for block in matching)
        print(f'{label:<11} {t:>2}  {numerator:>18}   {str(gap):>23}')
    print('CERTIFIED: every straight line to a uniform partition starts downhill')
    print('for at least one of t=3,4,5,6. In fact, only t=3,5,6 are needed.')


if __name__ == '__main__':
    main()
