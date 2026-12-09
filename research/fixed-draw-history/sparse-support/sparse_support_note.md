# Sparse-support fixed-draw comparison for coupon packages

Christopher D. Long — research note, November 12, 2026

## Status and scope

This note establishes a restricted fixed-draw theorem. It does **not** establish the unrestricted fixed-draw partition conjecture. The restriction concerns the number of distinct positive-probability package types, not the number of coupons in a package. No fairness or equal-marginal hypothesis is imposed. The proofs are self-contained; finite computations are independent checks, not substitutes for the proofs.

Write

\[
C_q(m)=\frac{q!\,{m\brace q}}{q^m},\qquad m\ge0,
\]

where the expression vanishes for \(m<q\). This is the completion probability after \(m\) iid draws from \(q\) equally likely categories.

## Theorem

Let \(n=qs\), with \(q,s\ge1\) integers. Let \(\mu\) be an iid package law on subsets of \([n]\) of size at most \(s\), with at most \(q+3\) distinct positive-probability package types. Then

\[
\Pr_\mu(T\le m)\le C_q(m)\qquad(m\ge0).
\]

For every fixed \(m\ge q\), equality holds if and only if \(\mu\) assigns probability \(1/q\) to each block of a partition into \(q\) disjoint \(s\)-sets.

Consequently the uniform partition law is stochastically optimal throughout this support class, and uniquely attains every feasible fixed-draw optimum.

## 1. Elementary categorical comparison

Among distributions on \(q\) ordinary coupon types, the uniform distribution maximizes the probability of seeing all types within \(m\) draws, for every \(m\). For \(m\ge q\), it is the unique maximizer.

To see this, fix the total probability of two types. Condition on which draws fall outside that pair, and on their labels. If the outside labels have all appeared, and \(k\) draws fall in the selected pair, the conditional probability of seeing both selected types is zero for \(k=0\), and

\[
1-u^k-(1-u)^k \quad(k\ge1).
\]

It is maximized at \(u=1/2\), strictly for \(k\ge2\) unless the pair is already balanced. Iterated pair averaging gives the uniform law. For \(m\ge q\), all-positive unequal probabilities admit an outside-label configuration and at least two pair draws with positive probability, so averaging an unequal pair gives strict improvement. A zero-probability type gives zero completion probability.

## 2. Private-package peeling

Assume all packages have size exactly \(s\). A coupon is *private* to package \(A\) if \(A\) is the only positive-probability package containing it. Write \(a=\mu(A)\). If the union of the support is \([n]\) and \(q\ge2\), then \(0<a<1\).

Let \(K\) be the number of copies of \(A\) among the first \(m\) draws. Completion requires \(K\ge1\). Given \(K=k\ge1\), all coupons in \(A\) have been collected. The other \(m-k\) draws, restricted to \([n]\setminus A\), are iid under the conditional law given that the package is not \(A\). Call the projected law \(\nu\). Its universe has \((q-1)s\) coupons, its packages have size at most \(s\), and its support has at most one fewer type.

If the fixed-draw comparison is known for \(\nu\), then

\[
\Pr_\mu(T\le m)
\le\sum_{k=1}^m {m\choose k}a^k(1-a)^{m-k}C_{q-1}(m-k).
\tag{1}
\]

The right side is exactly the ordinary \(q\)-coupon completion probability for category probabilities

\[
\left(a,\frac{1-a}{q-1},\ldots,\frac{1-a}{q-1}\right),
\]

so it is at most \(C_q(m)\).

If \(m\ge q\), equality forces \(a=1/q\). The term \(k=m-q+1\) in (1) has positive weight, so equality also forces

\[
\Pr_\nu(T\le q-1)=C_{q-1}(q-1).
\]

Whenever equality rigidity is known for the projected problem, \(\nu\) must be a uniform partition law. Every projected package therefore has size \(s\). Since the original package has size \(s\), it was disjoint from \(A\). Thus the original law is itself a uniform partition law.

## 3. The base cases \(q=1,2\)

The case \(q=1\) is immediate. A positive-probability proper subset, repeated \(m\) times, prevents equality for any finite \(m\ge1\).

For \(q=2\) and exact-size packages, let \(U_m\) be the number of missing coupons after \(m\ge1\) draws. After the first draw, \(0\le U_m\le s\). If \(p_i=\Pr(i\in S)\), then \(\sum_i p_i=s\), and

\[
\Pr(T>m)\ge\frac{\mathbb E U_m}{s}
=\frac1s\sum_{i=1}^{2s}(1-p_i)^m
\ge2^{1-m}.
\]

