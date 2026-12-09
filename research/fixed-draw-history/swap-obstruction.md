# Swap inequalities and straight-line obstructions

November 2026 research draft.

## 1. An exact formulation of the Swap Lemma

The straight-line approach is worth pursuing. The proposed Swap Lemma is stronger than the fixed-draw Fang–Chang conjecture: it would simultaneously establish stochastic dominance, monotonicity along each segment, and a partition endpoint independent of $t$.

There is an especially useful inclusion–exclusion representation.

For $A\subseteq[n]$, define

$$
q_p(A)=\sum_{Q:Q\cap A=\varnothing}p_Q,
$$

and for a partition $S=\{B_1,B_2,B_3\}$, define

$$
q_S(A)=\frac13\#\{i:B_i\cap A=\varnothing\}.
$$

Let $a_{j,k}(S,p)$ be the probability of complete coverage after $j$ draws from $S$ and $k$ draws from $p$. Inclusion–exclusion gives

$$
a_{j,k}(S,p)=
\sum_{A\subseteq[n]}(-1)^{|A|}
q_S(A)^j q_p(A)^k.
$$

Consequently, the exact swap gap is

$$
\boxed{
G_S(j,k)=
\sum_{A\subseteq[n]}(-1)^{|A|}
q_S(A)^j q_p(A)^k
\bigl(q_S(A)-q_p(A)\bigr).
}
\tag{1}
$$

The conjecture becomes

$$
\boxed{
\forall p\quad\exists S\quad
G_S(j,k)\ge0
\quad\text{for every }j,k\ge0.
}
\tag{SL}
$$

Formula (1) eliminates simulation error and permits exact rational certificates. It also has a useful special feature: $q_S(A)$ takes only the four values $0,1/3,2/3,1$.

## 2. A necessary correction: the $j=0$ inequalities do not automatically imply the $j\ge1$ inequalities

I found an explicit counterexample to that proposed reduction.

Take $s=2$, $n=6$, and let $p$ be supported on the disjoint pairs

$$
p_{12}=\frac9{10},\qquad
p_{34}=p_{56}=\frac1{20}.
$$

Choose

$$
S=\{\{1,3\},\{2,4\},\{5,6\}\}.
$$

For this fixed $S$, one has

$$
\boxed{G_S(0,k)\ge0\quad\text{for every }k\ge0,}
$$

yet

$$
\boxed{G_S(1,1)=-\frac{17}{900}<0.}
$$

Indeed,

$$
a_{2,1}=\frac29\cdot\frac1{20}
=\frac1{90},
$$

whereas

$$
a_{1,2}=\frac23\cdot\frac9{10}\cdot\frac1{20}
=\frac3{100}.
$$

Thus $a_{2,1}-a_{1,2}=-17/900$.

The assertion about every $G_S(0,k)$ can also be established exactly. For $k\ge2$, put

$$
H_k(x,y)=(x+y)^k-x^k-y^k.
$$

Then

$$
G_S(0,k)
=\frac7{30}H_k(9/10,1/20)
-\frac9{10}H_k(1/20,1/20).
$$

The binomial expansion gives

$$
H_k(9/10,1/20)
\ge18H_k(1/20,1/20),
$$

so

$$
G_S(0,k)\ge
\frac{33}{10}H_k(1/20,1/20)>0.
$$

For $k=0,1$, the gap vanishes.

**Implication:** proving the entire $j=0$ family for a selected partition is not by itself sufficient. The additional partition draws impose genuinely different inequalities. This does not disprove the Swap Lemma: for the example above, choosing the original partition $\{12,34,56\}$ avoids the obstruction.

## 3. The stronger discovery: a counterexample to the straight-line foliation itself

A direct search produced something more decisive. **The proposed universal straight-line monotonicity is false, already for $n=6,s=2$.**

This is not merely a failure of the stronger Swap Lemma. There is a rational strategy $p$ for which **every partition has a negative initial derivative for at least one draw count**.

Consider the following distribution on pairs:

| Package $Q$ | $50p_Q$ |
|--------|--------|
| $12$ | 5 |
| $14$ | 5 |
| $16$ | 7 |
| $23$ | 7 |
| $26$ | 5 |
| $35$ | 9 |
| $45$ | 7 |
| $46$ | 5 |
| All other pairs | 0 |

These weights sum to 50.

For every perfect matching $S$, define

$$
F_t(\theta)=
\Pr_{(1-\theta)p+\theta S}(T\le t).
$$

Then

$$
F_t'(0)=tG_S(0,t-1).
$$

Here is an exact certificate covering all 15 perfect matchings. Each displayed negative integer $N$ satisfies

$$
G_S(0,t-1)=\frac{N}{3\cdot50^t}.
$$

| Partition $S$ | $t$ | $N$ |
|--------|--------|--------|
| $12,34,56$ | 3 | −6274 |
| $12,35,46$ | 3 | −274 |
| $12,36,45$ | 3 | −1374 |
| $13,24,56$ | 3 | −974 |
| $13,25,46$ | 3 | −6274 |
| $13,26,45$ | 3 | −1374 |
| $14,23,56$ | 3 | −1374 |
| $14,25,36$ | 3 | −6274 |
| $14,26,35$ | 3 | −274 |
| $15,23,46$ | 3 | −1374 |
| $15,24,36$ | 3 | −974 |
| $15,26,34$ | 3 | −6274 |
| $16,23,45$ | 6 | −1,159,920 |
| $16,24,35$ | 4 | −432 |
| $16,25,34$ | 3 | −9374 |

I verified the certificate independently in two ways: by inclusion–exclusion and by exact integer dynamic programming over the 64 possible unions of coupons.

The logical conclusion is unambiguous:

$$
\boxed{
\forall S\quad\exists t\in\{3,4,6\}
\quad F_t'(0)<0.
}
$$

Therefore no straight-line segment from this $p$ to any uniform partition law improves the entire distribution of $T$ monotonically.

Since the inequalities are strict, the counterexample also persists under sufficiently small perturbations of $p$. In particular, it is not an artifact of zero package probabilities.

**This does not disprove the fixed-draw Fang–Chang conjecture.** It disproves the proposed strengthening that every strategy admits a straight-line stochastic-dominance path to a partition.

## 4. A simpler counterexample lying inside the partition polytope

The counterexample can be strengthened further.

Define three uniform partition laws:

$$
\begin{aligned}
S_A&=\{12,35,46\},\\
S_B&=\{14,26,35\},\\
S_C&=\{16,23,45\}.
\end{aligned}
$$

Set

$$
\boxed{
p=\frac7{24}S_A+\frac7{24}S_B+\frac5{12}S_C.
}
$$

Thus $p$ is itself a convex combination of only three uniform partition laws. In particular, every coupon has one-draw inclusion probability exactly $1/3$.

Nevertheless, exact arithmetic shows:

- For 13 of the 15 partitions, $G_S(0,2)\le-5/15552$.
- For $S_C$, $G_{S_C}(0,5)=-36785/241864704$.
- For the remaining partition $S=\{16,24,35\}$, $G_S(0,4)=-16051/26873856$.

This proves the failure of straight-line monotonicity **even inside the convex hull of uniform partition strategies, with perfectly balanced coupon marginals**.

**Exact verification script**

Self-contained Python; integer arithmetic; checks all 15 partitions.
