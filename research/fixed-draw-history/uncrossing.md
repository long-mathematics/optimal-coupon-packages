# Tensor uncrossing and finite support bounds

November 2026 research draft.

## 1. A rigorous Zykov-type reduction

The first useful result is that we can sometimes bypass uncrossing entirely by finding three coupons that never occur together in a supported package.

**Lemma (Three separated witnesses).** Suppose $n=3s$, and there are coupons $i,j,k$ such that no positive-probability package contains two of them. Then, for every $m$,

$$
\boxed{
\Pr_\mu(T\le m)\le
\frac{6}{3^m}\begin{Bmatrix}m\\3\end{Bmatrix}.
}
$$

**Proof.** Classify each package according to whether it contains $i$, $j$, $k$, or none of them. Because these coupons never occur together, the four categories are disjoint.

To complete the collection, all three distinguished coupons must appear. Therefore

$$
\Pr_\mu(T\le m)
\le
\Pr(\text{all three distinguished categories appear}).
$$

Any probability assigned to the fourth category can be reassigned to one of the first three without decreasing this event. The classical coupon-collector comparison then says that three equally likely categories maximize the completion probability. This proves the lemma.

The significance is that **we do not need disjoint packages**. Three suitably separated coupon-incidence patterns suffice.

### Application to our seven-package grid example

For the nine coupons arranged in a $3\times3$ grid, with packages consisting of the three rows, three columns, and the main diagonal, choose

$$
(1,2),\qquad (2,3),\qquad (3,1).
$$

These off-diagonal coupons lie in different rows and different columns, and none belongs to the diagonal package.

No supported package contains two of them. Thus the seven-package grid construction is already covered by the lemma, for **arbitrary package probabilities and every draw count**.

This is an improvement over trying to analyze that example with a complicated seven-variable optimization.

## 2. A stronger pipage-rounding theorem

The key improvement is that our four-package convexity theorem extends far beyond the original four-coupon rectangle.

### Theorem: tensor-product uncrossing

Let $H,V_1,\ldots,V_r$ be pairwise disjoint coupon sets. For each $j$, choose two subsets

$$
P_j^0,P_j^1\subseteq V_j,
\qquad |P_j^0|=|P_j^1|.
$$

For every $\varepsilon\in\{0,1\}^r$, form the package

$$
A_\varepsilon
=
H\cup\bigcup_{j=1}^r P_j^{\varepsilon_j},
$$

assuming each package has size $s$.

Define the signed measure

$$
v=\sum_{\varepsilon\in\{0,1\}^r}
(-1)^{|\varepsilon|}\delta_{A_\varepsilon}.
$$

Then, throughout every feasible interval,

$$
\boxed{
(-1)^r\frac{d^2}{dt^2}F_m(\mu+tv)\ge0,
\qquad F_m(\mu)=\Pr_\mu(T\le m).
}
\tag{1}
$$

This holds for every underlying distribution $\mu$, including unequal-marginal laws.

### Proof

Let $U$ be the union of $m-2$ independently sampled packages under $\mu+tv$, and put $R=[n]\setminus(U\cup H)$.

If $R$ contains a coupon outside $\bigcup_j V_j$, the signed second derivative conditional on $U$ vanishes.

Otherwise put $R_j=R\cap V_j$, and define

$$
W_j=
2\mathbf1_{\{R_j\subseteq P_j^0\cup P_j^1\}}
-\mathbf1_{\{R_j\subseteq P_j^0\}}
-\mathbf1_{\{R_j\subseteq P_j^1\}}.
$$

Each $W_j$ is nonnegative.

Differentiating the covering polynomial twice and factoring the signed sums over the disjoint coordinate groups gives

$$
\frac{d^2}{dt^2}F_m(\mu+tv)
=
(-1)^r m(m-1)
\mathbb E\left[
\mathbf1_{\{R\subseteq\cup_j V_j\}}
\prod_{j=1}^r W_j
\right].
$$

This proves (1).

### Why this matters

For $r=2$, we obtain global convexity for any four packages arranged as

$$
\begin{matrix}
X_0\cup Y_0 & X_0\cup Y_1\\
X_1\cup Y_0 & X_1\cup Y_1
\end{matrix}
$$

whenever the $X$\-sets and $Y$\-sets lie in disjoint coordinate regions and have fixed sizes within each family.

The sets $X_0,X_1$ may differ in many coupons, as may $Y_0,Y_1$.

This is much stronger than swapping two individual coupons.

If all four package probabilities are positive, shift mass in the alternating pattern

$$
\begin{pmatrix}
+t&-t\\
-t&+t
\end{pmatrix}.
$$

Convexity guarantees that an endpoint of the feasible interval is at least as good. At that endpoint, at least one package probability is zero.

Therefore:

$$
\boxed{
\text{Some global maximizer of minimum support contains no complete factorized }2\times2\text{ rectangle.}
}
$$

This is a genuine support-reduction theorem, in precisely the spirit of pipage rounding. The endpoint principle is the mechanism used in classical pipage rounding by Ageev and Sviridenko. 

There is also an important contrast: the $r=1$ case shows that transferring mass between just two arbitrary package types produces a **concave**, not convex, objective. We therefore cannot simply merge package probabilities in a Zykov-style operation and expect improvement.

