# A rank bound from a projective parameter space

This supplement works in characteristic zero with rational constants. Let $K=\mathbb Q(x_0,\ldots,x_8)$ and let $X/K$ be the smooth complete generic three-layer curve. We use the first-axis plane model, the birational two-layer reconstruction, and the nine irreducible first-root divisors from the earlier nine-term study (respectively its genus proof, `depth/audit/AUDIT.md` §1 and `depth/rat/COUNT.md` §1). Let $m$ be an upper bound for the number of **closed points** of $X$ over $K$ where two of the eight first polarized values coincide. Counting the same point on several lines is harmless in an upper bound.

**Proposition.** The rank of $\operatorname{Jac}(X)(K)$ is at most $m+38$.

The argument also bounds the generic rank after normalizing three observations, since extension of fields injects the rational-point group. A fixed projectivity on the observations transports the first axis and gives an isomorphism of complete curves. The input $m$ concerns points on the normalization and must account for branches above singular plane centres.

## 1. A smooth rational chart with Picard rank at most four

Use the first axis $q$ up to scale and the first polarized values

$$
 U_i=\frac{a+b(x_i+x_{i+1})+c x_i x_{i+1}}{x_{i+1}-x_i},\qquad q(w)=a+2bw+cw^2.
$$

On the open where $q$ has no observed root, the observations and this axis can be replaced by the axis, the seed $x_0$ and the eight entries $U_i$, with the inverse obtained by fractional-linear steps. Each $U_i$ is finite, using any local scale of $q$. The eight-entry lower hypersurface $Y$ is irreducible of dimension seven. Denote its projective lower axis by $r(w)=h+2kw+lw^2$ and its seven polarized values by

$$
 z_i=\frac{h+k(U_i+U_{i+1})+lU_iU_{i+1}}{U_{i+1}-U_i},\qquad 0\le i\le6.
$$

For now require all $U_i$ distinct, $r(U_i)\ne0$ for every $i$, and the $z$ row to be the orbit of an invertible projectivity $M$ with at least three distinct labels. The first three $z$ values are then distinct. $M$ is uniquely determined by three transitions, also in period three. Given $q,x_0,r,U_0,z_0,M$ we reconstruct all remaining entries. The inverse update of $r$ at a value $z$ has determinant $z^2-(k^2-hl)$, nonzero since

$$
 (z_i^2-(k^2-hl))(U_{i+1}-U_i)^2=r(U_i)r(U_{i+1}).
$$

Thus these parameters define a smooth open of a tower of affine vector bundles and projective bundles. The projective factors are the first axis ($\mathbf P^2$), the second axis ($\mathbf P^2$), the first orbit value ($\mathbf P^1$) and the matrix of the projectivity ($\mathbf P^3$). The seed and $U_0$ use affine lines. To spell out the gluing, changing the first representative by $u\ne0$ sends $U_i$ to $uU_i$. Change the second representative by the rule $(h,k,l)\mapsto v(uh,k,l/u)$ with a free scalar $v\ne0$. Then $z_i\mapsto vz_i$ and $M$ is conjugated by the dilation with factor $v$. These are the transition functions of the indicated bundles, using consistent representatives on each axis chart. In particular no extra point at infinity in a chosen axis chart is being discarded.

The Picard group of this open has rank at most four by the projective bundle formula, invariance of the Picard group under a vector bundle on a smooth base, and restriction of divisors to an open. Restriction to the generic curve open is also surjective on divisor classes, since a prime divisor on that curve extends by closure to a codimension-one subvariety of the smooth parameter space. We justify that this chart indeed embeds as an open of the normalization, and bound what it misses, below.

## 2. Compactifying the orbit

Use projective values for $z_i$ and attach the orbit parameter $t=\lambda+\lambda^{-1}$, where generically $z_i=N(\lambda^i)$ for a common projectivity $N$. The parameter $t$ is unique generically. For instance the consecutive cross ratio defined in `matching/SHAPES.md` is $1/(t+2)$. Write $\Omega$ for the closure of this graph in $(\mathbf P^1)^7\times\mathbf P^1_t$. Wherever three prescribed images are distinct, the graph is smooth, with parameters $t$ and the ordered three image points. Indeed send the corresponding three powers to $0,1,\infty$. All other normalized images are rational functions of $\lambda$ invariant under inversion, hence are rational functions of $t$ and extend as maps $\mathbf P^1_t\to\mathbf P^1$. Undo the normalization using the supplied distinct images. This gives a closed graph on each such chart, proving the claim even at exceptional $t$.

