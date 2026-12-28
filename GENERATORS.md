# A prescribed spanning list for the generic Picard group

Work over $K=\mathbb Q(x_0,\ldots,x_8)$ and write $X$ for the smooth complete generic curve. All spanning statements are in $\operatorname{Pic}(X)\otimes\mathbb Q$. We use the open chart, boundary exhaustion and local orders in the supporting notes `rank/BOUNDARY.md` and `rank/UNITS.md`, the line tests in `rank/DIAGONALS.md`, and the orbit count in `arith/orbits.md`. The following refinement of the rank bound specifies **which** classes can be removed. This makes it possible to test the others for independence using explicit coordinates.

## Generators

Let $H$ be the hyperplane class of the first-axis model, pulled back to $X$. The following list spans.

1. $H$ and the reduced sums over the 34 arithmetic orbits above labelled centres.
2. On each of the 28 lines $U_i=U_j$, all remaining closed points except one. Any one of the fresh points on each line can be omitted.
3. Nine exceptional orbit points, with an absent point interpreted as zero. Their labels are
   $$
   \mathrm{cut}_4,\ \mathrm{cut}_5,\ (3,2),\ (4,0),\ (4,1),\ (4,2),\ (5,0),\ (5,1),\ (6,0).
   $$
   Here $(n,c)$ denotes order $n$ and exceptional residue class $c$ of indices, numbered from zero. Each order-five entry includes both conjugate limits.

If $m$ is the total number of closed points on the equality lines, this gives at most $1+34+(m-34-28)+9=m-18$ generators. The rank of the Jacobian is at most $m-19$ since $H$ has positive degree. The 28 fresh points used here are off the other equality lines and the observed-root lines. All multiple coincidences are among the labelled centres by the two-equality calculation of the nine-entry study.

## Proof

The chart used in `rank/UNITS.md` has Picard rank zero. Hence the omitted closed points span, by localization on the smooth complete curve. Every observed-root line has a single closed point with simple intersection, so its class is $H$. The divisor of each equality line is linearly equivalent to $H$ and has a positive coefficient at any chosen fresh point. This solves for that point in terms of the others with rational coefficients. Thus it remains to remove the lower-root points and seven of the exceptional orbit points.

Let $D_i$ be the distinct-$U$ lower-root point at $U_i$ away from the first roots, if present. There is at most one per position. Locally at $D_i$ only $r(U_i)$ vanishes among the eight evaluations. Write its positive order as $b_i$. All $z_j$ are finite and distinct there. They lie on the full four-dimensional orbit stratum, as established by the dimension argument in `rank/BOUNDARY.md`. All eight evaluations are nonzero at the exceptional points now under consideration. In the quotient by the known classes from items 1 and 2, the divisors of $r(U_i)/r(U_0)$ identify all the classes $b_i[D_i]$ with one class $L$, where an absent index contributes zero. In particular $L=0$ if any index is absent.

Consider the eleven units
$$
 h_{ij}=(z_j-z_i)q(x_0)/r(U_0),\qquad j-i\in\{1,2\}.
$$
Each contributes $-L$ from the lower roots. At a cut $d$ the valuation is $\max(d-j,i-d,0)$. At $(n,c)$ it is
$$
 \frac{\mathbf 1_{i\not\equiv c\bmod n}\mathbf 1_{j\not\equiv c\bmod n}
 (1+\mathbf 1_{n\mid j-i})}{1+\mathbf 1_{n=2}}.
$$
These orders are the local computations from `rank/UNITS.md`. Take rows $(2,0),(2,1),(3,0),L$ in that order, with columns $01,12,02,13$. The matrix is
$$
 \begin{pmatrix}
 0&0&0&1\\
 0&0&1&0\\
 0&1&0&0\\
 -1&-1&-1&-1
 \end{pmatrix}.
$$
Its determinant is $-1$. This already removes all lower roots and the three exceptional strata with more than three orbit labels, allowing the other thirteen orbit points as generators.

For the stated nine-point list take rows
$$
 (2,0),(2,1),(3,0),\mathrm{cut}_1,\mathrm{cut}_2,\mathrm{cut}_3,(3,1),L
$$
and columns $01,12,23,34,45,56,02,13$. The determinant is $2$, as verified by the attached `generate.py` using only integer arithmetic for the determinants. The corresponding eight principal relations solve for the eight indicated classes modulo the retained ones. This remains valid with any missing points set to zero. The proof gives spanning up to torsion and denominators. It makes no assertion on the index of the generated integral subgroup.

Running `python -B generate.py` also checks that the full matrix has rank eight and that 364 choices of four further orbit omissions work after removing $(2,0),(2,1),(3,0)$ and $L$. This flexibility allows different independent sets in the residue calculation.
