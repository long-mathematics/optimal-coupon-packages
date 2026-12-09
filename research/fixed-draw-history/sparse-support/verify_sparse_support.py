#!/usr/bin/env python3
"""Independent exact checks for the sparse-support fixed-draw theorem.

Claim: on n=q*s coupons, any iid law on at most q+3 packages of size <=s
has completion CDF <= the uniform q-block partition CDF. These finite checks
support, but do not prove, the theorem in sparse_support_note.md.

All CDF comparisons use integer counts/Fraction, never floating point.
The union-state recurrence is independent of inclusion-exclusion.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random
from collections import defaultdict
import json


def onto_count(q: int, m: int) -> int:
    if m < q:
        return 0
    return sum((-1)**j * comb(q,j) * (q-j)**m for j in range(q+1))


def exact_cdfs(n: int, masks: list[int], weights: list[int], max_m: int):
    if len(masks) != len(weights) or any(w <= 0 for w in weights):
        raise ValueError('Positive integer weights required, one per mask.')
    total=sum(weights)
    states={0:1}
    full=(1<<n)-1
    out=[Fraction(0)]
    for m in range(1,max_m+1):
        nxt=defaultdict(int)
        for state,count in states.items():
            for a,w in zip(masks,weights):
                nxt[state|a]+=count*w
        states=nxt
        out.append(Fraction(states.get(full,0),total**m))
    return out


def triangle_cdf(m: int) -> Fraction:
    if m == 0:
        return Fraction(0)
    return (1-6*Fraction(2,3)**m+4*Fraction(1,2)**m
            +9*Fraction(1,3)**m-12*Fraction(1,6)**m)


def main():
    rng=Random(20261112)
    comparisons=0
    cases=0
    strict_cases=0
    # Include asymmetric positive weights, sparse overlapping supports and
    # full and smaller packages. Random supports may fail to cover: those
    # are recorded, rather than silently omitted.
    uncovered_cases=0
    for q,s in [(3,2),(3,3),(4,2),(4,3),(5,2),(6,2)]:
        n=q*s
        all_masks=[sum(1<<i for i in a) for a in combinations(range(n),s)]
        for K in range(q,q+4):
            for trial in range(20):
                masks=rng.sample(all_masks,K)
                if trial%4 == 0:
                    j=rng.randrange(K)
                    masks[j]&=masks[j]-1
                weights=[rng.randint(1,11) for _ in masks]
                union=0
                for a in masks: union|=a
                uncovered_cases+=union != (1<<n)-1
                cdfs=exact_cdfs(n,masks,weights,q+8)
                strict=True
                for m,p in enumerate(cdfs):
                    ref=Fraction(onto_count(q,m),q**m)
                    assert p<=ref,(q,s,K,m,masks,weights,p,ref)
                    comparisons+=1
                    if m>=q and p==ref: strict=False
                strict_cases+=strict
                cases+=1
    # Nontrivial random laws with guaranteed full support-union.
    covering_cases=0
    covering_checks=0
    covering_strict=0
    for q,s in [(3,2),(3,3),(4,2),(4,3),(5,2),(6,2)]:
        n=q*s
        all_masks=[sum(1<<i for i in a) for a in combinations(range(n),s)]
        full=(1<<n)-1
        for K in range(q,q+4):
            for trial in range(15):
                labels=list(range(n));rng.shuffle(labels)
                masks=[sum(1<<i for i in labels[j*s:(j+1)*s]) for j in range(q)]
                extras=[a for a in all_masks if a not in masks]
                masks+=rng.sample(extras,K-q)
                # Move through covering supports, not merely partition plus extras.
                for _ in range(150):
                    j=rng.randrange(K)
                    new=rng.choice(all_masks)
                    if new in masks: continue
                    candidate=masks.copy();candidate[j]=new
                    union=0
                    for a in candidate:union|=a
                    if union==full:masks=candidate
                if trial%3==0:
                    j=rng.randrange(K)
                    candidate=masks.copy();candidate[j]&=candidate[j]-1
                    union=0
                    for a in candidate:union|=a
                    if union==full:masks=candidate
                weights=[rng.randint(1,11) for _ in masks]
                cdfs=exact_cdfs(n,masks,weights,q+10)
                strict=True
                for m,p in enumerate(cdfs):
                    ref=Fraction(onto_count(q,m),q**m)
                    assert p<=ref,(q,s,K,m,masks,weights,p,ref)
                    covering_checks+=1
                    if m>=q and p==ref:strict=False
                covering_strict+=strict
                covering_cases+=1
    # Nonprivate six-type boundary: disjoint triangles.
    masks=[(1<<a)|(1<<b) for a,b in [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3)]]
    direct=exact_cdfs(6,masks,[1]*6,50)
    triangle_checks=0
    for m,p in enumerate(direct):
        assert p==triangle_cdf(m),(m,p,triangle_cdf(m))
        ref=Fraction(onto_count(3,m),3**m)
        assert p<=ref
        if m>=3: assert p<ref
        triangle_checks+=1
    # Exact check of the algebraic positive-gap induction.
    gap_checks=0
    for m in range(2,101):
        D=3*4**m-4*3**m-6*2**m+12
        Dnext=3*4**(m+1)-4*3**(m+1)-6*2**(m+1)+12
        assert Dnext-3*D == 3*4**m+6*2**m-24
        assert D>=0 and Dnext>0
        gap_checks+=1
    # Uniform partition attainment, including large draw counts.
    partition_checks=0
    for q in range(1,9):
        for s in [1,2,3]:
            masks=[((1<<s)-1)<<(j*s) for j in range(q)]
            direct=exact_cdfs(q*s,masks,[1]*q,q+12)
            for m,p in enumerate(direct):
                assert p==Fraction(onto_count(q,m),q**m)
                partition_checks+=1
    report=dict(random_laws=cases,random_laws_not_covering_universe=uncovered_cases,
                random_laws_strict_at_all_tested_feasible_horizons=strict_cases,
                exact_random_cdf_comparisons=comparisons,
                guaranteed_covering_random_laws=covering_cases,
                guaranteed_covering_exact_cdf_checks=covering_checks,
                guaranteed_covering_laws_strict_at_all_tested_feasible_horizons=covering_strict,
                two_triangle_formula_checks=triangle_checks,
                positive_gap_recurrence_checks=gap_checks,
                partition_attainment_checks=partition_checks,
                status='all exact checks passed')
    print(json.dumps(report,indent=2))

if __name__=='__main__': main()