For at least three distinct values, every pattern outside an actual orbit occurs at one of the following parameters.

* If $\lambda$ tends to $0$ or $\infty$ then $t=\infty$. The pattern is a nonempty constant initial block, one distinct middle entry and a nonempty constant final block with a third value. There are at most five choices for the middle position.
* If $\lambda$ tends to a primitive $j$th root for $2\le j\le6$, there can be one residue class of positions modulo $j$ in which the values are pairwise distinct. All entries outside that class then equal one further value. The class has size at least two. Its normalized positions are the images of $0,1,\ldots$ by a projectivity sending infinity to the common outside value. For $j=2,3,4,5,6$ the numbers of possible exceptional classes are $2,3,3,2,1$. The numbers of values of $t$ from primitive roots are $1,1,1,2,1$.

Here is a proof of completeness of the list. Take a one-parameter specialization from general data, after finite extension if necessary. For unit $\lambda$ with distinct reduced powers, a degenerating projectivity can retain at most two labels. If the limit of $\lambda$ is one, replace the powers by $(\lambda^i-1)/(\lambda-1)$ before specializing. The distinct limit labels $i$ give an actual projective orbit. For order $j$ between two and six a nonsingular specialization gives an actual orbit. A rank-one specialization collapses the complement of at most one residue class. After replacing the power by $(\lambda^i/\lambda^a-1)/(\lambda^j-1)$ on the class $i\equiv a\pmod j$, the limiting values in that class are distinct integers and all outside values limit to infinity. A further rank-one collapse gives at most two labels. Finally for $\lambda$ of positive valuation, compare the valuations of the two terms of the image vector $A\lambda^i+B$. They agree for at most one index, and each strict inequality forces a fixed limiting projective image. Negative valuation reduces to this by inversion.

Consequently at most

$$
 5+2+3+3+2\cdot 2+1=18
$$

exceptional three-dimensional orbit strata with at least three labels need be counted. Each fixed pattern at the indicated parameter, when attained, is one projective-group orbit. An actual orbit with a repeated label has at most three dimensions. A row with at most two labels has at most two dimensions **in its $z$ values**, regardless of any additional $t$ data.

## 3. Dimension and branches

Over the affine lower hypersurface, take the closure of the graph of $(r,z,t)$ and normalize it, gluing the $z$ charts by the scaling rule in Section 1. This is proper over $Y$ and birational by the earlier two-layer recovery. On the distinct-$U$ open all $z_i$ are forced by $(U,r)$ and are finite. Taking the product in a first-axis chart with $q,x_0$ and restricting to the invertible first updates gives a normal proper birational modification of the no-observed-root part of the original incidence. Properness here is relative to that open, since only the first-axis and observation data are restricted. Its generic fibre over the observations is a normal curve by localization. A proper birational map of integral curves with normal source is the normalization. On the regular chart of Section 1 the orbit graph and all updates are smooth with the displayed inverse parameters. These statements identify the desired open of $X$.

For a point above generic observations the lower row $U$ must have transcendence degree at least six over the constants. Indeed $q,x_0$ account for at most three additional parameters. Therefore only strata whose image in $U$ has dimension at least six need to be considered. In particular an extra parameter $t$ at a collapsed orbit cannot compensate for a smaller image in $U$.

If $r$ has no root among $U$, the input row is determined by $r,z,U_0$. With at most two distinct $z$ values the dimension is at most five. With at least three values, only the 18 exceptional strata of Section 2 can miss the chart. For each one the two axis parameters, the three orbit parameters and one seed give an irreducible six-dimensional family or a smaller image. On the six-dimensional strata the orbit graph is smooth and the updates are invertible, so normalization adds no branches.