This gives \(\Pr(T\le m)\le C_2(m)=1-2^{1-m}\) for \(m\ge1\).

For \(m\ge2\), equality in Jensen requires every \(p_i=1/2\), and equality in the first inequality requires \(U_m\in\{0,s\}\) almost surely. If two distinct supported packages \(A,B\) intersect, a word containing only \(A,B\), with both present, has \(U_m=|A\cap B|\in(0,s)\), a contradiction. Hence the support consists of two disjoint packages, each of probability \(1/2\).

The fixed-draw half-universe theorem is due to Fang and Chang [1]; the argument above is included to make the induction self-contained.

## 4. Six package types on \(3s\) coupons

Assume \(q=3\), exact package size \(s\), and at most six types. If the support does not cover the universe, the conclusion is immediate. A private coupon permits peeling to the already proved \(q=2\) case.

Otherwise every coupon belongs to at least two package types. Counting incidences gives

\[
2(3s)\le\sum_{A\in\operatorname{supp}\mu}|A|\le6s.
\]

Thus there are exactly six types and every coupon belongs to exactly two of them.

### 4.1 A six-vertex graph

Make the package types the vertices of a graph and the coupons its edges, joining the two packages containing each coupon. Parallel edges are allowed. Each vertex has degree \(s\). After combining parallel edges, the values

