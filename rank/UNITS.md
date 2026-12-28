# Refinement by units on the regular chart

Use the smooth open and the notation from `BOUNDARY.md`. In particular all first observed roots, repeated $U$ entries, lower roots on an input $U_i$, and all nonactual orbits have been removed. The conclusions use the same diagonal count $m$ and the 36 independent principal relations certified by `DIAGONALS.md`.

**Proposition.** The old section rank satisfies $d\le m-19$ over the rational function field. In particular $m\le94$ gives $d\le75$.

## 1. The chart has Picard rank zero

In the bundle description the first hyperplane class is killed on the chart by the nowhere-vanishing section $q(x_0)$. For the second axis the value $r(U_0)$ kills its hyperplane class modulo the first one. Indeed the two values scale by $u$ and $uv$ under the coordinate rules in Section 1 of `BOUNDARY.md`. The first projective orbit coordinate is finite, so the removed infinity divisor eliminates that projective class modulo earlier ones. The determinant of the projectivity matrix is nowhere zero and eliminates twice the remaining hyperplane class, again modulo the earlier ones. These arguments concern ranks and allow torsion. Passing to the generic curve open by closure of divisors preserves the rank-zero conclusion.

## 2. New relations at the lower roots

Let $k\le8$ denote the number of distinct-$U$ lower-root closed points and $a$ the number of distinct-$U$ nonactual orbit closed points counted in `BOUNDARY.md`, always excluding first observed roots.

Over $K=\mathbb Q(x_0,\ldots,x_8)$ we have $a\le16$. In the list of 18 geometric strata of Section 2 of `BOUNDARY.md`, order five contributes two possible exceptional classes, each with two conjugate values of $t$. Those values are the two roots of $t^2+t-1$, irreducible over the purely transcendental field $K$. For each fixed class the two strata are exchanged under conjugation and either both dominate the observation base or neither does. Each contributes at most one closed point after extending the constants to $\mathbb Q(\sqrt5)$, by the same irreducibility and smoothness argument as in `BOUNDARY.md`. The two points, when present, descend together to one closed point over $K$. Thus each exceptional class at order five contributes at most one closed point over $K$.

The ratios $r(U_i)/r(U_j)$ are rational units on the open. At the point marked by the unique root $U_i$ the valuation of $r(U_i)$ is strictly positive in local coordinates, whereas the other seven evaluations are units. At any of the $a$ nonactual orbit points all eight are units. Hence these ratios give $\max(0,k-1)$ independent relations detected on the lower-root points when restricting their divisors to the $k+a$ new boundary points. The 36 previously used relations vanish on those boundary coordinates.

## 3. Additional relations at the orbit boundary

For $0\le i<j\le6$ and $j-i\in\{1,2\}$ put

$$
 h_{ij}=(z_j-z_i)\frac{q(x_0)}{r(U_0)}.
$$

These eleven functions are scale invariant and rational units on the open. Indeed the orbit labels there are finite and an actual invertible orbit with at least three distinct values has neither consecutive nor distance-two repetitions. At the $a$ exceptional orbit points the common correcting factor has order zero. We now compute the order matrix of the differences.

On the three-anchor chart the orbit parameter $t=\lambda+\lambda^{-1}$ is a local coordinate transverse to a fixed exceptional stratum. Near any stratum considered here the remaining lower equations are invertible updates and add free parameters. Localizing at the generic observations does not alter the order at a surviving divisor. The following model arcs use a general projectivity $N$, so all limiting labels are finite and the three ordered anchor values range over an open. They therefore compute the orders at the general point of each exceptional orbit divisor.

* At the cut with middle label $l$ take $z_i=N(\lambda^{i-l})$ as $\lambda\to0$. The parameter $1/t$ has order one in $\lambda$. If both indices are less than $l$, use the reciprocals in the source near infinity. If both are greater than $l$, use the affine source coordinate near zero. The order of $z_j-z_i$ is $\max(l-j,i-l,0)$.
* At a primitive $r$th root $\zeta$, with exceptional residue class $c$, take

$$
 z_i=N\left(\frac{\lambda^{i-c}-1}{\lambda^r-1}\right).
$$

  The arguments have distinct finite limits inside the exceptional class and simple poles outside. If either index is inside, the order of the difference is zero. If both are outside, the order in $\lambda-\zeta$ is $1+\mathbf 1_{r\mid j-i}$. Indeed the difference of the arguments has order $-1$ or zero and the product of their two linear denominators under $N$ has order $-2$. For $r=2$ divide by two to obtain the order in $t-t_0$, since $t+2=(\lambda+1)^2/\lambda$. For all other orders $t-t_0$ is a uniformizer.

The $18\times11$ matrix over the full list has rank eight. Retaining just one row for each conjugate pair at order five gives a $16\times11$ matrix of the same rank, since the two rows in each pair are identical. Run `python -B verify_units.py` to reproduce both checks by rational elimination. For a surviving subset of $a$ of these 16 rows the rank is at least $\max(0,8-(16-a))=\max(0,a-8)$. The valuation computations on the surviving rows are unchanged after separable extension of constants.

## 4. Total rank

The 36 previous relations, the lower-root relations, and a basis of the extra orbit relations are independent by successively restricting to orbit points and then to lower-root points. There are at most $9+m+k+a$ boundary points in all. Subtracting the rank-one degree map gives

$$
 d\le9+m+k+a-36-\max(0,k-1)-\max(0,a-8)-1\le m-19.
$$

The count is conservative whenever some prospective boundary strata do not occur over independent observations.
