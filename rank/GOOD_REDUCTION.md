# Good reduction, dependent rivals and density

Let $S$ be a sufficiently small smooth open of the six-dimensional rational space of ordered observation rows modulo simultaneous projectivity. Let $\mathcal X\to S$ be the smooth proper model of the generic curve of genus $g=321$, and let $J$ be its Jacobian. Take $F=\mathbb Q(S)$ and let $\Gamma=J(F)$ have rank $d$. It is enough that $d\le310$ for the two-point conclusion below. In this application the rank argument in `BOUNDARY.md`, `DIAGONALS.md` and `UNITS.md` gives $d\le75$. One may use generators for a finite-index subgroup of $\Gamma$. All chosen generators extend as sections after shrinking the open. Write

$$
 A_b(P)=[(2g-2)P-K_{\mathcal X_b}]\in J_b,\qquad
 R_b(P,Q)=\operatorname{rank}\langle\Gamma_b,A_b(P),A_b(Q)\rangle,
$$

where $\Gamma_b$ is the specialization of the chosen generators. The rank is that of the abstract finitely generated group, with torsion ignored. Replacing the map $A$ by $P\mapsto[P-O_b]$ using a rational boundary section has the same effect on ranks modulo the old group because the correction class is an old section. No injectivity of the old specialization is needed for the argument.

**Result.** For each sufficiently large prime $p$, the rational generating tuples with a distinct rational regular competitor $Q$, good integral base at $p$ in the fixed model, and $R_b(P,Q)\le d+1$ form a thin set. Without any restriction on the primes of bad reduction the same low-rank ambiguity set has density zero in growing height boxes. These statements allow all rational shifts and impose no upper bound on the height of the competitor.

Consequently, outside a set of density zero in the generating tuples, every distinct rational regular competitor forces rank $d+2$ in the displayed group. In particular the specialized Jacobian must have rank at least $d+2$. The first assertion is an implication for tuples with a rival. No assertion about the frequency of Jacobian rank jumps is being made.

## 1. Input and dimension check

