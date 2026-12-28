# Closed points on the equality lines

Throughout, K is the purely transcendental field of the nine observations over the rationals. We use the preceding nine-term study bundled in background/nine-term-rigidity-v1.0.0.zip. References to depth/ and focus/ below refer to the earlier nine-term project in that archive. The script diagonals.py needs only the period/ directory (run python -B diagonals.py period here) with the earlier determinant routines.

**Claim.** At most 94 closed points of the smooth complete generic curve lie over the union of the 28 lines on which two of the eight polarized values agree. Each of those lines meets the curve away from all other such lines and all nine observed-root lines. This count concerns arithmetic closed points, with residue fields allowed to have degree greater than one.

## 1. Labelled points

The 28 labelled centres on multiple equality lines are listed in depth/rat/COUNT.md, using depth/section/centres.py and depth/rat/SMOOTH.md. Twelve are smooth. Above the singular centres use the following bounds, and the same table in reversed order of indices.

| Label | Plane multiplicity | Rational branches | Upper bound on closed points |
|---|---:|---:|---:|
| 012 | 3 | 0 | 1 |
| 123 | 4 | 0 | 2 |
| 234 | 7 | 0 | 3 |
| 135 | 6 | 1 | 3 |
| 136 | 3 | 0 | 1 |
| 147 | 3 | 2 | 2 |
| 035 | 2 | 0 | 1 |
| 124 | 2 | 2 | 2 |

The branch counts are inputs from the earlier study. Each geometric branch consumes at least one unit of plane multiplicity. Each nonrational closed point consumes at least two geometric branches in characteristic zero. Thus the last column is bounded by the third column plus half the remaining multiplicity, rounded down. In total the labelled contribution is at most 12 + 2·15 = 42. No other singularities occur on these lines. In the preceding simultaneous lift, all 1056 other nodes, including the 18 from order five, have distinct polarized entries. See focus/collision/verify_nodes.py, function data, in particular the pairwise gcd tests after deleting the two labelled ordinary nodes. Distinctness of the transformed entries implies distinctness of the original entries.

## 2. Specialization and divisibility

Restrict the degree-56 plane equation to each equality line. The code works at six explicit rows modulo 100003. These include the earlier check row and five chosen additional rows. No probability of successful specialization is used. The old computation of the plane equation is needed here because degrees alone would not identify an arbitrary specialized factor.

Specifically, by depth/audit/AUDIT.md the homogeneous primitive equation of the lower hypersurface in the eight entries divides the indicated determinant expressions after removing the square of the middle equality factor. These are polynomial divisibilities over the integers by the primitive polynomial lemma. Substituting the first-axis forms preserves divisibility. The determinants have the stated upper degree by homogeneity. The routine verify_sections.compute checks full total degree of every determinant used, and checks exact division. The row denominators are units. Therefore the lower equation survives with full degree 56. Its reduction is, up to a unit, the computed gcd of degree 56. Each equality line can be solved for the second coordinate and the resulting univariate polynomial has full degree 56 in every case, as explicitly checked.

For every centre on the line divide out the corresponding linear factor to the plane multiplicity. This is legitimate before specialization by the definition of multiplicity. The script checks each centre, its exact support among the equality lines, distinctness there and divisibility after specialization. Excess contact, if any, only enlarges the remaining upper bound.

Make the residual polynomial monic. Work at the localization of the integer polynomial ring of observation variables at the prime specified by the characteristic and the chosen row. All denominators just used are units there. This ring is integrally closed. Every monic irreducible factor over its fraction field has coefficients in that ring, since they are integral and belong to the fraction field. Consequently every modular factor-degree list, with multiplicity, refines the generic list. No assumption of unramified reduction is necessary.

## 3. Intersecting the partition constraints

Reversing the observation row reverses and negates its polarized entries. The lower variety is invariant under this operation by reversal of an invertible orbit and the projective change of the lower input. Thus the induced field isomorphism identifies the generic degree lists on the two reflected lines, including the removed multiplicities. For each line the script takes both sets of tests. The routine coarsen enumerates every partition obtained by inserting each next degree either as a new part or by adding it to an existing part. The routine possible checks whether the other lists refine such a partition by placing the largest outstanding part in every sufficiently large slot in turn. The maximum length of a simultaneous coarsening bounds the number of irreducible factors with multiplicity. Every remaining noncentre closed point consumes at least one factor. The resulting sum is 52. Together with the 42 in Section 1 this gives 94. The witness partitions in diagonals.log are possible coarsenings. They are not asserted to be the actual generic factorizations.

## 4. Independent relations

On the first test row the code repeatedly strips gcds with the product of the other 27 equality lines and the nine root lines. A positive degree remains on every tested line. If the support in characteristic zero were contained in this product, the monic residual would divide the 56th power of the product. Monic division over the same local ring would preserve the divisibility after reduction, contrary to the check. This gives a fresh point on each of the 28 lines. The nine root lines have mutually disjoint nonempty sections by the earlier degree-56 root computation.

Divide all but one of the 37 linear forms by a fixed root form. In a relation among their principal divisors on the complete normalization, take valuations at the fresh points to kill all 28 equality coefficients. The other eight coefficients then vanish at the corresponding root sections. Hence the 36 divisors are independent over the rationals. They are supported on the omitted points of the chart in BOUNDARY.md.
