# An integral basis and the action on constants

Write $K=\mathbb Q(x_0,\ldots,x_8)$, $K_c=\overline{\mathbb Q}(x_0,\ldots,x_8)$, $E=K(\sqrt 5)$ and $J=\operatorname{Jac}(X)$. We use the lower bounds 57 and 62 over $K$ and $K_c$ from the residue tests, and the upper-bound geometry and point counts proved in the accompanying notes. The integral argument below uses **a different choice of cuts** from the rank calculation. It requires no inference about the index of a lattice from modular linear independence.

## 1. Integral localization

The regular chart in `rank/BOUNDARY.md` has trivial Picard group, integrally. To see this, fix the representative of the first field by $q(x_0)=1$, so
$$
 q(w)=1+a(w-x_0)+b(w-x_0)^2.
$$
Next normalize the second field by $r(U_0)=1$, giving $r(w)=1+c(w-U_0)+d(w-U_0)^2$. The two normalizations are regular on that chart. The first two orbit labels $z_0,z_1$ are finite. Consequently the denominator of the advancing projectivity $M$ at $z_0$ is nonzero, and we may write it uniquely in the form
$$
 M(z)=\frac{e+f(z-z_0)}{1+g(z-z_0)}.
$$
Thus $(x_0,a,b,U_0,c,d,z_0,e,f,g)$ give an open subset of affine ten-space. The inverse formulas are the triangular updates in the boundary calculation. They are regular on the stated open and recover the same choices of representatives. In particular the possible factor of two from using only the determinant of $M$ in a projective chart is unnecessary.

The affine polynomial ring is factorial. Every divisor of the open is the restriction of a divisor on the ambient affine space by taking closures, so the Picard group vanishes. The generic-fibre restriction on divisors is also surjective by closure, since the local rings at horizontal prime divisors are unchanged by localization at the observation field. Therefore all omitted closed points generate $\operatorname{Pic}(X)$ integrally. The same argument works over the algebraically closed constants, where the generic curve is still defined over the rational function field $K_c$.

## 2. The line and root coefficients

Each observed-root divisor has class $H$, the pullback of a line, with coefficient one at its single closed point. On each of the 28 coincidence lines omit one fresh closed point with coefficient one. More precisely, retain the seven pole divisors, the quadratics on 13 and 46, the septics on 15 and 26, the norm on 16, and the quartic and quintic on 25. These are 14 retained closed points over $K$. On the single-point lines omit the only fresh point. On each multiple-point line omit the complementary fresh point, in particular the degree-40 point on line 25. The residual restrictions are squarefree away from the labelled centres and the doubled quintic by the tests in `geometric.py` and the lift in `CONSTANTS.md`. Thus each omitted coefficient really is one. No division by the contact multiplicity two of the quintic occurs. Over $K_c$ keep both components of the norm on 16, giving 15 retained points. In each case the line divisor relation expresses the omitted point integrally in terms of the others and $H$.

At a surviving lower-root point $D_i$ from `GENERATORS.md`, the order $b_i$ is **one**. On the simple-axis chart choose the field, one seed per nonroot block, the input $U_i$ itself, and orbit coordinates other than the one or two incident outputs. The incident outputs may be chosen as part of a three-label parametrization since all seven labels there are distinct. Solve the nonincident updates from the seeds and then impose the incident equations. At the root each incident ratio is independent to first order of the neighbouring nonroot, so the derivative in the incident-output variables is an identity matrix up to sign. As in the smoothness argument of `rank/BOUNDARY.md`, this gives local parameters leaving the marked input and field free. In any local field-coefficient chart the derivative of $r(U_i)$ in that input is $r'(U_i)\ne0$. Hence its zero is simple in the total space and remains so upon localization to the generic curve. The coefficient does not depend on a local rescaling by a unit.

Consequently the seven ratios of lower-field evaluations identify the individual classes $[D_i]$ modulo the retained line and centre classes, integrally. As before let $L$ be this common class, using zero for an absent point.

## 3. Integral orbit elimination

