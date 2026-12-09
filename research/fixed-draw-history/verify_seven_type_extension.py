#!/usr/bin/env python3
"""Exact checks accompanying the seven-type Chang--Fang extension.

Python standard library only. These finite checks supplement, not replace,
the structural proof of the seven-vertex half-integral witness lemma.

Run: python verify_seven_type_extension.py
"""
from __future__ import annotations
from fractions import Fraction
from itertools import combinations, product
from random import Random
from typing import Sequence


def find_witness(packages: Sequence[frozenset[int]], n: int) -> list[int] | None:
    """Find six coupon labels, with repetition, loading each package <= 2."""
    incidence = [tuple(i for i, p in enumerate(packages) if c in p)
                 for c in range(n)]
    # Two labels with identical incidence are interchangeable.
    representatives: dict[tuple[int, ...], int] = {}
    for c, pattern in enumerate(incidence):
        representatives.setdefault(pattern, c)
    patterns = sorted(representatives, key=lambda a: (len(a), a))
    for triple in combinations(patterns, 3):
        if all(set(triple[i]).isdisjoint(triple[j])
               for i, j in ((0, 1), (0, 2), (1, 2))):
            out = [0] * n
            for pattern in triple:
                out[representatives[pattern]] = 2
            return out
    loads = [0] * len(packages)
    selected: list[int] = []

    def search(start: int) -> bool:
        if len(selected) == 6:
            return True
        for j in range(start, len(patterns)):
            pattern = patterns[j]
            if any(loads[i] == 2 for i in pattern):
                continue
            for i in pattern:
                loads[i] += 1
            selected.append(j)
            if search(j):
                return True
            selected.pop()
            for i in pattern:
                loads[i] -= 1
        return False

    if not search(0):
        return None
    out = [0] * n
    for j in selected:
        out[representatives[patterns[j]]] += 1
    return out


def verify_witness(packages: Sequence[frozenset[int]], counts: Sequence[int]) -> None:
    assert sum(counts) == 6
    assert all(isinstance(x, int) and x >= 0 for x in counts)
    assert all(sum(counts[c] for c in p) <= 2 for p in packages)


def determinant(matrix: Sequence[Sequence[int]]) -> Fraction:
    a = [[Fraction(x) for x in row] for row in matrix]
    value = Fraction(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            value = -value
        d = a[i][i]
        value *= d
        for j in range(i + 1, len(a)):
            q = a[j][i] / d
            for k in range(i, len(a)):
                a[j][k] -= q * a[i][k]
    return value


def check_seven_type_instances() -> None:
    rng = Random(20261112)
    total = 0
    for s in (2, 3, 4, 5, 6):
        n, accepted, attempts = 3 * s, 0, 0
        while accepted < 80:
            attempts += 1
            if attempts > 200000:
                raise RuntimeError('Configuration sampler exhausted its attempt limit.')
            degrees = [2] * n
            for _ in range(s):
                degrees[rng.randrange(n)] += 1
            stubs = [c for c, degree in enumerate(degrees) for _ in range(degree)]
            rng.shuffle(stubs)
            packages = [frozenset(stubs[j * s:(j + 1) * s]) for j in range(7)]
            if any(len(p) != s for p in packages) or len(set(packages)) != 7:
                continue
            assert all(sum(c in p for p in packages) >= 2 for c in range(n))
            counts = find_witness(packages, n)
            assert counts is not None, (s, packages)
            verify_witness(packages, counts)
            accepted += 1
        total += accepted
        print(f's={s}: {accepted} exact six-witness certificates verified')
    print(f'Total: {total} exact certificate checks')


def check_eight_type_obstruction() -> None:
    # Zero-based coupon labels; add one to compare with the mathematical note.
    packages = [frozenset(p) for p in (
        (0, 2, 3), (0, 2, 7), (0, 3, 6), (1, 4, 5),
        (1, 5, 8), (2, 6, 7), (3, 7, 8), (4, 6, 8))]
    masses = [Fraction(a, 9) for a in (1, 1, 1, 2, 1, 1, 1, 1)]
    assert sum(masses) == 1
    assert all(sum(p for p, a in zip(masses, packages) if c in a) == Fraction(1, 3)
               for c in range(9))
    assert find_witness(packages, 9) is None
    maximum = max(sum(z) for z in product(range(3), repeat=9)
                  if all(sum(z[c] for c in a) <= 2 for a in packages))
    assert maximum == 5
    columns = (0, 1, 2, 3, 4, 6, 7, 8)
    matrix = [[int(c in a) for c in columns] for a in packages]
    assert determinant(matrix) == 9
    print('Eight-type obstruction: maximum integer witness size = 5')
    print('Balanced law checked exactly; full-row-rank minor determinant = 9')


if __name__ == '__main__':
    check_seven_type_instances()
    check_eight_type_obstruction()