\[
x_{uv}=\frac{\#\{\text{coupons belonging to packages }u,v\}}{s}
\]

satisfy \(x_{uv}\ge0\) and \(\sum_{v}x_{uv}=1\) at every vertex.

The polytope defined by these equalities has an extreme point whose positive-edge support is a disjoint union of single edges and odd cycles. Here is an elementary proof. A positive-support vertex of degree one forces its incident weight to be one and its neighbor to have no other positive edge. Remove these isolated edges. Every remaining component has minimum degree at least two. If it has more edges than vertices, the vertex-edge incidence matrix has a nonzero kernel vector; a sufficiently small positive and negative perturbation along it contradicts extremality. It follows that every remaining component is a cycle. An even cycle again admits an alternating perturbation, so only odd cycles remain.

On six vertices, the possibilities are precisely three disjoint edges or two disjoint triangles. All selected edges were present in the original graph, so their coverage is necessary for original coupon completion.

### 4.2 Three disjoint edges

Every selected pair of package vertices must be hit. Group the six package labels according to the three pairs. The resulting problem is an ordinary three-coupon problem with arbitrary category probabilities, so its completion probability is at most \(C_3(m)\).

For equality at any \(m\ge3\), the group probabilities would have to be equal, and every word seeing all three groups would have to complete the original collection. In particular every choice of one package from each pair would cover the universe: any failing triple can be extended to a failing word of length \(m\) by repetition. Three covering \(s\)-sets on \(3s\) coupons must partition the universe. Fixing two selected packages then forces the two possible packages in the third pair to be identical. This contradicts the definition of six distinct types. Thus this genuinely six-type case is strict.

### 4.3 Two disjoint triangles

To cover the three edges of a triangle, at least two of its three vertices must be drawn. Hence completion requires at least two distinct labels in each of two disjoint triples.

Conditional on \(k\) draws in a triple, Jensen's inequality shows that the probability of seeing at least two distinct labels is maximized by equal probabilities within that triple. Set

\[
b_0=b_1=0,\qquad b_k=1-3^{1-k}\quad(k\ge2).
\]

If \(a\) is the probability of drawing from the first triple, the completion probability is therefore at most

\[
\sum_{k=0}^m {m\choose k}a^k(1-a)^{m-k}b_kb_{m-k}.
\tag{2}
\]

The sequence \(b_k\) is log-concave on its positive support, since, for \(k\ge2\),

\[
b_k^2-b_{k-1}b_{k+1}=\frac43\,3^{1-k}>0.
\]

Consequently \(c_k=b_kb_{m-k}\) is symmetric and nondecreasing up to the midpoint. It is a nonnegative linear combination of indicators of centered intervals \(\{r,\ldots,m-r\}\). For \(X\sim\operatorname{Bin}(m,a)\), each centered-interval probability is maximized at \(a=1/2\): its derivative is

\[
m\left[\Pr\{\operatorname{Bin}(m-1,a)=r-1\}
-\Pr\{\operatorname{Bin}(m-1,a)=m-r\}\right],
\]

which is nonnegative for \(a\le1/2\) and nonpositive for \(a\ge1/2\). Thus (2) is maximized by the uniform law on the six labels.

For that law, direct inclusion-exclusion gives, for \(m\ge1\),

\[
B_m=1-6(2/3)^m+4(1/2)^m+9(1/3)^m-12(1/6)^m.
\]

The gap from the three-block partition is

\[
C_3(m)-B_m
=\frac{D_m}{6^m},\qquad
D_m=3\cdot4^m-4\cdot3^m-6\cdot2^m+12.
\]

Here \(D_2=0\) and

\[
D_{m+1}-3D_m=3\cdot4^m+6\cdot2^m-24>0\qquad(m\ge2).
\]

Therefore the comparison is strict for every \(m\ge3\). The earlier horizons are trivial.

This completes the six-type base case, with equality rigidity.

## 5. Induction for arbitrary \(q\)

Suppose \(q\ge4\), all packages have size exactly \(s\), and there are \(K\le q+3\) types. If every coupon appeared in at least two types, then

\[
2qs\le Ks\le(q+3)s<2qs,
\]

a contradiction. Thus some coupon is private to a package \(A\).

Peel \(A\). The projected law has \((q-1)s\) coupons, package size at most \(s\), and at most

\[
K-1\le q+2=(q-1)+3
\]

types. The induction hypothesis and (1) give the claimed comparison. The equality argument in Section 2 gives the unique uniform partition law at each \(m\ge q\).

## 6. Packages smaller than \(s\)

Enlarge every package deterministically to an \(s\)-set. This preserves iid sampling, does not increase the number of distinct types after coincident enlarged packages are merged, and can only decrease completion time. The exact-size theorem therefore proves the inequality for the at-most-size class.

For equality at \(m\ge q\), the enlarged law must be a uniform partition law. If \(q\ge2\) and some original package \(C\) is a proper subset of its enlarged partition block, take \(C\) once, take one original package mapping to each other block, and fill any remaining positions by repeating a package from another block. This positive-probability word completes the enlarged collection but misses a coupon from the block of \(C\) in the original collection. Thus equality is impossible. The case \(q=1\) was handled in Section 3.

The theorem is proved.

## 7. What remains

The unrestricted conjecture drops the support bound \(|\operatorname{supp}\mu|\le q+3\). The note makes no claim to have proved that statement.

A counterexample with smallest possible \(q\), after augmentation to full-size packages, can have no private coupon: otherwise peeling would reduce it to a smaller-\(q\) counterexample. Consequently its number of types \(K\) must satisfy \(K\ge2q\). The theorem above also forces \(K\ge q+4\). Thus a smallest-\(q\) counterexample would have

\[
K\ge\max\{2q,q+4\}.
\]

In particular the first unresolved support size when \(q=3\) is seven. This is a reduction of the remaining problem, not evidence that a counterexample exists.

## 8. Verification

`verify_sparse_support.py` uses an integer-weight union-state dynamic program independent of the analytic proof. The recorded run includes:

- 5,460 exact CDF comparisons for 360 randomly varied laws whose support-union is guaranteed to cover the universe;
- 6,320 further exact CDF comparisons for 480 random laws, of which 435 do not cover the universe (these comparisons are correspondingly trivial and are reported separately);
- 51 exact checks of the two-triangle formula;
- 99 exact checks of its positive-gap recurrence;
- 420 checks of partition attainment.

All checks passed. The tested parameter pairs \((q,s)\) for the random laws are \((3,2),(3,3),(4,2),(4,3),(5,2),(6,2)\). The script includes nonuniform package probabilities and some smaller packages. No numerical computation is used to infer a universal inequality.

Exploratory bounded-drift calculations are not used in this proof and are not claimed as an additional theorem. No claim of independent refereeing or formal verification is made.

## References and attribution

[1] C. Fang and E.-C. Chang, *Optimal strategy of coupon subset collection when each package contains half of the coupons*, Information Processing Letters **114** (2014), no. 12, 703–705. DOI: 10.1016/j.ipl.2014.06.012. Their Theorem 2 proves the fixed-draw half-universe comparison used as the historical base case here.

[2] D. Berend and T. Sher, *On a conjecture on uniform group drawings in the coupon collector problem*, arXiv:2509.17201v2 (May 11, 2026); Stochastic Models (2026), DOI: 10.1080/15326349.2026.2671340. Their introduction distinguishes the general decomposition conjecture from Schilling's conjecture. This note does not assert that [2] proves the unrestricted fixed-draw comparison.

The fractional-matching support fact and categorical balancing fact are proved directly above, so no external structural theorem is being invoked without proof. No absolute literature-priority claim is made for the sparse-support theorem.
