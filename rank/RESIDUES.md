# Infinitesimal residues and 37 independent rational classes

**Research result subject to review.** Write $K=\mathbb Q(x_0,\dots,x_8)$ and $X$ for the genus-321 smooth complete curve over $K$ constructed from a generic row of nine observations in *Gonality, Rigidity and Rational Points for Ordered Difference Chains*. We use the geometric results of that manuscript. That source is in the individual repository ZIP inside `background/`. We work in characteristic zero, using reduction only for a nonzero matrix minor.

## 1. Statement and inputs

Write $F(u,v)=0$ for the affine plane model in the first-axis chart $q(z)=u+2vz+z^2$. Use the map $u:X\to\mathbb P^1$, with pole divisor $H$ of degree 56. This is a hyperplane section. The projection is unramified at infinity. It has 750 simple ramification points on the smooth affine plane locus, with reduced sum $R_0$, and two more on the cusp branches above 147 and 036. These facts use the discriminant and genus computations in `depth/audit/AUDIT.md` and `focus/sections/SECTIONS_OVER_SINGULARITIES.md` of the nine-term paper.

Let $M$ consist of the 70 geometric points over the 28 labelled centres and all 36 branches at the 18 other nodes constructed by the two fifth-root limits of `focus/collision/NODES.md`. These 106 marks are distinct and disjoint from $R_0$ and $H$.

**Proposition.** In $\operatorname{Pic}(X_{\bar K})$ the 108 divisors
$$
  H,\quad R_0,\quad P\quad(P\in M)
$$
are linearly independent over the integers, also modulo torsion. In particular, the generic Jacobian has rank at least 37 over $K$.

The proof first bounds relations over $\bar K$, without assuming any Galois action on the coefficients of such a relation. It then descends particular sums.

## 2. A necessary linear system