Use the first eight unit columns of `GENERATORS.md` in the order
$$
 01,12,23,34,45,56,02,13.
$$
Choose rows
$$
 (2,0),(2,1),(3,0),L,\mathrm{cut}_1,\mathrm{cut}_2,\mathrm{cut}_5,(3,1).
$$
The determinant is **+1**, checked by `python -B integral.py`. The valuation formulas and the sign of the row $L$ are those in `GENERATORS.md`. Thus the relations eliminate the eight indicated classes over the integers, including when an absent class is set to zero. Retain
$$
 \mathrm{cut}_3,\ \mathrm{cut}_4,\ (3,2),\ (4,0),\ (4,1),\ (4,2),\ (5,0),\ (5,1),\ (6,0).
$$
Over $K_c$ each order-five entry is replaced by its two conjugate components. These components do not enter the chosen minor.

## 4. Independence and torsion

The resulting lists of integral Picard generators have sizes
$$
 \begin{array}{c|rrrr|r}
 &H&\text{labelled}&\text{fresh retained}&\text{orbit retained}&\text{total}\\ \hline
 K&1&34&14&9&58\\
 K_c&1&36&15&11&63 .
 \end{array}
$$
Choose one of the twelve rational smooth labelled points $O$ defined over $K$. The point splits the degree map and identifies its kernel with the rational points of $J$. Thus the ranks of the two Picard groups are at least 58 and 63 respectively. Each list gives a surjection from the free abelian group on that list onto the corresponding Picard group. The kernel has rank zero and is a subgroup of a free abelian group, so it vanishes. In particular no retained class can be absent, both lists are integral bases, and both groups are torsion-free.

For each generator $D$ other than $O$ take $[D-\deg(D)O]$. This is a unimodular change of the full basis, followed by deleting the degree-one generator. It gives
$$
 J(K)\simeq\mathbb Z^{57},\qquad J(K_c)\simeq\mathbb Z^{62}.
$$
The residue tests used different generators corrected by $H$ and serve only for the lower bounds in this proof.

## 5. Constant extensions and twists

The 62-element basis is stable as a set under the constant Galois action. Exactly five pairs are exchanged by the nontrivial automorphism of $E/K$.

* The two tacnodes each contribute one pair by `LABELS.md`.
* The norm on line 16 contributes one pair by `FIVE.md` and `CONSTANTS.md`.
* Each of the two order-five exceptional classes contributes one pair. The distinguished orbit coordinate is $\lambda+\lambda^{-1}$ for a primitive fifth root, with equation $T^2+T-1=0$. The two irreducible orbit strata per orientation over $E$ are exchanged by conjugation and exhaust the two branches above each node, by the earlier orbit and node calculations.

All other 52 basis elements are fixed. By definition the components of each split point, and hence all the basis elements, are defined over $E$. This proves $J(E)=J(K_c)$ and gives an integral permutation module consisting of 52 trivial summands and five copies of $\mathbb Z[\operatorname{Gal}(E/K)]$.

If $(e_i,e'_i)$ are the five exchanged pairs, the five differences $e_i-e'_i$ are an integral basis for the anti-invariants. Indeed an anti-invariant has zero coefficients at every fixed basis element and opposite integral coefficients on each pair. The invariants likewise have a basis consisting of the singletons and the five sums. The sum of the invariant and anti-invariant subgroups has index $2^5$ in the full group, since each pair contributes determinant two.

For any algebraic constant extension $F\subseteq\overline{\mathbb Q}$ the group over $F(x_0,\ldots,x_8)$ has rank 62 if $\sqrt5\in F$, and rank 57 otherwise, by Galois descent. Similarly for a nonsquare $a\in\mathbb Q^\times$ let $J^{(a)}$ be the quadratic twist by the inversion automorphism. By the defining descent condition its $K$-points correspond to the anti-invariants over $K(\sqrt a)$. Hence this group is free of rank five for the square class of 5, and trivial for every other nonsquare rational square class. These statements concern function fields with independent observations. They do not assert torsion-freeness or the same ranks at individual numerical rows.