Suppose a root of $r$ occurs in the row. For a simple-root axis, transform its two roots to $0,\infty$ and write the field as $2w$ after scaling. A transition is singular exactly when $z=1$ or $-1$ in this normalization. An internal occurrence of a root forces adjacent $z$ values of opposite sign. Interchanging the two roots reverses the signs. The same assertions follow from the homogeneous expressions if the transformed input is infinite. There are at most two root positions because the original entries are distinct. With a double-root axis there is at most one, and every incident value equals the single discriminant value zero.

Write $d$ for the dimension of a stratum of possible $z$ values and $e$ for the number of distinct forced values. Prescribing those values costs $e$ dimensions at fixed axis since the strata are invariant under simultaneous projectivities and $e\le2$. Each nonempty block of nonroots costs at most one seed by the invertible updates. Write $b$ for the number of these blocks. The bound on the image dimension for a simple-root axis is $2+d-e+b$. For a double-root axis it is $1+d-e+b$.

* With one root position we have $b=e=1$ at an endpoint or $b=e=2$ in the interior for a simple-root axis. Thus $d=4$ is necessary. For a double-root axis an endpoint gives at most five dimensions. An internal position forces a repetition, hence $d\le3$, and again there are at most five.
* With two distinct roots, first consider the case where both positions are endpoints. The two endpoints force the same value, since their roots are opposite. In this particular case use $e=1$, $b=1$ and $d\le3$ from repetition, giving at most five. In every other case an internal root forces both signs. If a root is at an endpoint or the roots are consecutive, then $b\le2$. To attain six one would need $d=4$ and $b=2$. In that case there are at least three forced edge positions taking at most two values, so $d\le3$. If the two roots are internal and nonconsecutive, $b=3$. The pattern must contain both ordered transitions $A,B$ and $B,A$ at disjoint positions. An actual orbit containing both has period two, and hence $d\le2$. A nonactual pattern with three or more values from Section 2 cannot contain both, since either only one value repeats or two repeated blocks are separated by a third value. This too excludes dimension six.

It remains to count the single-root positions with $d=4$. For each of the eight positions, mark the unique root used in the simple-root axis. The marked-axis space is irreducible, parametrized by the ordered pair of roots. The orbit space with one or two prescribed distinct edge values is irreducible on the distinct-label open by the three-anchor chart. The remaining one or two seeds are free. There is at most one six-dimensional stratum per position. To see that it contributes at most one branch, take the incident $z$ values as part of a coordinate system on the orbit graph. Solve the nonsingular transitions from the chosen block seeds, leaving the root-position input as a free coordinate before imposing the incident equations. At the marked root each required incident output is independent of its neighboring nonroot. Hence the Jacobian of the incident equations with respect to the incident $z$ coordinates is the identity, up to sign. The equations cut out a smooth locus of the expected dimension seven for the lower graph. Any component of the actual graph closure through a general point of this locus agrees there, by equality of dimension. There is no branch splitting under normalization.

Each of the resulting at most $18+8$ irreducible lower divisors gives at most one closed point over $K$. In fact adjoining $q,x_0$ on a scale chart is an open in a product and preserves irreducibility. The axis charts overlap and the strata are invariant under simultaneous rescaling. A dominant irreducible locus of dimension nine over the nine independent observations has an integral zero-dimensional generic fibre. A lower-dimensional or nondominating locus contributes no point.

## 4. Rank

The nine observed-root lines account for nine closed points by the earlier independent irreducibility argument. All other excluded points are accounted for by at most $m$ repeated-$U$ points and the 26 distinct-$U$ points just proved. The exact divisor-class sequence for the open curve yields

$$
 \operatorname{rank}\operatorname{Pic}(X)\le 4+9+m+26=m+39.
$$

The degree homomorphism has rank one. A rational boundary point exists by the preceding study, identifying degree-zero line bundles with $\operatorname{Jac}(X)(K)$. This proves the stated bound.


**Refinement by relations.** The open of Section 1 already excludes every equality $U_i=U_j$. With the fresh-point tests of the separate supplement `DIAGONALS.md`, the 28 equality lines and nine observed-root lines give 36 independent principal relations among the boundary generators. Indeed, divide the other 36 lines by one chosen observed-root line and take divisors. A fresh point on each numerator detects its own coefficient in any relation. This reduces the bound to $m+2$. With $m\le94$ it gives at most 96. The supplementary argument in `UNITS.md` lowers this to 75 over the rational function field.