Suppose that a nonzero rational function $f$ has a divisor in the indicated span. Extend each $\delta=\partial/\partial x_i$ to the algebraic closure of the coefficient field, and extend to the curve function field by $\delta u=0$. The extensions are unique by separability. In a formal coordinate $t$ with $u=a+t^e$ write $f=t^n g(t)$ with $g(0)\ne0$. Applying the derivation to series coefficients and using $\delta t=-\delta a/(e t^{e-1})$ gives
$$
 \frac{\delta f}{f}
  =\frac{\delta_{t}g}{g}
  -\frac{\delta a}{e}\left(\frac n{t^e}+\frac{g'/g}{t^{e-1}}\right).
$$
Here $\delta_t$ fixes $t$. The extension on Laurent series agrees on the function field with the unique extension fixing $u$. For every regular differential $\omega=w(t)dt$, apply the residue theorem to $(\delta f/f)\omega$. Omitting a common minus sign, the contributions are

* $\delta a\,n(\omega/du)(P)$ at an unramified point,
* $\delta a\,(n w'(0)+\ell_P w(0))/2$ at a simple ramification point, where $\ell_P=g'(0)/g(0)$.

At the unramified poles of $u$ use $1/u$ instead. The corresponding target value is fixed and zero, so the coefficient of $H$ gives no column. At every other unmarked unramified point the residue vanishes. At a simple ramification point, $\ell_P$ is one unknown shared across all nine derivations and all regular differentials. Allow all 752 such unknowns to be arbitrary. This relaxation is valid for proving independence.

The other unknowns are 106 mark coefficients and one common coefficient at the 750 points of $R_0$. The two cusp marks contribute both a coefficient and a free unknown. There are $9\cdot321=2889$ equations in $752+106+1=859$ unknowns. No degree equation has yet been used. Changing the sign of a square-root parameter changes a free column by a nonzero factor and preserves the coefficient column.

## 3. Computing the columns

Use degree-53 adjoints $G$ for the canonical differentials $\omega=G\,du/F_v$. The interpolation and node conditions in `period/adj.py` use 1,164 conditions on 1,485 monomials. They have full row rank in the constraint map by the test and the geometric lifting argument in `focus/sections/ADJOINTS.md`. Every formula in this section for a fixed coefficient is multiplied by the velocity $\delta a$ of its target coordinate.

**Ordinary and smooth marks.** At a point $(a,b)$ of multiplicity $m$ define $F_j(z)$ as the coefficient of $s^j$ in $F(a+s,b+sz)$, with $G_j$ defined in the same way. Write $f_m=F_m$. For a simple slope $z$ the coefficient is $G_{m-1}(z)/f_m'(z)$. This follows from the leading terms of $G$ and $F_v$. Velocities of labelled centres are obtained by differentiating their two linear coincidence equations. Reversal is included explicitly.

**Tacnodes.** At the double slope $z$ of a tacnode the second slope $l$ is a root of
$$
 Q(l)=F_4(z)+F_3'(z)l+f_2''(z)l^2/2.
$$
The two roots are simple. The additional adjoint condition is $G_1(z)=0$. Substituting $v=b+sz+s^2l+\cdots$ gives the coefficient $(G_2(z)+lG_1'(z))/Q'(l)$.

**Cusp branches.** Here $m=3$ and $z$ is the double slope. Write $s=t^2$ and $v=b+t^2(z+A t+B t^2+\cdots)$. Substitution gives
$$
 f_3'' A^2=-2F_4,\qquad f_3''B=-F_4'-f_3'''A^2/6
$$
at $z$. Since $w=2tG/F_v$, a free column can be scaled to $G_2(z)$, while the coefficient of the mark is
$$
 w'(0)/2=G_2'(z)/f_3''(z)-G_2(z)f_3'''(z)/(3 f_3''(z)^2).
$$
The transverse smooth branch above the same point is handled as a simple slope.

**Other simple ramification.** At a point of $R_0$, $F_uF_{vv}\ne0$. Put $u=a+t^2$, $v=b+A t+O(t^2)$. Then $A^2=-2F_u/F_{vv}$. Expanding $2tG/F_v$ gives a free column proportional to $G(P)$ and coefficient $G_v(P)/F_{vv}(P)+c_P G(P)$ for $w'(0)/2$. The scalar $c_P$ does not depend on $G$ or the observation direction. Absorb the second summand in the free column at $P$. Summing the remaining column contributions over these 750 points gives the column of $R_0$.

Their target velocities follow by differentiating $F=0$ at $F_v=0$. The program avoids differentiating a polynomial gcd. It uses one maximal minor vanishing on $F$ with nonzero $u$ derivative on this algebra, checked by a unit gcd. At rank 14 in size 15 its derivative is a common nonzero scalar times the contraction of the matrix derivative with its two kernel vectors. The ratio of contractions computes $-F_{x_i}/F_u$. The matrix entries come from the universal quartic identities, so the marked factor vanishes identically before specialization.

**Fifth-root nodes.** The earlier simultaneous lift gives two sets of nine nodes. At each node the third row of differences $z$ (the output of the second operation) has pattern $(a,b,a,a,a,a,c)$ with $a,b,c$ distinct, or the reversed pattern. These patterns are evaluated as limits on the normalization. At the two branches of each node the limits agree. The other 1,038 unlabelled nodes have pairwise distinct $z$ entries on both branches, and the labelled centres are already distinguished by their first-row repetitions. The coordinates of the successive rows are rational functions over $K$ on $X$ with well-defined projective values on each branch. Thus the two orientation sets are separately Galois-stable. Each defines a degree-18 divisor $D_+$ or $D_-$ over $K$. This conclusion uses the exhaustion of the node list in the prior paper, not irreducibility of a numerical degree-nine factor.

In `fifth.py` solve the four differences $z_i-z_0=0$ for $i=2,3,4,5$ in the first two pairs of coefficients, reversing the order of the seven values when appropriate. The four-by-four derivative is invertible at every point. Cramer's rule gives $\delta u$ since $u=1/B_1$. For each node the slope polynomial is $az^2+bz+c$ in local notation, with $a=F_{vv}/2$, $b=F_{uv}$, $c=F_{uu}/2$. The coefficient at either slope is $(G_u+zG_v)/(2az+b)$. Its trace and slope-weighted trace over the two slopes are $G_v/a$ and $G_u/a-bG_v/a^2$. This is an invertible change of columns because the slopes are distinct.

## 4. Rank certificate and transfer

The computation uses the prime 100003 and the row
$$
 (66347,46495,50915,68802,87177,56834,93690,47655,71545).
$$
The slope and cusp data are used only as specified in the previous sections. For a finite separable algebra with monic defining polynomial $M$ of degree $n$, replace individual columns over a splitting field by traces weighted by $1,u,\dots,u^{n-1}$. The Vandermonde change is invertible. For any polynomial $W$ the trace is the coefficient of $u^{n-1}$ in $W M'\bmod M$ by Lagrange interpolation. The Hankel matrices in the code implement this identity. For the ramification algebra the change applies to free columns, while the $R_0$ column uses an unweighted trace.

Running `python -B marks.py` gives the following exact ranks. The first two entries are diagnostics on initial row blocks.

| Observation derivatives used | Equations | Columns | Modular rank |
|---:|---:|---:|---:|
| 3 | 963 | 859 | 841 |
| 5 | 1605 | 859 | 856 |
| 9 | 2889 | 859 | 859 |

Removing the individual fifth-root columns and keeping only the two sums gives rank 825 on 825 columns. The proof uses full column rank, without subtracting the rank of a possibly degenerating submatrix.

For clarity about the transfer, split the residue algebras in a finite extension and pass to the unramified characteristic-zero lift completed also in the nine independent observation perturbations. The previous node and cusp arguments give simultaneous lifts of the marked data there, after finite scalar extension where necessary. The simple critical values lift separately by the full discriminant profile. Their coordinates are recovered by the simple critical equations. The adjoint conditions and the independent kernel basis lift by unit pivots, with the same dimension in characteristic zero. The tangent roots are separated either at the first blowup, at the second blowup for a tacnode, or by the cusp formulas above. The remaining inversions, including $F_{vv}$ on the critical algebra and the fifth-root Jacobians, are units at the test. Thus the whole matrix, after invertible column operations and harmless scaling, is the reduction of a matrix over a local lift. Enforcing rank 859 in reduction forces rank 859 over the generic field. The perturbations embed the field of independent observations. This is a witness of nonvanishing before reducing any hypothetical integer relation.

Consequently all mark coefficients and the common coefficient on $R_0$ vanish. Only a multiple of $H$ is left, and degree zero kills it. Multiplying a torsion relation by its order proves independence modulo torsion as well.

## 5. Descent

By `../arith/orbits.md` the 70 labelled points have 34 arithmetic orbits, with reduced orbit sums $B_i$. For any divisor $D$ of the list
$$
 B_1,\dots,B_{34},\quad R_0,\quad D_+,\quad D_-
$$
take $[56D-(\deg D)H]$. All 37 are rational degree-zero classes. A relation modulo torsion after clearing denominators would violate the preceding independence by disjointness of the supports. The sum $R_0$ can also be replaced, after the appropriate degree correction, by a canonical divisor using Riemann–Hurwitz.

## Sources

- K. Conrad, [Separability II](https://kconrad.math.uconn.edu/blurbs/galoistheory/separable2.pdf), Theorem B.8, extension of derivations.
- E. Looijenga, [Algebraic Geometry I](https://webspace.science.uu.nl/~looij101/AG2018.pdf), Theorem 4.4.2, residue theorem.
- The enclosed nine-term project and `period/NOTES.md` provide the geometric and finite-algebra inputs. This argument uses the branch calculations from the earlier period computation. The scalar-endomorphism conclusion there is unnecessary for this lower bound.
