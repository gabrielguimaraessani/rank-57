# Seven divisors at consecutive equalities

Use indices 0 to 7. Put $q(w)=u+2vw+w^2$ and $U_i=(u+(x_i+x_{i+1})v+x_ix_{i+1})/(x_{i+1}-x_i)$. Let $F$ be the plane equation of degree 56. Work away from the other equalities and from the first roots. Choose the second field $r(w)=1+2kw+lw^2$ and write
$$
 h_j=1+k(U_j+U_{j+1})+lU_jU_{j+1},\quad d_j=U_{j+1}-U_j,\quad z_j=[h_j:d_j].
$$

On $d_i=0$ impose $r(U_j)\ne0$ for every $j$, all seven $z_j$ distinct and a common invertible projectivity advancing the labels. The value $z_i$ is infinity. Such a row belongs to the closed lower hypersurface. Indeed for $d_j\ne0$ the lower transition has nonzero determinant by the identity in `rank/BOUNDARY.md`. At infinity the update is the identity and remains regular, as seen by using $1/z_i$ in the fractional linear update. Perturb the orbit and reconstruct from the fixed initial input. A general such perturbation in the full parameter chart lies in the ordinary orbit locus, so taking the limit proves membership. The first reconstruction uses the same argument on its invertible open.

## Equations and completeness

Write $D_{ab}=h_ad_b-h_bd_a$. For $j=3,4,5$ use the equations
$$
 D_{02}D_{1j}D_{1,j+1}D_{23}
 -D_{0j}D_{12}D_{13}D_{2,j+1}=0 .
$$
These equations state that the unique projectivity sending $z_0,z_1,z_2$ to $z_1,z_2,z_3$ also gives the three remaining transitions. The four equations include $d_i=0$.

| Index of the pole | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---:| ---:| ---:| ---:| ---:| ---:| ---:|
| Degree after removing labelled centres | 53 | 46 | 43 | 40 | 43 | 46 | 53 |
| Selected degree | 25 | 25 | 16 | 12 | 16 | 25 | 25 |
| Remaining degree | 28 | 21 | 27 | 28 | 27 | 21 | 28 |

The program `common.diag` restricts $F$ on each line, using $u$ as coordinate. Full degree holds. Removing every intersection with another equality line removes exactly the known centre multiplicities. This last test is important for excluding hidden contributions. The remaining polynomial has good monic reduction and simple roots. Thus after lifting the centres and clearing them to their known multiplicities, all remaining roots lift uniquely. They are disjoint from the first roots.

To select them, `pole.py` uses the universal bracket identities in `rank/period/verify_plane.py`. These follow directly by substituting a common projectivity of the powers $1,\lambda,\ldots,\lambda^6$ and extend to the closure. In the identity place $[1:0]$ at position $i$ and use the homogeneous three-coefficient field at every other position. Each product has the same multiplicity of each label. Its degree in the field coefficients therefore drops by the number of occurrences of $i$. Multiply by all monomials needed to reach total degree four. In the resulting 15 columns, any solution gives the nonzero vector of its degree-four monomials. Full column rank excludes a solution, even a projective one.

At every factor outside the selected list the matrix has rank 15. At every selected factor the kernel is one-dimensional and yields $k,l$ by the ratios for the first powers. The program checks the full equations, the open conditions, the invertibility of $F_v$ and the four-variable Jacobian in $(u,v,k,l)$. Thus each selected point lifts into the pole locus with independent perturbations of the observations. A missed point cannot specialize to the complement because the rank-15 tests there persist, and the remaining plane roots have already been exhausted. Equivalently, the selected roots are exactly the roots admitting a regular pole solution over the algebraic closure of the generic field. This makes their reduced sum a divisor over $K$. This reasoning needs no irreducibility assumption about the selected factor.

## Velocities

For each of the nine derivations, `jets.py` differentiates the four equations using the product and quotient rules in the finite algebra. The substitution $x_j\mapsto x_j+\epsilon$ with $\epsilon^2=0$ gives the inhomogeneous column. Cramer's rule gives the velocity of $u$. The final column is the trace of $\dot u G/F_v$ over the selected roots for each adjoint $G$. The same rule applies to two-equation line systems in `motion.py` and to the three-equation system in `period5.py`. On line 25 the motion of the quintic uses its own reduced equation. Differentiating the squared plane restriction would lose this information.
