#!/usr/bin/env python3
"""Exact auxiliary checks for the six-coupon fixed-draw proof.

The mathematical proof is self-contained, except for its cited sparse-support
base lemma. These finite checks independently verify the small graph/Q tables.
"""
from fractions import Fraction
from itertools import combinations, permutations
from collections import Counter, defaultdict
from math import comb

N=6
EDGES=list(combinations(range(N),2))
EDGE_IDS={edge:i for i,edge in enumerate(EDGES)}
G={(0,1),(0,2),(0,3),(1,2),(3,4),(3,5),(4,5)}
w={(0,3):2,(1,2):1,(4,5):1,(0,1):-1,(0,2):-1,(3,4):-1,(3,5):-1}

def Q(missing):
    return sum(c*d for a,c in w.items() for b,d in w.items()
               if set(missing).issubset(set(a)|set(b)))

assert sum(w.values())==0
for k in (0,1,2,3):
    assert all(Q(missing)>=0 for missing in combinations(range(N),k))
for e in G:
    missing=tuple(i for i in range(N) if i not in e)
    assert Q(missing)>=0
assert Q((0,3,4,5))==4 # remaining draws all 12 -> strict curvature

# Exhaust all 4-cycles and every 7-edge C4-free graph with min degree >=2.
C4=set()
for vertices in combinations(range(N),4):
    for order in permutations(vertices):
        cycle=frozenset(tuple(sorted((order[i],order[(i+1)%4]))) for i in range(4))
        C4.add(cycle)
assert len(C4)==45

def is_c4_free(edges):
    edge_set=set(edges)
    return not any(cycle.issubset(edge_set) for cycle in C4)

max_c4=0
class_counts=Counter()
for mask in range(1<<len(EDGES)):
    es={EDGES[j] for j in range(len(EDGES)) if mask & (1<<j)}
    if not is_c4_free(es):continue
    max_c4=max(max_c4,len(es))
    if len(es)!=7:continue
    deg=[sum(i in e for e in es) for i in range(N)]
    if min(deg)<2:continue
    # A connected seven-edge graph has a bridge iff removing that edge
    # disconnects the six vertices.
    def connected(edge_set):
        seen={0}
        while True:
            new=seen|{v for a,b in edge_set for v in (a,b) if (a in seen or b in seen)}
            if new==seen:break
            seen=new
        return len(seen)==N
    bridges=sum(not connected(es-{e}) for e in es)
    tri=sum(all(tuple(sorted(e)) in es for e in combinations(t,2))
            for t in combinations(range(N),3))
    class_counts[(bridges,tri)]+=1
assert max_c4==7, max_c4
assert class_counts==Counter({(0,1):360,(1,2):90}),class_counts

# Spot check finite-horizon inequality for rational laws with full support G.
def exact_cdf(weights,m):
    W=sum(weights)
    probs=[Fraction(v,W) for v in weights]
    states={0:Fraction(1)}
    for _ in range(m):
        new=defaultdict(Fraction)
        for mask,p in states.items():
            for (a,b),v in zip(EDGES,probs):
                if v: new[mask|(1<<a)|(1<<b)]+=p*v
        states=new
    return states.get((1<<N)-1,Fraction(0))

for weight_seed in range(1,11):
    weights=[(i*i+3*i+7*weight_seed)%13+1 if e in G else 0
             for i,e in enumerate(EDGES)]
    for m in range(3,10):
        c3=Fraction(1)-3*Fraction(2,3)**m+3*Fraction(1,3)**m
        assert exact_cdf(weights,m)<c3,(weight_seed,m)

print('PASS: signed curvature table, C4-free graph bound,')
print('      seven-edge graph classes (360 theta + 90 bridge),')
print('      70 independent exact-CDF spot checks.')
