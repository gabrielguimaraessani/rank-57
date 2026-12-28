# Two exact ranks from independent bounds

This note is a computer-assisted proof proposal conditional on the geometric inputs listed in the README. Set $K=\mathbb Q(x_0,\ldots,x_8)$, $K_c=\overline{\mathbb Q}(x_0,\ldots,x_8)$. Let $X/K$ be the smooth complete genus-321 explanation curve of the nine-term study, $J$ its Jacobian and $H$ the degree-56 pole fibre of its first plane coordinate $u$. The field $K_c$ only enlarges the constants. It leaves the observations algebraically independent.

## 1. The arithmetic upper bound

Start with the chart of `rank/BOUNDARY.md`, the 36 relations of `rank/DIAGONALS.md` and the refinement of `rank/UNITS.md`. The 70 geometric marks above the 28 labelled centres give 34 closed points by `arith/orbits.md`. The nine test rows with reversal and the two contact corrections of `rank/BOUNDS.md` give at most 43 additional closed points on the coincidence lines. In the previous estimate, line 25 consumed four. By `SPLITS.md` that line contributes only three. The root of the quintic is counted once on the normalization, even though the intersection has multiplicity two. Hence the total $m$ satisfies $m\le 76$, and
$$
 \operatorname{rank}J(K)\le m-19\le57.
$$
The sharper spanning statement is in `GENERATORS.md`. This proof is independent of the lower bound.

## 2. Construction of an arithmetic basis after tensoring with the rationals

For each divisor $D$ below take $[56D-(\deg D)H]$. The following selection gives 57 classes. The degree correction used here need not be primitive.

| Group | Divisors | Number |
| --- | --- | ---: |
| Labelled | Reduced sums for each of the orbits in `arith/orbits.md` | 34 |
| Exceptional orbits | Cuts 4 and 5, order 3 class 2, order 4 classes 0,1,2, order 6 class 0, and the two order-5 sums | 9 |
| Consecutive equalities | The seven projective-pole sums | 7 |
| Other equalities | Quadratics on 13 and 46, septics on 15 and 26, degree 14 on 16, quintic and quartic on 25 | 7 |

The exceptional orbits are proved in `THREE.md` and `rank/RESIDUES.md`. The latter uses `focus/collision/NODES.md` in the prior manuscript. The seven pole divisors are in `POLES.md`. For the others see `CUT13.md`, `SPLITS.md` and `FIVE.md`. All incidences are defined before specialization. Degree calculations, unit tests and implicit lifting justify their full reductions. In particular the new smooth sums use only $F_v\ne0$. Where we use the order-five nodes, we separate the two local branches on the normalization.

### Residue certificate

Use the necessary relations for the logarithmic derivatives of a putative principal divisor, proved in `rank/RESIDUES.md`. In that note omit the coefficient of the smooth critical sum for the main test. Leave the 752 local nuisance variables entirely free. Include an individual coefficient for each of the 70 geometric marks. Each newly selected smooth sum contributes one column whose entries for derivation $i$ and adjoint $G$ are
$$
  \operatorname{Tr}\big((\partial_i u)G(u,v)/F_v(u,v)\big).
$$
The derivation here tracks the motion of the marked coordinate. It is obtained by implicit differentiation of the respective systems. The residue calculation itself differentiates the rational function at fixed projection coordinate. These are two different operations. For an order-five sum use the unweighted traces of the two-branch contributions over its nine nodes, as specified in the preceding study.

The trace columns are just sums over a splitting field, computed by Lagrange interpolation. In the smooth sums the Jacobians are invertible, the divisors reduce with distinct points and their supports are exhausted. The matrix thus lifts using exactly the étale observation perturbations and adjoint pivots in the preceding residue calculation. The common scaling of the implicit plane form has no effect on rank. In the 2,889 equations obtained from 321 forms and nine derivations the following tests run at prime 100003.

| Test | Column count | Rank |
|---|---:|---:|
| 752 free + 70 marks + 2 order-five sums + 21 other sums | 845 | 845 |
| Replace the two sums by all 36 branch columns | 879 | 879 |
| Separate the two septics on line 16 as well | 880 | 880 |

For an audit of the indices, the earlier matrix has columns 0–749 for the smooth free terms and 750–821 for the 70 marks and the two cusp free terms in their loop order. Column 822 is the omitted critical sum. Columns 823–831 and 832–840 give the powers of $u$ in the traces of the two groups of nodes. The final 18 columns use the slope-weighted traces. Thus indices 823 and 832 are the two orbit sums. `certificate.py` checks the ordered list of the remaining columns. A second test of size 845 uses the smooth critical sum, all eleven three-label sums and a different subset of the diagonals.

Only the nonzero minors are transferred to characteristic zero. After this transfer, all coefficients of a principal relation vanish except possibly that of $H$. Degree kills that coefficient. Any torsion relation would become principal after multiplication, so the same proof gives independence modulo torsion. Independence of individual marks implies independence of the disjoint orbit sums. The upper bound in §1 now proves rank 57, and forces the upper count for every line to be attained.

## 3. All algebraic constants

By `CONSTANTS.md` the upper bound over $K_c$ is 62. All five gains are already defined over $K_5=K(\sqrt5)$.

1. Each tacnode orbit splits in two. See `LABELS.md`.
2. At each of the two order-five orientations the 18 branches separate into two groups of nine. The limits of the orbit parameter $\lambda+\lambda^{-1}$ are the two roots of $T^2+T-1$, and each node has exactly one branch of each kind. More explicitly, the normalized tangent directions in `focus/collision/NODES.md` use $1/(2+\zeta+\zeta^{-1})$. The orientation and that parameter are rationally defined on the orbit graph. Taking the reduced sum for each parameter gives two degree-nine divisors over $K_5$ per orientation. The 879-column test already separates all 36 branches.
3. The line 16 divisor splits into the two degree-seven divisors of `FIVE.md`. In the finite algebra of its 14 points, let $\phi$ be the first cross ratio. Besides the unweighted trace use the trace weighted by $\phi$. These columns are the sum and the $\phi$-weighted sum of the two septic columns. Their transformation determinant is the difference of the roots of $T^2-T-1$, nonzero modulo 100003. The open conditions and the invertible three-variable Jacobian in `period5.py` persist in a simultaneous lift. The explicit norm identity and degree test in `check_five.py` exhaust the two septics. In the auxiliary gcd calculation the quartic in $t$ has nonzero leading coefficient on every residual point, checked by `finding`. Thus the complement cannot acquire a solution at infinity.

The last test uses all geometric marks and all individual order-five branches, as well as the two sums on 16. Full rank 880 yields 62 independent degree-corrected classes over $K_5$. Together with the upper bound this proves rank 62 over both $K_5$ and $K_c$. For each number field $k$ in the chosen algebraic closure the rank over $k(x_0,\ldots,x_8)$ is 62 if $\sqrt5\in k$ and 57 otherwise. Indeed the 62-dimensional vector space has a basis defined over the quadratic extension. The nonidentity automorphism interchanges the five indicated pairs, and the remaining classes are fixed. Taking invariants gives the claim.

## 4. Scope

These bounds concern divisor classes. Neither rational points nor particular numerical Jacobian ranks are counted by the integer 57. For an integral generating set use the separate unit elimination, which uses a different choice of omitted divisors. For the effect of generic points, constant quadratic twists, and arithmetic specialization see `MARKS.md`.
