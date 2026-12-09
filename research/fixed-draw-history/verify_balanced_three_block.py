#!/usr/bin/env python3
"""Exact checks for the balanced n=3s fixed-draw theorem.

The mathematical proof is in balanced_three_block_fixed_draw.tex. These finite
checks are independent consistency tests, not a proof of the unrestricted
Chang--Fang conjecture. Only Python's standard library is required.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
from random import Random
import json


def h(t: int, x: Q) -> Q:
    """Success-probability upper potential for x in [0,2]."""
    if t < 0 or not Q(0) <= x <= Q(2):
        raise ValueError("Require t >= 0 and 0 <= x <= 2")
    if x == 0:
        return Q(1)
    if t == 0:
        return Q(0)
    a, b = Q(2, 3), Q(1, 3)
    if x <= 1:
        return 1 - a**t
    return 1 - x*a**t + (x-1)*b**t


def c3(m: int) -> Q:
    return Q(0) if m == 0 else 1-3*Q(2, 3)**m+3*Q(1, 3)**m


def potential_checks() -> int:
    count = 0
    for s in range(1, 9):
        for j in range(2*s+1):
            x = Q(j, s)
            target = Q(2, 3)*x
            lo = max(0, j-s)
            for ia in range(lo, j+1):
                ya = Q(ia, s)
                if ya > target:
                    continue
                for ib in range(ia, j+1):
                    yb = Q(ib, s)
                    if yb < target:
                        continue
                    if ya == yb:
                        if ya != target:
                            continue
                        weight = Q(1)
                    else:
                        weight = (yb-target)/(yb-ya)
                    for t in range(1, 10):
                        lhs = weight*h(t-1, ya)+(1-weight)*h(t-1, yb)
                        assert lhs <= h(t, x), (s, x, ya, yb, t)
                        if 1 < x < 2:
                            slack = Q(1, 3)**t*min(x-1, 2-x)
                            assert lhs <= h(t, x)-slack
                        count += 1
    return count


def mask(vertices) -> int:
    return sum(1 << i for i in vertices)


def uniform_law(types: list[int]) -> dict[int, Q]:
    types = sorted(set(types))
    return {a: Q(1, len(types)) for a in types}


def mixture(laws: list[dict[int, Q]], weights: list[int]) -> dict[int, Q]:
    result: dict[int, Q] = defaultdict(Q)
    total = sum(weights)
    for law, w in zip(laws, weights):
        for a, p in law.items():
            result[a] += Q(w, total)*p
    return dict(result)


def integer_weights(law: dict[int, Q]) -> dict[int, int]:
    den = lcm(*(p.denominator for p in law.values()))
    weights = {a: int(p*den) for a, p in law.items()}
    g = gcd(*weights.values())
    return {a: w//g for a, w in weights.items()}


def cdfs(n: int, law: dict[int, Q], max_m: int) -> list[Q]:
    weights = integer_weights(law)
    total = sum(weights.values())
    states = {0: 1}
    full = (1 << n)-1
    out = [Q(0)]
    for m in range(1, max_m+1):
        nxt: dict[int, int] = defaultdict(int)
        for u, count in states.items():
            for a, w in weights.items():
                nxt[u | a] += count*w
        states = nxt
        out.append(Q(states.get(full, 0), total**m))
    return out


def overlap_defect(s: int, law: dict[int, Q]) -> Q:
    result = Q(0)
    for a, pa in law.items():
        for b, pb in law.items():
            j = (a & b).bit_count()
            result += pa*pb*Q(min(j, s-j), s)
    return result


def balanced_laws():
    rng = Random(20261112)
    for s in range(1, 5):
        n = 3*s
        yield f"partition-{n}-{s}", n, s, uniform_law([
            mask(range(j*s, (j+1)*s)) for j in range(3)])
    for s in range(1, 4):
        n = 3*s
        yield f"complete-{n}-{s}", n, s, uniform_law([
            mask(a) for a in combinations(range(n), s)])
    yield "two-triangles", 6, 2, uniform_law([
        mask(a) for block in [range(3), range(3, 6)]
        for a in combinations(block, 2)])
    lines = []
    for c in range(3):
        lines.append(mask(3*c+y for y in range(3)))
    for slope in range(3):
        for intercept in range(3):
            lines.append(mask(3*x+(slope*x+intercept) % 3 for x in range(3)))
    yield "affine-plane-order3", 9, 3, uniform_law(lines)
    for s in [2, 3, 4]:
        n = 3*s
        for rep in range(5):
            orbit_laws = []
            for _ in range(3):
                base = rng.sample(range(n), s)
                orbit_laws.append(uniform_law([
                    mask((i+shift) % n for i in base) for shift in range(n)]))
            yield f"cyclic-mixture-{n}-{rep}", n, s, mixture(
                orbit_laws, [rng.randint(1, 9) for _ in orbit_laws])
        for rep in range(5):
            partition_laws = []
            for _ in range(5):
                perm = list(range(n)); rng.shuffle(perm)
                partition_laws.append(uniform_law([
                    mask(perm[j*s:(j+1)*s]) for j in range(3)]))
            yield f"partition-mixture-{n}-{rep}", n, s, mixture(
                partition_laws, [rng.randint(1, 9) for _ in partition_laws])


def main() -> None:
    bellman = potential_checks()
    law_count = 0
    cdf_checks = 0
    strict_checks = 0
    quantitative_checks = 0
    for name, n, s, law in balanced_laws():
        assert sum(law.values()) == 1
        assert all(a.bit_count() == s for a in law)
        assert all(sum(p for a, p in law.items() if (a >> i) & 1) == Q(1, 3)
                   for i in range(n)), name
        defect = overlap_defect(s, law)
        for m, f in enumerate(cdfs(n, law, 12)):
            assert f <= c3(m), (name, m, f, c3(m))
            cdf_checks += 1
            if m >= 3:
                assert c3(m)-f >= Q(1, 3)**(m-2)*defect, (name, m)
                quantitative_checks += 1
                if defect > 0:
                    assert f < c3(m)
                    strict_checks += 1
                else:
                    assert f == c3(m)
        law_count += 1

    # Balancing marginals on a fixed support need not improve coverage.
    # One pair has mass a; the six pairs on the other four coupons share 1-a.
    def f4(a: Q) -> Q:
        return a*(1-a)**2*(19-10*a)/9
    balanced = f4(Q(1, 3))
    unbalanced = f4(Q(3, 10))
    assert balanced == Q(188, 729)
    assert unbalanced == Q(98, 375) > balanced

    # A tempting stronger one-step tail recurrence is false.
    law = {mask([0, 1]): Q(8, 25)}
    law.update({mask(a): Q(17, 150) for a in combinations(range(2, 6), 2)})
    fs = cdfs(6, law, 16)
    tails = [1-f for f in fs]
    k = 13
    recurrence_gap = tails[k+1]-Q(2, 3)*tails[k]-Q(1, 3)**k
    assert recurrence_gap < 0
    assert all(fs[m] <= c3(m) for m in range(len(fs)))

    report = {
        "status": "All exact checks passed; finite verification is not the proof.",
        "potential_extreme_point_checks": bellman,
        "balanced_laws_checked": law_count,
        "cdf_comparisons": cdf_checks,
        "quantitative_overlap_comparisons": quantitative_checks,
        "strict_comparisons": strict_checks,
        "fixed_support_balancing_counterexample": {
            "balanced_F4": str(balanced),
            "unbalanced_F4": str(unbalanced),
            "improvement": str(unbalanced-balanced)
        },
        "false_stronger_recurrence": {"k": k, "exact_gap": str(recurrence_gap)},
    }
    output = Path(__file__).with_name("balanced_three_block_verification.json")
    output.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
