# From 37 classes to a rank obstruction

Let $K=\mathbb Q(x_0,\ldots,x_8)$, $J=\operatorname{Jac}(X)$ and $d=\operatorname{rank}J(K)$. As before, $X$ denotes the normalization of the generic plane curve for nine observations. Every result here uses the indicated results in the accompanying research manuscripts. In particular the upper bound also requires the chart and unit analysis of the earlier rank study, and the density conclusion uses a preprint theorem.

## 1. The upper bound

The exact count in [orbits.md](../arith/orbits.md) gives 34 closed points above the labelled centres. On each of the 28 lines $U_i=U_j$ divide out the linear factors of those centres to their plane multiplicities. For 13 and 46 divide out two additional copies of the respective linear factor at 134 and 346, using the contact of at least three proved in `depth/rat/SMOOTH.md` of the nine-term manuscript. The coefficient field is $K$. All remaining *linear* factors also contribute zero new closed points. Indeed unlabelled singularities are off these lines and each other smooth rational point on a line would be an additional $K$-point, excluded by `depth/rat/COUNT.md`. An extra contact at a labelled point accounts only for a point already counted. All new closed points are smooth, and each consumes a factor of degree at least two.

The program `refine.py` applies the argument of [DIAGONALS.md](DIAGONALS.md) to nine test rows over the field of 100003 elements. The old bound there used six. On the two specified lines we delete two unit parts of the sorted partition before computing possible coarsenings. The code checks these parts are present. Full restriction degree and unit leading coefficients ensure the reduced lists refine the arithmetic list, as explained in that earlier note. Count the maximum number of nonsingleton parts of a common coarsening. Counting with multiplicities is conservative.

| Upper bound per line | Lines with this bound | Contribution |
|---:|---|---:|
| 1 | 02, 03, 04, 05, 06, 07, 14, 17, 24, 27, 35, 36, 37, 47, 57 | 15 |
| 2 | 01, 12, 13, 15, 16, 23, 26, 34, 45, 46, 56, 67 | 24 |
| 4 | 25 | 4 |

Hence $m\le34+43=77$. With the notation of [BOUNDARY.md](BOUNDARY.md) and [UNITS.md](UNITS.md), restriction to the open smooth chart leaves a Picard group of rank zero, the nine observed-root divisors give nine more generators, and there are at most $k\le8$ lower-root and $a\le16$ exceptional orbit points on the distinct-increment locus outside the first roots. The unit relation counts give
$$
 d\le9+m+k+a-36-\max(0,k-1)-\max(0,a-8)-1\le m-19\le58.
$$
Combining this with [RESIDUES.md](RESIDUES.md) gives $37\le d\le58$. The lower and upper arguments are logically separate. None of the bounds on $d$ is an upper bound on the rank of an individual specialization.

## 2. One supplied chain

Use the rational ten-dimensional regular generating space $T$ and the family over its nine observations. The function field $\mathbb Q(T)$ is $K(X)$, with the supplied generic point $P$. Choose a rational labelled boundary point $O$. Then $[P-O]$ is independent of the group $J(K)$ modulo torsion. Otherwise $[m][P-O]$ would be constant for some nonzero integer $m$. But the corresponding map on $X$ is the Abel embedding followed by a finite multiplication, and is nonconstant.

Shrink $T$ to a smooth open carrying the pulled-back abelian scheme. Over its function field the Mordell–Weil group is finitely generated. By Néron specialization, summarized in [Colliot-Thélène, Hilbert’s irreducibility theorem and jumps in the rank, p. 6](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/jumps_hilbert5march21.pdf#page=6), the exceptional rational parameters for injectivity are thin. Thus off a thin set in $T(\mathbb Q)$ the specialized rank is at least $d+1\ge38$. Using just the 37 explicit classes and the supplied point suffices for the numerical lower bound.

## 3. A second rational chain

Use [Dogra, arXiv:2206.04304v2, Theorem 1(1)](https://arxiv.org/pdf/2206.04304v2#page=3) on integral base points at any one sufficiently large good prime. Take the full generic group of sections up to finite index. We may work over the raw observation base without a projective quotient, with $s\le10$ even counting the arithmetic dimension. Write $g=321$, $r=d+1$, $n=2$. The required inequality is
$$
 2(319-d)>10+320-d,
$$
which holds for $d\le58$. For the numerical lower bound alone the rank-37 subgroup constructed above works with $r=38$, so that calculation does not require the upper bound. Use the canonical Abel map in Dogra’s formulation. A change to $[P-O]$ translates the scaled class by an old section, and the numerical conclusion about the total Jacobian rank in any event follows directly from the canonical map. The same theorem with $n=0$, $r=d-1$ covers deficient rank of the old group on the integral good locus if needed.

The pairs with marked rank at most $d+1$ are not Zariski dense on this good locus. A vanishing relation over the local field on rational points descends by expanding its finitely many coefficients in a basis of their rational span. As in `depth/section/IDENTIFICATION.md` of the nine-term paper, a proper closed restriction of the off-diagonal pair space projects to a thin subset of the rational generating space. Indeed that space of pairs has dimension eleven. A proper subvariety dominating $T$ has dimension ten and is generically finite over $T$. Degree one would give a second regular point over $K(X)$, excluded by the section and rigidity results. Bad charts are handled after shrinking by the same proper-restriction argument. The resulting thin set can depend on the prime.

For integral generating parameters of absolute value at most $B$, a fixed thin set has proportion $O(B^{-1/2}\log(2B))$ by [Cohen’s theorem in Serre, Theorem 3.4.4](https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf#page=44). The same holds for primitive common-denominator and separately reduced rational boxes as explained in [GOOD_REDUCTION.md](GOOD_REDUCTION.md). Choose one principal open in the generating coordinates mapping into the good model over $\mathbb Z[1/N]$. For each sufficiently large fixed prime $p$ failure to reduce into this open has limiting upper proportion $O(1/p)$ by a polynomial zero count. Its implied constant is independent of $p$. First pass to the limit superior in $B$ at that fixed prime, then let $p$ grow. No uniform estimate for the varying thin sets is used.

Consequently outside a density-zero set of generating tuples, **if** a distinct rational regular explanation exists, the specialized Jacobian has rank at least $d+2\ge39$. This assertion is relative to the arithmetic and geometric inputs cited above. It does not show that the ambiguous subset itself has density zero or that it is thin. Nor does rank 39 imply that a second regular point exists.

A sufficient further estimate would show that the proportion of generating tuples with specialized rank at least $d+2$ tends to zero. Replacing $d+2$ by 39 in that estimate would be much stronger than necessary and could be impossible if $d\ge38$.
