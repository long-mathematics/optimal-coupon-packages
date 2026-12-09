#!/usr/bin/env python3
"""Exact counterexample to uniform-partition local ascent.

Universe: {1,...,6}; package size: 2; number of draws: 4.
p({1,2}) = 5/17. Each pair inside {3,4,5,6} has probability 2/17.
All arithmetic is exact; requires only Python's standard library.
"""
from fractions import Fraction
from itertools import combinations, product


def mask(coupons):
    return sum(1 << (c - 1) for c in coupons)


def label(package):
    return ''.join(str(c) for c in range(1, 7) if package & (1 << (c - 1)))


def main():
    full = (1 << 6) - 1
    packages = [mask(pair) for pair in combinations(range(1, 7), 2)]
    private = mask((1, 2))
    support = {private: 5}
    support.update({mask(pair): 2 for pair in combinations(range(3, 7), 2)})
    assert sum(support.values()) == 17
    denominator = 17

    # Numerators of g_A = P(A union three independent draws is the universe).
    numerators = {}
    for a in packages:
        total = 0
        for b, c, d in product(support, repeat=3):
            if a | b | c | d == full:
                total += support[b] * support[c] * support[d]
        numerators[a] = total
    g = {a: Fraction(v, denominator**3) for a, v in numerators.items()}
    F = sum(Fraction(w, denominator) * g[a] for a, w in support.items())

    # Independently enumerate every successful ordered four-tuple.
    numerator_F = 0
    for a, b, c, d in product(support, repeat=4):
        if a | b | c | d == full:
            numerator_F += support[a] * support[b] * support[c] * support[d]
    assert F == Fraction(numerator_F, denominator**4)
    assert F == Fraction(21840, 83521)

    partitions = [
        triple for triple in combinations(packages, 3)
        if (triple[0] | triple[1] | triple[2]) == full
    ]
    assert len(partitions) == 15
    scores = [(sum(g[a] for a in pi) / 3, pi) for pi in partitions]
    assert max(score for score, _ in scores) == Fraction(1284, 4913)
    assert all(score < F for score, _ in scores)

    print('Exact g numerators (common denominator 17^3 = 4913):')
    for a in packages:
        print(f'  {label(a)}: {numerators[a]}')
    print('\nAll 15 uniform-partition directions:')
    for score, pi in scores:
        derivative = 4 * (score - F)
        print(f"  {'|'.join(label(a) for a in pi)}: score={score}, derivative={derivative}")
    maximum = max(score for score, _ in scores)
    print(f'\nF_4(p)                 = {F}')
    print(f'maximum partition score = {maximum}')
    print(f'local ascent gap        = {maximum - F}')
    print(f'maximum ray derivative  = {4 * (maximum - F)}')
    assert maximum - F == Fraction(-12, 83521)
    assert 4 * (maximum - F) == Fraction(-48, 83521)
    print('VERIFIED: every uniform-partition ray initially decreases F_4.')


if __name__ == '__main__':
    main()
