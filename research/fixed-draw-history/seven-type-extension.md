# Fixed-draw comparison for the seven-type construction

November 2026 research draft.

## 1. The new theorem

Write
$$
F_t(\mu)=\Pr_\mu(S_1\cup\cdots\cup S_t=[3s]),
\qquad
C_3(t)=1-3(2/3)^t+3(1/3)^t .
$$

**Theorem.** Let $\mu$ be supported on at most seven distinct subsets of $[3s]$, each of size at most $s$. Then, for every $t\ge3$,
$$
\boxed{F_t(\mu)\le C_3(t).}
$$
Equality holds if and only if $\mu$ is uniform on three disjoint $s$-element packages.

Our earlier sparse-support result covered at most six types when $n=3s$; the argument below extends that cutoff to seven for arbitrary $s$. The six-coupon theorem supplies the essential comparison step.  

The more general projection principle is useful independently of this support bound.

## 2. Six witnesses transfer the six-coupon theorem to arbitrary $s$

Assign each original coupon $c$ a nonnegative integer multiplicity $r_c$. Suppose
$$
\boxed{
\sum_{c=1}^{3s}r_c=6,
\qquad
\sum_{c\in A}r_c\le2
\quad\text{for every supported package }A.
}
\tag{W}
$$

Think of these as six labeled witness coupons. Repetition is allowed: selecting one original coupon twice creates two witness labels that are always collected together.

Each original draw then produces a package of at most two witness labels. Moreover,
$$
\{\text{all original coupons collected}\}
\subseteq
\{\text{all six witness labels collected}\}.
$$
Applying the six-coupon theorem gives
$$
\boxed{F_t(\mu)\le C_3(t).}
$$

Thus:

> **Six-witness projection theorem.** Every package law satisfying (W) obeys the fixed-draw three-block comparison, regardless of $s$, its support size, or its coupon marginals.

The independent-triple argument is a special case: take three coupons that never occur together in a package and give each multiplicity two.

The new seven-type theorem follows because **seven package types always admit such witnesses unless there is a private coupon**, which is already handled by the compulsory-package reduction.

### Equality under projection

The projection also preserves the desired rigidity.

Suppose equality holds at some $t\ge3$. The projected law must be uniform on three disjoint witness pairs. Divide the original package types into the three corresponding classes.

Every choice of one original package from each class must cover the original universe. Otherwise, drawing those three packages—and repeating them to obtain $t$ draws—would complete the witness collection but not the original collection, giving strict inequality.

Three packages of size at most $s$ can cover $3s$ coupons only by forming a partition. Fixing packages in two classes therefore determines the package in the third class uniquely. Consequently, each class contains just one distinct original package, and its probability is $1/3$.

## 3. Convert the problem into a fractional matching

Let the supported packages be
$$
P_1,\ldots,P_m,\qquad m\le7.
$$

For each coupon $c$, define its **incidence set**
$$
E_c=\{j:c\in P_j\}\subseteq[m].
$$
This reverses the original incidence structure: package types become vertices, and coupons become hyperedges.

Assume temporarily that there is no private coupon. Then
$$
|E_c|\ge2.
$$

Give every coupon hyperedge weight $1/s$, combining weights when several coupons have the same incidence set. These weights satisfy
$$
\sum_E\lambda_E=3,
\qquad
\sum_{E\ni j}\lambda_E
=\frac{|P_j|}{s}\le1.
\tag{1}
$$
Thus the incidence hypergraph has a fractional matching of weight three.

Condition (W) asks for a half-integral version of this certificate: six hyperedges, counted with repetition, with no vertex belonging to more than two.

The decisive combinatorial statement is the following.

### Seven-vertex rounding lemma

**Lemma.** Let $\mathcal H$ be a hypergraph on at most seven vertices, with every edge having size at least two. Suppose it has nonnegative weights satisfying
$$
\sum_{E\in\mathcal H}\lambda_E=3,
\qquad
\sum_{E\ni v}\lambda_E\le1.
$$
Then there exist six edges $E_1,\ldots,E_6$, with repetition allowed, such that
$$
\boxed{
\sum_{\ell=1}^6\mathbf1_{\{v\in E_\ell\}}\le2
\quad\text{for every vertex }v.
}
\tag{2}
$$

Here is a proof.

### First reduction: three disjoint edges finish the argument

If $\mathcal H$ contains three pairwise disjoint edges, take each twice.

Hence assume that $\mathcal H$ has no matching of size three. Add isolated vertices if necessary so that there are seven vertices.

Let $G$ be the ordinary graph formed by the two-element edges of $\mathcal H$.

### Case A: $G$ has an isolated vertex

Let that vertex be $v$.

Every hyperedge contains at least two vertices outside $v$: this is automatic for an edge of size at least three, and a two-element edge cannot contain $v$.