We use N. Dogra, [p-adic integrals and linearly dependent points on families of curves I](https://arxiv.org/pdf/2206.04304), arXiv:2206.04304v2, Theorem 1(1), pp. 3–4 and the good-reduction proof in §4.3, pp. 25–27. This is a preprint input. The theorem for a smooth proper family and a rank-$d$ group of sections gives Zariski non-density in the $n$th relative power of tuples of $\Gamma$-rank at most $r$, for $0\le r\le g-2$, provided

$$
 n>\frac{s+(r-d)(g-r)}{g-r-1}.
$$

We use it only on integral base points of a smooth model over $\mathbb Z_p$. In particular, we do not read the notation in the good-reduction statement as covering arbitrary parameters of bad reduction. The proof uses integral points in residue discs. The estimate for stable bad reduction is a different statement with a much larger required power. If an additional generic injectivity open for the old sections is needed, it also follows on rational base points after shrinking from Tangli Ge, [Intersecting subvarieties of abelian schemes with group subschemes I](https://arxiv.org/pdf/2411.16108), Theorem A, using absolute simplicity, maximal variation, $321\ge6$ and Northcott's theorem.

Spread the base, curve and sections over $\mathbb Z[1/N]$, shrinking once to obtain a smooth proper family with smooth quasi-projective base. A rational pair over an integral base point gives integral points of the proper family by the valuative criterion, even when the chosen birational formulas for the pair have poles modulo $p$. The rank of $\Gamma$ as an abstract group of sections is unchanged by scalar extension to $\mathbb Q_p(S)$. The rank of the specialized group of rational points is unchanged by the inclusion into the corresponding $p$-adic group.

Take $n=2$, $r=d+1$. Even using the conservative value $s=7$ including the dimension of the arithmetic base, the strict inequality becomes

$$
 2(319-d)>7+320-d,\qquad d<311.
$$

It is satisfied here. With $d\le75$ the same argument for $r=d+n-1$ works through $n=119$, since the condition is $2n<322-d-7$, whose right side is at least 240. For $n=120$ and $d=75$ this conservative dimension check gives equality, which is insufficient. For these higher powers it gives non-density on the marked power. We do not infer thinness of its projection to a single generating tuple for $n>2$.

## 2. From an exceptional subvariety to a thin exceptional set

For a fixed good prime, the indicated rational pairs lie in a proper closed subset of $\mathcal X\times_S\mathcal X$ after extending to $\mathbb Q_p$. Their rational Zariski closure is proper already over $\mathbb Q$. In an affine chart expand a nonzero vanishing relation in a basis over $\mathbb Q$ of the finite-dimensional span of its coefficients. At rational points each coordinate equation vanishes, and at least one is nonzero on the chart. The fibre product is geometrically integral after shrinking because its generic fibre is a product of geometrically integral curves.

Pass to the open of distinct regular explanations. Restoring the common projectivity of the observations gives the product with $\operatorname{PGL}_2$ on dense charts, by fixing three ordered observations. The proper exceptional locus remains proper. Shrink the observation base so that the regular-chain open embeds in the smooth model and transport is defined on the required dense charts. Any omitted proper restrictions on the competitors are treated by the same argument as follows.

The main pair space is of dimension eleven, and the rational generating space $T$ of dimension ten. Each proper integral subvariety of the former either has proper first image or is generically finite over $T$. On the off-diagonal a degree-one component is excluded by the previously proved uniqueness over the function field of the supplied tuple. Thus each dominant component has degree at least two and gives a thin image. This is the argument in the prior study, `depth/section/IDENTIFICATION.md`, §2. The closed set, hence the thin exceptional set $E_p$, may depend on $p$.

## 3. Removing the prime condition in density

Use a rational affine parameter chart of $T$ and count integer tuples in $[-H,H]^{10}$, or rational tuples represented by primitive homogeneous integer coordinates with a common denominator in $[-H,H]^{11}$. The same argument applies to independent reduced fractions in separate boxes. Fix one integral model as above. For each large prime a fixed nonempty principal open of the parameter chart over $\mathbb Z_p$ maps into the good base model. Concretely remove the poles of the observation map and the normalizing projectivity and the preimages of the removed base equations. Clearing denominators gives a nonzero integer polynomial $D$ independent of $p$. Outside finitely many primes its reduction is nonzero. In the rational-box convention include the denominators in $D$ and homogenize as needed.

For a fixed sufficiently large $p$, the upper density of the points failing the prescribed open condition is $O(1/p)$ with an implied constant independent of $p$. This follows by the polynomial zero count modulo $p$ and counting residue classes in boxes. For primitive vectors it suffices to use that they have positive limiting proportion among all vectors. For rational boxes the preimage of a thin exception among the integer representatives is still thin. Indeed adjoining the nonzero common denominator, or all independent nonzero denominators, gives a product with an open torus. This pure transcendental extension preserves the degree of each integral generically finite cover. Thin sets have density zero in integer boxes by the theorem of S. D. Cohen in J.-P. Serre, [Topics in Galois Theory](https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf), Theorem 3.4.4.

The whole low-rank ambiguity set is contained in $E_p$ together with the points for which $D$ vanishes modulo $p$. Take the limit superior in $H$ for a **fixed** prime first. The bound is $O(1/p)$. Now choose arbitrarily large good primes. This proves density zero without any estimate uniform in $p$ on the thin sets. More precisely for each squarefree product $M$ of finitely many good primes it suffices to allow one thin set depending on $M$ and the congruence $M\mid D$. This last assertion uses a finite union of the $E_p$.

## 4. Limits

Density zero by itself does not imply thinness. A tuple can have bad reduction at every prime in an arbitrarily prescribed finite set. The result concerns competitors contributing less than two new independent classes and leaves the independent case unresolved. The existence of a pair of independent Mordell–Weil classes is itself insufficient to produce two points on the curve.
