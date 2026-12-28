# Consequences for twists and generic observations

Use $K=\mathbb Q(x_0,\ldots,x_8)$, $X$ and $J$ as in `RANK.md`. The constant-extension calculation and the point count use the earlier geometric inputs. The generic-point rank formula below additionally uses an endomorphism test. The final density argument has a further input from a preprint by Dogra.

## Constant twists

Write $\chi_5$ for the quadratic character of $\mathbb Q(\sqrt5)/\mathbb Q$. After tensoring with $\mathbb Q$, the action on $J(\overline{\mathbb Q}(x_0,\ldots,x_8))$ has representation
$$
 {\bf 1}^{\oplus 57}\oplus \chi_5^{\oplus5}.
$$
Indeed five independent pairs of basis vectors are exchanged by the conjugation in this quadratic field, and the other 52 are fixed. For a constant quadratic character $\chi$, the twist of $J$ by the sign involution has points corresponding under the twisting isomorphism to $P$ satisfying $\sigma P=\chi(\sigma)P$. Rationalizing commutes with this description since each element is defined over a finite extension and projectors are available over the rationals. Equivalently one can multiply any rationalized eigenvector by a common denominator and then annihilate the finitely many torsion discrepancies. This proves the rank table for twists by $a\in\mathbb Q^*$.

| Square class of $a$ | Rank over $K$ |
|---|---:|
| 1 | 57 |
| 5 | 5 |
| All other square classes | 0 |

This statement concerns only twists by rational constants. It follows directly from the sign descent convention, as in [Constructing Jacobians of rank 1, §2.3](https://doi.org/10.1515/crelle-2026-0061).

## The endomorphism test

Here are the details needed in addition to the rank calculation. They are included so no further manuscript is needed. The previous project gives the adjoint basis and the ramification profile of $u$. Freeze the two cuspidal values by subtracting an affine vector field $\ell_i$ interpolating their two velocities. This coordinate change on the target leaves the curve unchanged. At a remaining branch point with $u=b+t^2$, the two lifts of a derivation fixing respectively $u$ and $t$ differ, up to sign, by $(\dot b-\ell_i(b))\partial_t/(2t)$. Pairing this Čech class against a product of two regular differentials gives the residue of their product divided by $du$ times that velocity. At a smooth critical point $v$ is a parameter and $\omega_G=-G\,dv/F_u$. Since $du/dv=-F_v/F_u$, the resulting symmetric matrix up to one common sign is
$$
 M_i(G,H)=\sum_P\frac{(\dot b_i(P)-\ell_i(b(P)))G(P)H(P)}{F_u(P)F_{vv}(P)}.
$$
This is the infinitesimal period calculation in [the Rauch formulas, §3.1](https://arxiv.org/pdf/0909.0543). The finite algebra and lift are the same ones used in `rank/RESIDUES.md`. In `rank/period/vari.py`, $M_0$ is invertible. Set $R=M_0^{-1}M_1$ and $S=M_0^{-1}M_2$. For the first coordinate vector $e$, put $C(v)=(v,Rv,\dots,R^{320}v)$. The ranks of $C(e)$ and $SC(e)-C(Se)$ are 321 and 320. These ranks are maximal since the latter matrix has zero first column. Thus both conclusions hold generically. By cyclicity every operator commuting with $R$ is a polynomial in $R$ of degree at most 320, and commutation with $S$ on $e$ forces a constant polynomial.

Every geometric endomorphism descends to a finite extension and spreads after shrinking to a finite étale cover. Pullback preserves the Hodge filtration and commutes with the Gauss–Manin connection. On the two graded pieces its actions $A,B$ therefore satisfy $B M_i=M_i A$, using the Abel map to identify first cohomology. See [André, §1.4](https://journals.sns.it/index.php/annaliscienze/article/download/573/559/791). It follows that $A$ commutes with $R,S$ and both actions are the same scalar. After embedding the field of definition in the complex numbers, the Hodge decomposition is preserved, so this is the actual scalar action on cohomology. It preserves the integral lattice and is faithful on endomorphisms, as can be seen on the complex torus. Hence the geometric endomorphism ring is $\mathbb Z$.

## Generic ordered marks

For $k$ an algebraic extension of the rationals put $L=k(x_0,\ldots,x_8)$ and $L_n=L(X^n)$, with $L_0=L$. Choose a labelled rational boundary point $O$. A point of $J$ over $L_{n-1}(X)$ is a rational map from the complete smooth curve to $J$, and extends by properness. Evaluating at $O$ splits off the constant part. The pointed part is exactly an endomorphism of $J$ by [Milne, Jacobian Varieties, Proposition 6.1](https://www.jmilne.org/math/xnotes/JVs.pdf#page=19). Endomorphisms do not increase after extending algebraically closed fields, by rigidity of homomorphisms of abelian varieties. In this setting one can see it directly. Spread a homomorphism over a connected open of the parameter power over the algebraic closure, then restrict it to each finite torsion subgroup. In characteristic zero those restrictions are constant, and torsion is Zariski dense by complex uniformization. Thus the homomorphism is constant. Iteration gives
$$
 J(L_n)\cong J(L)\oplus\mathbb Z^n,
$$
with added generators $[P_i-O]$. For $X$ itself an analogous restriction to one variable gives either a constant map or an automorphism by Riemann–Hurwitz. The earlier geometric rigidity leaves only the identity. Thus $X(L_n)$ consists of $X(L)$ and the $n$ projections. The boundary count is 22 or 26 according as $\sqrt5$ is absent from or present in $k$. This conclusion about rational functions leaves arithmetic specialization open.

## Rational specialization

The ten-dimensional generating space has function field $K(X)$, of Jacobian rank 58. Néron specialization gives rank at least 58 off a thin set of rational generating tuples. See [Colliot-Thélène, slide 6](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/jumps_hilbert5march21.pdf#page=6). For the second rational explanation use `rank/BOUNDS.md`, §§2–3, with $d=57$. For [Dogra, Theorem 1(1)](https://arxiv.org/pdf/2206.04304#page=3) the check at $r=58$, $n=2$, $g=321$ and $s\le10$ reads
$$
 2(321-58-1)=524>273=10+(58-57)(321-58).
$$
Use only integral base points of a smooth model at each sufficiently large fixed prime. On this good locus low marked rank is confined to a proper closed subset of the pair family. The projection is thin by the earlier no-second-section result. The argument in `rank/BOUNDS.md` applies [Cohen's bound in Serre, Theorem 3.4.4](https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf#page=44) before letting the prime tend to infinity.

Consequently, outside a set of density zero in the indicated growing boxes of generating parameters, a second distinct rational regular explanation requires specialized rank at least 59. This is necessary only outside that exceptional set. The argument gives neither a frequency estimate for rank at least 59 nor a single thin set containing all collisions. No unconditional uniqueness statement for nine numerical observations follows.