Therefore
$$
6
=2\sum_E\lambda_E
\le\sum_E\lambda_E|E\setminus\{v\}|
\le6.
$$
Equality throughout implies that every positively weighted edge contains exactly two vertices outside $v$, and each of the other six vertices has load one.

Delete $v$ from those positively weighted edges. The result is a fractional perfect matching on a graph with six vertices. Mark an edge when its original hyperedge contained $v$. The total marked weight in the given fractional perfect matching is at most one.

Now minimize marked weight over the graph’s fractional perfect-matching polytope and choose an extreme minimizer. Such an extreme point is half-integral: its positive components are isolated edges of weight one and odd cycles whose edges have weight $1/2$.

For completeness, this follows directly from the degree equations. A degree-one vertex forces an isolated weight-one edge. In the remaining support, every degree is at least two; extremality rules out more edges than independent vertex equations, leaving odd cycles, with all weights $1/2$.

Double the extreme-point weights. This selects six original hyperedges. Every vertex other than $v$ has load two, while $v$ has load at most two because the marked weight is at most one. This proves (2).

### Case B: $G$ has no isolated vertices and has a vertex cover of size two

Let the cover be $\{x,y\}$, and write $L$ for the other five vertices.

Let $\alpha$ be the total weight on two-element hyperedges and $\beta$ the total weight on larger hyperedges. Then
$$
\alpha+\beta=3.
$$
Counting all vertex loads gives
$$
2\alpha+3\beta\le7,
$$
so $\beta\le1$ and $\alpha\ge2$.

Every two-element edge meets $\{x,y\}$, whose total capacity is two. Thus $\alpha\le2$. Consequently,
$$
\boxed{\alpha=2,\qquad\beta=1.}
$$

Equality forces every positively weighted two-element edge to join a center $x$ or $y$ to a leaf in $L$, and every positively weighted larger edge to be a three-element subset of $L$. All seven vertex capacities are saturated.

Consider such a triple $T\subset L$, and its complementary leaf pair
$$
Q=L\setminus T.
$$
If the two leaves of $Q$ could be matched separately to $x$ and $y$, those two graph edges together with $T$ would be three disjoint hyperedges. This is excluded.

Since $G$ has no isolated vertices, every leaf is adjacent to at least one center. Hence $Q$ must consist either of two leaves adjacent only to $x$, or of two leaves adjacent only to $y$.

Both kinds must occur among the positively weighted triples. Indeed, the load equations say that the weighted degree of a leaf in the center–leaf edges equals its total weight in the complementary pairs $Q$. If all complementary pairs lay among leaves adjacent only to one center, the other center could not have load one.

Choose triples with complementary pairs
$$
Q_x=\{a,b\},\qquad Q_y=\{c,d\}.
$$
The four leaves are distinct. Select the six hyperedges
$$
\boxed{
\{x,a\},\ \{x,b\},\ \{y,c\},\ \{y,d\},\
L\setminus\{a,b\},\ L\setminus\{c,d\}.
}
$$
Every vertex belongs to exactly two of them.

### Case C: $G$ has no isolated vertices and no two-vertex cover

We need a small graph lemma.

**Graph lemma.** A graph on seven vertices with no isolated vertices, matching number at most two, and vertex-cover number at least three consists of a triangle and a disjoint three-leaf star, with possible additional edges from the star’s center to the triangle.

Here is the structural argument. Such a graph must contain a triangle. Otherwise an odd cycle would have length five or seven. A seven-cycle already has a three-edge matching; a five-cycle together with any edge incident to either remaining nonisolated vertex also yields one. The graph would therefore be bipartite, and König’s theorem would give a two-vertex cover.

Fix a triangle. If the four outside vertices contain an edge, they cannot contain two disjoint edges. Nor can one of them be isolated in the outside graph: its required attachment to the triangle, the opposite triangle edge, and an outside edge would form a three-edge matching. The outside graph is therefore a three-leaf star. A leaf–triangle edge would again give a three-edge matching, so only the center can attach to the triangle.

If the outside graph is empty, apply König’s theorem to the bipartite graph of triangle–outside edges. A cover by two triangle vertices would cover the entire graph. The remaining possibility has one triangle vertex and one outside vertex covering these edges; rotating to the triangle formed by that outside vertex and the other two triangle vertices produces the same triangle-and-star configuration.

Now label the star center $x$, its leaves $a,b,c$, and the triangle vertices $u,v,w$.

If $\{a,b,c\}$ is a hyperedge, choose
$$
\boxed{
\{x,a\},\ \{x,b\},\
\{u,v\},\ \{u,w\},\ \{v,w\},\
\{a,b,c\}.
}
$$
These six edges have maximum vertex load two.

