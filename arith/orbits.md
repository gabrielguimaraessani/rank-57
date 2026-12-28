# Arithmetic orbits of the labelled branches

Let $K=\mathbb Q(x_0,\ldots,x_8)$ with independent observations. Write $X$ for the smooth projective normalization of the first-axis plane curve of degree 56. The marked set here consists of **all** normalization points over the 28 labelled centres of *Nine-term rigidity*. Other intersections of the 28 equality lines with the plane curve are excluded from this count. We use the local types, the rational branch at 135 and the splitting statements for 147, 035 and 124 from that study, especially `focus/sections/SECTIONS_OVER_SINGULARITIES.md`.

**Claim.** The 70 geometric marks form exactly 34 orbits under $\operatorname{Gal}(\bar K/K)$. In particular they give 34 closed points of $X$ over $K$, of which 22 have degree one.

## 1. Branch spectra

Each of the 12 smooth centres gives one rational point. The remaining 16 centres come in pairs under reversal. Each row below gives the orbit sizes above **one** centre. The reflected centre has the same list.

| Label | Reflected | Local type | Orbit sizes |
|---|---|---|---|
| 012 | 567 | Ordinary triple | 3 |
| 123 | 456 | Ordinary quadruple | 4 |
| 234 | 345 | Ordinary sevenfold | 7 |
| 135 | 246 | Ordinary sixfold | 1, 5 |
| 136 | 146 | Ordinary triple | 3 |
| 147 | 036 | Cusp and transverse smooth branch | 1, 1 |
| 035 | 247 | Tacnode | 2 |
| 124 | 356 | Ordinary node | 1, 1 |

The first five rows require the factorization check below. The two branches at 147 are distinguished by their multiplicities. The tacnodal branches at 035 are exchanged under the action on primitive fifth roots described in the earlier study. At 124 the earlier rational arc defines one rational direction, forcing the other to be rational as well. Reversal acts on the base field by $x_i\mapsto x_{8-i}$, transporting the curve and reversing the polarized labels up to simultaneous sign. This identifies the two factorization problems, even though it need not fix a specialized observation row.

## 2. Factorization on the ordinary branches

At an ordinary point of multiplicity $m$ the first blowup separates the $m$ branches. Its intersection with the strict transform is the reduced scheme of tangent directions. The residue degrees of this scheme are therefore exactly the desired orbit sizes.

Run `python -B verify_orbits.py` with the adjacent `../rank/period/` directory available. The test uses Python and python-flint. It takes the first two additional rows from the earlier branch test at the prime 100003. It factors the degree-$m$ tangent form in the affine direction chart with second coordinate one, checking full degree and squarefreeness. In order of the first four labels of the table the first test gives the degree lists

$$
 (3),\quad (4),\quad (7),\quad (1,5).
$$

The second test gives $(3)$ at 136. The actual rows and centres appear in `orbits.log`.

To justify the transfer, work over the localization of $\mathbb Z[x_0,\ldots,x_8]$ at the maximal ideal of each test. The observation differences and the determinants solving for the centres are units. The primitive lower-row equation divides the determinant expressions used in `verify_sections.compute` after removal of the specified middle equality square, by the determinant argument of the earlier study. The gcd of the tested expressions has total degree 56, and the determinants attain their required degrees. To see that the generic equation is represented correctly in this calculation, take its plane equation over $K$ in primitive form over the local UFD. By Gauss's lemma it divides the cleared expressions there. At least one expression retains its full degree in reduction, so every factor of that expression, in particular the primitive plane equation, retains its degree. The degree-56 gcd therefore agrees with the reduced plane equation up to a nonzero factor in the residue field. The tangent cone has its established multiplicity at the generic centre and that same order at the test. The chart leading coefficient is a unit.

After making the tangent polynomial monic, all its monic factors over $K$ have coefficients in the local ring by integral closedness. Their degrees persist under reduction. Thus the modular lists refine the arithmetic lists. Each singleton list above forces irreducibility over $K$. At 135 the earlier rational branch forces a linear factor. The remaining degree-five factor is irreducible by the test. Rational constants matter throughout this computation.

## 3. Counting and the rank consequence

The eight rows have 29 geometric branches, 11 closed points and five rational points per half. Accounting for reflection and the smooth centres gives

$$
 12+2\cdot29=70,\qquad 12+2\cdot11=34,\qquad 12+2\cdot5=22.
$$

For each orbit let $B_i$ be its reduced sum of geometric points and $e_i=\deg B_i$. Suppose the companion infinitesimal test has established that the 70 points together with the unramified fibre $H$ over $u=\infty$ have no nontrivial principal relation between these 71 divisors. Then the 34 classes

$$
 [56 B_i-e_iH]\in\operatorname{Jac}(X)(K)
$$

are linearly independent modulo torsion. Indeed a rational relation would give, after clearing denominators and killing torsion, a principal divisor having coefficient $56n_i$ on each mark in the $i$th orbit. The asserted independence forces every $n_i$ to vanish. This yields rank at least 34 separately from any upper bound. If one had tested only degree-zero relations among the 70 marks without allowing the extra fibre, the corresponding lower bound would be 33.

If the stronger certificate also includes the reduced sum $R_0$ of the 750 smooth affine ramification points, the same calculation supplies a 35th independent class $[56 R_0-750H]$. This class may equivalently be replaced by $[56K_X-640H]$. Indeed, for the degree-56 projection the two remaining ramification points $C_1,C_2$ are the labelled cusp branches. Riemann–Hurwitz gives $K_X\sim R_0+C_1+C_2-2H$. Both cusp branches are individually rational, so the difference of the two proposed 35th classes is the sum of the two corresponding classes already in the list.
