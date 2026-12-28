# Extending the constants at the labelled centres

Let $K=\mathbb Q(x_0,\ldots,x_8)$ and $K_c=\overline{\mathbb Q}(x_0,\ldots,x_8)$. The 34 arithmetic closed points in `arith/orbits.md` become **36** over $K_c$. All splitting at these centres already occurs over $K(\sqrt5)$. Only the two tacnodes change the count.

## A test with two specializations at one prime

Consider a monic irreducible polynomial over $K$. Let $E/\mathbb Q$ be a finite Galois extension over which all its monic factors irreducible over $K_c$ are defined. Such an extension exists because the factors involve only finitely many algebraic constants. These factors have equal degrees by transitivity. Fix one prime of $E$ over $p$ and one automorphism $\sigma$ of $E$ inducing the $p$-power map on the residue field. Its permutation of the factors is independent of the observation row.

For completeness, choose an algebraic integer whose residue generates the multiplicative group at the chosen prime and whose residues are zero at the other primes above $p$, using the Chinese remainder theorem. The $p$-th power of its nonzero residue is a root of its reduced minimal polynomial. Since that polynomial splits into the reductions of the conjugates, some Galois automorphism takes our integer to a conjugate with this residue. It preserves the chosen prime, since reduction at every other one gives zero, and acts there by the required power map.

At any row over $\mathbb F_p$ giving a full-degree squarefree reduction with regular monic coefficients, the individual factors reduce with their degrees unchanged. Indeed their coefficients are integral over the local ring at the test point after extending constants. That ring is integrally closed, being a localization of a polynomial ring over the ring of integers of $E$. The reduced factors are pairwise coprime by squarefreeness. Thus Frobenius permutes their disjoint sets of roots by the permutation induced by $\sigma$. This also works for a projection chart of a homogeneous polynomial provided the chart has full degree in the test.

If one such reduction is irreducible, Frobenius is transitive on all roots and therefore on these sets. If another such reduction at the **same prime** has a linear factor, its fixed root belongs to a set fixed by Frobenius. A transitive cyclic permutation with a fixed element acts on just one element. Hence the polynomial remains irreducible over $K_c$.

## Application

The earlier checks in `arith/verify_orbits.py` and the additional ones in `check_constants.py` use $p=100003$. Write $R$ for the reference row starting with 66347, and $R_1,R_2$ for the two additional rows beginning with 7412 and 31190 respectively. Entries below are degrees of irreducible factors of the indicated arithmetic orbit polynomial after reduction.

| Centre | Irreducible reduction | Reduction with a fixed root |
| --- | --- | --- |
| 012 | $R_1$ → 3 | $R$ → 1, 1, 1 |
| 123 | $R_1$ → 4 | $R$ → 1, 3 |
| 234 | $R_1$ → 7 | $R$ → 1, 1, 5 |
| 135, residual orbit | $R_1$ → 5 | $R$ → 1, 2, 2 |
| 136 | $R_2$ → 3 | $R_1$ → 1, 1, 1 |

At 135 remove one linear factor for the known rational direction. It persists by monicity, and all roots remain distinct. The chart and monic specialization argument for the tangent polynomials is in `arith/orbits.md`. Thus all five arithmetic orbit polynomials stay irreducible. Reversal transfers the result to the five reflected centres. All remaining centres other than the tacnodes have only rational branches, as established in the nine-term study.

At 035 the arcs in `focus/othertriples/TRIPLES.md` of the nine-term study are defined over $K(\zeta_5)$ by the invertible implicit equations and their initial data. They exhaust the two branches. The automorphism $\zeta_5\mapsto\zeta_5^2$ exchanges the branches, as proved there by comparing the two quadratic coefficients on the arcs. The extension $K(\zeta_5)/K$ is cyclic of degree four because the observations are algebraically independent. Its unique quadratic subfield is $K(\zeta_5+\zeta_5^{-1})=K(\sqrt5)$, by the equation $T^2+T-1=0$. Both branches therefore have exactly this field of definition. The reflected tacnode at 247 gives the same conclusion.

Each of the two degree-two points is replaced by two degree-one points. This gives 36 labelled closed points of which 26 are rational over $K_c$, and the same counts over $K(\sqrt5)$. The result also identifies the two additional independent marked sums in the residue calculation, which already separates all individual branches.