## 3. A new exact result for the first unresolved case

Combining the separated-witness lemma from above with a combinatorial argument yields another theorem.

**Theorem.** Let $n=9,s=3,m=4$. Every package law supported on at most seven distinct types satisfies

$$
\boxed{\Pr(T_\mu\le4)\le\frac49.}
$$

This improves our earlier sparse-support result, which covered at most six types for every draw count.

### Proof

Enlarge smaller packages to triples. This cannot make coverage slower or increase the number of distinct package types.

There are two cases.

**Case A: the support contains no three disjoint triples.**

Then four draws can cover all nine coupons only if all four package types are distinct. With $K\le7$ types,

$$
\Pr(T_\mu\le4)
\le24e_4(p_1,\ldots,p_K)
\le\frac{24\binom74}{7^4}
=\frac{840}{2401}
<\frac49.
$$

The second inequality follows from the elementary symmetric-mean inequality.

**Case B: the support contains three disjoint triples.**

Call them $B_1,B_2,B_3$. There are at most four additional supported triples.

I claim that we can choose one coupon from each $B_i$ such that no additional package contains two selected coupons.

To prove this, identify the $3^3=27$ possible choices with the ternary cube $\{0,1,2\}^3$.

An additional triple meeting all three blocks once forbids exactly seven choices: the radius-one Hamming ball centered at that triple.

An additional triple meeting the blocks in the pattern $(2,1,0)$ forbids six choices. A triple contained entirely within one block forbids none.

If at least two additional triples are not of the first type, their combined forbidden sets contain at most

$$
2(7)+2(6)=26
$$

choices.

If all four are of the first type, two centers must agree in at least one coordinate. Their radius-one balls overlap in at least two points, so their union has size at most $4(7)-2=26$.

Finally, suppose three are of the first type and one is of type $(2,1,0)$. To cover all 27 choices, their four forbidden sets would have to be pairwise disjoint. The three Hamming balls would then have centers at pairwise distance three, which, after relabeling, are

$$
000,\qquad111,\qquad222.
$$

Their complement consists of the six permutations of $012$. The remaining $(2,1,0)$\-type triple cannot forbid all six, since its forbidden choices have one coordinate fixed.

Thus in every case a choice survives.

The three resulting coupons are separated witnesses, so the lemma proved above gives

$$
\Pr(T_\mu\le4)\le C_3(4)=\frac49.
$$

This completes the proof.

The connection with ternary Hamming coverings is not accidental: our incidence problem has become a small covering-code problem. Such coverings are a classical topic in coding theory. 

## 4. The next obstruction really exists

Unfortunately, seven supported triples are not the end of the difficulty.

Consider the following eight triples on nine coupons:

$$
\boxed{
123,\quad456,\quad789,\quad
238,\quad239,\quad457,\quad678,\quad189.
}
$$

This system has all the troublesome properties simultaneously.

Every coupon appears in at least two supported packages, so no private-package peeling is available.

There is no triple of separated witnesses. Indeed, among coupons $1,2,3$, every choice conflicts with either coupon $8$ or $9$ through one of the extra packages. Therefore a separated witness from the third partition block must be $7$. But coupon $7$ conflicts with every choice from $4,5,6$.

The support also contains no complete four-package rectangle of the generalized type proved above. For each pair of coupons $a,b$, there is at most one common two-element core $X$ for which both $X\cup\{a\}$ and $X\cup\{b\}$ belong to the support.

Thus our three reductions—private peeling, separated witnesses, and convex rectangle compression—do not directly eliminate this system.

For the uniform law on these eight triples, exact counting gives

$$
\Pr(T\le4)=\frac{123}{1024}\approx0.12012,
$$

far below the conjectured optimum $4/9$.

It is not a counterexample. It demonstrates that the existing reductions do not yet form a complete proof.

In fact, the distinct-package argument also proves that any eight-type law containing no partition triple satisfies

$$
\Pr(T\le4)\le\frac{105}{256}<\frac49.
$$

Consequently, **the first remaining support configuration for $n=9,s=3,m=4$ has at least eight types and must contain a three-block partition.**

## 5. Why arbitrary balanced exchanges are insufficient

There is a further warning about extending pipage rounding.

On the $3\times3$ grid, take the three row packages $R_i$, the three column packages $C_j$, and the main diagonal $D$. Assign probabilities

$$
(\mu(R_1),\mu(R_2),\mu(R_3);
\mu(C_1),\mu(C_2),\mu(C_3);
\mu(D))
=
\frac1{100}(40,1,50;2,2,2;3).
$$

Consider the six-package, marginal-preserving direction

$$
v=\sum_{i=1}^3\delta_{R_i}
-\sum_{j=1}^3\delta_{C_j}.
$$

An exact calculation gives

$$
\boxed{
\left.\frac{d^2}{dt^2}F_7(\mu+tv)\right|_{t=0}
=
-\frac{1642048779}{1250000000}<0.
}
$$

All seven package probabilities are positive, so this is an interior curvature calculation along a feasible direction.

Therefore the objective is **not universally convex along all marginal-preserving trades**. Our tensor-product theorem has a special factorization that cannot be discarded.

This is a useful diagnostic for a Zykov–pipage strategy: it must identify the right exchanges, not merely arbitrary circuits of the coupon–package incidence matrix.
