# Which closed points split after extending constants?

Write $K=\mathbb Q(x_0,\ldots,x_8)$ and $K_c=\overline{\mathbb Q}(x_0,\ldots,x_8)$. Use the arithmetic rank proof first. Equality in the arithmetic dimension bound forces equality in the point count on each line. Otherwise the upper bound would be at most 56. The earlier plane count, proved over algebraically closed constants in `depth/rat/COUNT.md`, excludes **any** new degree-one point on a line away from the labelled centres over $K_c$. First observed roots stay irreducible by the same source.

## Arithmetic inventories

Subtract the centre multiplicities from each line. On 13 and 46 take out the known two extra linear factors as well. On 14 and 15 and their reverses an extra rational contact may be counted in the residual list. We test both possible profiles. All newly selected factors lie away from the centres. The first test has squarefree reductions after the stated removals, except for the double quintic treated separately. The earlier specialization argument in `rank/DIAGONALS.md` and `geometric.py` gives the following degrees of **new** closed points. Reversal is implicit. The label 16 is fixed by reversal.

| Lines | Degrees of new points on each indicated line |
| --- | --- |
| 01, 12, 23, 34 | (25,28), (25,21), (16,27), (12,28) respectively |
| 02, 03, 04, 05, 06, 07 | 52, 51, 55, 54, 53, 56 respectively |
| 13, 14 | (2,37), then 43 or 44 |
| 15, 16 | (7,41 or 42), then (14,36) |
| 24, 25 | 37, then (4,5,40) |

For example, on 01 the possible coarsenings before imposing the pole divisor are (26,27), (25,28) and (53). A degree-25 sub-divisor away from the centres selects (25,28). On 34 the possibility (1,39) is incompatible with the degree-12 pole divisor. The same reasoning uses degree 2 on line 13, degree 7 on 15 and degree 14 on 16. The list of all coarsenings used is checked in the script. The line 25 argument is separate in `SPLITS.md`. The three distinct factors have squarefree product.

## Block test at one prime

A monic irreducible arithmetic factor of degree $d$ splits into factors of a common degree $b$ after extending the constants. As explained in `LABELS.md`, at a single fixed prime of a finite Galois constant extension, one lift of Frobenius permutes these factors in a way independent of the test row. For every full degree squarefree test its cycles on the factors must be compatible with the cycles on the individual roots. The latter cycle sizes are exactly the finite-field factor degrees.

Suppose a cycle on the factors has length $k$. The corresponding cycles on roots have lengths divisible by $k$ and sum to $kb$. Conversely, for the combinatorial test these conditions suffice to arrange those root cycles over $k$ blocks of size $b$, by using residues of the cycle indices modulo $k$. The test only needs necessity. The function `blocks` takes the largest remaining root cycle, tries every possible $k$ and every sublist that can share its block cycle, then recurses. The union over admissible assignments of the factors of a line to its two arithmetic points enlarges the possibilities conservatively. Intersect the possible block-cycle lists over the nine rows at 100003 and their reversals. Reversal is defined over the rational constants, so it commutes with the fixed Frobenius action. Squarefreeness is checked afresh in every test.

The code excludes every proper divisor $1<b<d$ except $b=7$ on the degree-14 part of line 16. The case $b=1$ has already been excluded by the plane count. The two conjugate septics in `FIVE.md` realize the one surviving possibility and are disjoint by squarefreeness. Their field is $K(\sqrt5)$. Thus the 42 new points become 43. The 34 labelled points become 36 by `LABELS.md`, so the count over the extended constants is 79.

## Upper bound after extending constants

Apply `rank/BOUNDARY.md` over algebraically closed constants. The same product charts, dimensions and invertible-update arguments hold. The older count of 18 exceptional orbit strata now applies without pairing the order-five conjugates. The eleven orbit units have valuation rank eight even on the full list, as checked in `rank/verify_units.py`. With $k\le8$ possible lower roots, $a\le18$ exceptional orbits and $m=79$ closed points on the equality lines, the bound becomes
$$
 9+m+k+a-36-\max(0,k-1)-\max(0,a-10)-1\le m-17=62.
$$
The final subtraction is the rank of degree. The arithmetic proof used $a\le16$ and subtracted $\max(0,a-8)$ instead. Neither argument subtracts any relation inferred from numerical rank deficiency.