It remains to show that the leaf triple must be present. Suppose it is absent. Assign vertex weights
$$
y_x=\frac56,\qquad
y_a=y_b=y_c=\frac16,\qquad
y_u=y_v=y_w=\frac12.
$$
Their total is
$$
\sum_z y_z=\frac{17}{6}<3.
\tag{3}
$$

Every hyperedge has total vertex weight at least one:

An edge containing a graph edge does, since all graph edges have weight at least one. An edge containing no graph edge is an independent set in $G$. A hyperedge consisting of two leaves and one triangle vertex is impossible: it would be disjoint from the remaining star edge and the opposite triangle edge. With the leaf triple absent, the only remaining possibility is all three leaves together with one triangle vertex, whose weight is exactly one.

Thus $y$ is a fractional vertex cover. But then
$$
3
=\sum_E\lambda_E
\le\sum_E\lambda_E\sum_{z\in E}y_z
\le\sum_z y_z
=\frac{17}{6},
$$
a contradiction.

This completes the seven-vertex rounding lemma.

## 4. Completing the seven-type coupon theorem

Return to the original package law.

If there is no private coupon, the weights in (1) meet the rounding lemma’s hypotheses. Its six selected incidence hyperedges give exactly the witness multiplicities in (W). The six-coupon projection therefore proves the result.

If a private coupon exists, its package is compulsory. After enlarging packages to size $s$, remove its coupons from all other packages and pad those residual packages within the remaining $2s$-coupon universe. Conditioning on the number of compulsory-package draws then invokes Fang–Chang’s half-universe fixed-draw theorem. 

Writing $a$ for the compulsory-package probability, the resulting bound is the ordinary three-category completion probability with probabilities
$$
\left(a,\frac{1-a}{2},\frac{1-a}{2}\right),
$$
which is maximized at $a=1/3$. This is precisely the private-package reduction already recorded in our balanced-law note. 

The equality argument from Section 2, together with the private-package rigidity argument, leaves only the uniform three-block partition. Enlarging undersized packages cannot create another equality case: a three-package sequence completing the enlarged partition would otherwise fail to complete the original collection.

Thus the theorem holds for every $s$, every $t\ge3$, and every law with at most seven package types.

## 5. Why this does not immediately settle arbitrary support

The original incidence weights $\lambda_E=1/s$ always give a fractional matching of weight three. It would therefore be sufficient to round every such certificate to the six-witness certificate.

**That rounding statement is false once eight package types are allowed.**

Here is an explicit example on nine coupons, with three coupons per package:
$$
\begin{array}{c|c}
j&P_j\\ \hline
1&\{1,3,4\}\\
2&\{1,3,8\}\\
3&\{1,4,7\}\\
4&\{2,5,6\}\\
5&\{2,6,9\}\\
6&\{3,7,8\}\\
7&\{4,8,9\}\\
8&\{5,7,9\}.
\end{array}
\tag{4}
$$

Every coupon occurs in at least two packages.

### There is no six-witness projection

The package probabilities
$$
p^*=\frac19(1,1,1,2,1,1,1,1)
\tag{5}
$$
give every coupon marginal $1/3$.

Suppose integer witness multiplicities $r_1,\ldots,r_9$ satisfied
$$
\sum_c r_c=6,\qquad
\sum_{c\in P_j}r_c\le2.
$$
Average these eight inequalities with the strictly positive probabilities in (5). Their left side becomes
$$
\sum_c r_c\Pr_{p^*}(c\in P)=\frac13\sum_c r_c=2.
$$
Therefore **every package inequality must be an equality**.

The package equations imply
$$
r_4=r_8,\qquad r_3=r_7,\qquad r_5=r_9,
$$
and then
$$
2r_3+r_4=2,\qquad
2r_4+r_5=2,\qquad
r_3+2r_5=2.
$$
These force
$$
r_3=r_4=r_5=\frac23,
$$
contradicting integrality.

So the six-witness projection is impossible. In fact, exact enumeration shows that the maximum number of integer witness labels with package load at most two is **five**.

### There is also no fixed-support marginal-preserving direction

Let $M$ be the $8\times9$ package–coupon incidence matrix of (4). It has row rank eight: deleting the column for coupon $6$ gives an $8\times8$ matrix with determinant $9$.

A probability perturbation $v\in\mathbb R^8$ preserves every coupon marginal precisely when
$$
M^{\mathsf T}v=0.
$$
Hence
$$
\boxed{v=0.}
$$

This is a concrete obstruction to extending the earlier marginal-preserving deformation literally: **within this support, every marginal fiber is a single point.** A useful deformation must change some marginals or introduce additional package types.

This is not a counterexample to Chang–Fang. The balanced law (5) is covered by our balanced $n=3s$ theorem. That theorem already proves the comparison for arbitrary support when all coupon marginals are $1/3$.
