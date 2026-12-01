"""Independent finite checks for the fixed-draw follow-up note (standard library)."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod


def subset_cover_counts(tickets, full):
    """Count covering ticket subsets by cardinality, with equal packages distinguishable."""
    unions = [0]
    counts = Counter()
    for ticket in tickets:
        unions.extend([past | ticket for past in unions])
    for selected, covered in enumerate(unions):
        if covered == full:
            counts[selected.bit_count()] += 1
    return counts


def inventory_bounds(size, blocks):
    """Inclusion-exclusion for the balanced partition inventory."""
    lower, extra = divmod(size, blocks)
    multiplicities = [lower + (i < extra) for i in range(blocks)]
    terms = Counter()
    for skip in range(1 << blocks):
        left = size - sum(v for i, v in enumerate(multiplicities) if skip >> i & 1)
        terms[left] += (-1) ** skip.bit_count()
    return [sum(sign * comb(left, d) for left, sign in terms.items()) for d in range(size + 1)]


def check_inventories():
    checks = 0
    for n, types in [(4, [i for i in range(16) if i.bit_count() <= 2]),
                     (6, [0, 3, 12, 48, 5, 10, 17, 34])]:
        q = n // 2
        full = (1 << n) - 1
        for size in range(1, 7):
            bound = inventory_bounds(size, q)
            optimum = [(3 << (2 * (i % q))) for i in range(size)]
            optimum_counts = subset_cover_counts(optimum, full)
            assert all(optimum_counts[d] == v for d, v in enumerate(bound))
            for tickets in combinations_with_replacement(types, size):
                counts = subset_cover_counts(tickets, full)
                assert all(counts[d] <= v for d, v in enumerate(bound))
                checks += 1
    return checks


def affine_coefficients(n, horizon, base, direction):
    """Compute the first two Taylor coefficients by full coupon inclusion-exclusion."""
    first = second = 0
    for omitted in range(1 << n):
        a = sum(p for package, p in base.items() if not package & omitted)
        b = sum(p for package, p in direction.items() if not package & omitted)
        sign = (-1) ** omitted.bit_count()
        first += sign * horizon * a ** (horizon - 1) * b
        second += sign * comb(horizon, 2) * a ** (horizon - 2) * b ** 2
    return first, second


def check_local_costs():
    checked = 0
    for q in (2, 3, 4):
        n = 2 * q
        blocks = [3 << (2 * i) for i in range(q)]
        uniform = dict.fromkeys(blocks, Fraction(1, q))
        for k in range(q, q + 5):
            def success(j):
                return sum((-1) ** i * comb(q, i) * Fraction(q - i, q) ** j
                           for i in range(q + 1))
            alpha = k * (success(k) - success(k - 1))
            h = sum((-1) ** i * comb(q - 2, i) * Fraction(q - 1 - i, q) ** (k - 2)
                    for i in range(q - 1))
            beta = comb(k, 2) * h
            for a, b in combinations(blocks, 2):
                assert affine_coefficients(n, k, uniform, {a: 1, b: -1}) == (0, -2 * beta)
                checked += 1
            for outside in range(1 << n):
                if outside in uniform or outside.bit_count() > 2:
                    continue
                direction = {block: -mass for block, mass in uniform.items()}
                direction[outside] = 1
                first, _ = affine_coefficients(n, k, uniform, direction)
                assert first == -alpha
                checked += 1
    return checked


def quota_cdfs(n, quota, tickets, horizon):
    """Count ordered ticket paths by the complete capped vector of multiplicities."""
    draws = Counter(tickets)
    state = {(0,) * n: 1}
    full = (quota,) * n
    result = [Fraction(0)]
    for step in range(1, horizon + 1):
        following = defaultdict(int)
        for before, paths in state.items():
            for package, count in draws.items():
                after = tuple(min(quota, v + ((package >> i) & 1)) for i, v in enumerate(before))
                following[after] += paths * count
        state = following
        result.append(Fraction(state.get(full, 0), len(tickets) ** step))
    return result


def check_quotas():
    earliest = witness = 0
    n = 4
    types = [i for i in range(1 << n) if i.bit_count() <= 2]
    pairs = [a | b for a, b in combinations((1, 2, 4, 8), 2)]
    for r in (2, 3):
        k = 2 * r
        best = quota_cdfs(n, r, [3, 12], k + 3)
        assert best[k] == Fraction(factorial(k), factorial(r) ** 2 * 2 ** k)
        for tickets in combinations_with_replacement(types, 3):
            has_witness = any(all(t & pair != pair for t in tickets) for pair in pairs)
            horizon = k + 3 if has_witness else k
            prob = quota_cdfs(n, r, tickets, horizon)
            assert all(v == 0 for v in prob[:k]) and prob[k] <= best[k]
            earliest += 1
            if has_witness:
                assert all(x <= y for x, y in zip(prob, best))
                witness += 1
        # All six edges on four coupons have no two-coupon witness.
        all_edges = [p for p in types if p.bit_count() == 2]
        assert quota_cdfs(n, r, all_edges, k)[k] <= best[k]
        earliest += 1
    # A nonpartition law on a six-cycle has three distinguished coupons.
    q = 3
    k = 2 * q
    even = (1, 4, 16)
    odd = (2, 8, 32)
    cycle = [even[i] | odd[j] for i in range(q) for j in (i, (i + 1) % q)]
    optimal = quota_cdfs(6, 2, [3, 12, 48], k + 3)
    assert optimal[k] == Fraction(factorial(k), 2 ** q * q ** k)
    for tickets in (cycle, cycle + [cycle[0]], cycle + [0, 1]):
        observed = quota_cdfs(6, 2, tickets, k + 3)
        assert all(x <= y for x, y in zip(observed, optimal))
        witness += 1
    return earliest, witness


if __name__ == '__main__':
    print('PASS: finite inventories checked at every sample size:', check_inventories())
    print('PASS: local loss and curvature identities:', check_local_costs())
    earliest, witness = check_quotas()
    print('PASS: first feasible repeated-quota comparisons:', earliest)
    print('PASS: distinguished-coupon comparisons through three additional draws:', witness)
