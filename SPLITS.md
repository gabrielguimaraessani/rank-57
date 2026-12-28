# Three nonadjacent diagonal divisors

Use the previous nine-term plane model, the orbit graph of `rank/BOUNDARY.md` and the specialization principle of `rank/DIAGONALS.md`. Let $K$ be the rational function field of the nine observations. After removing the labelled centres to their plane multiplicities, the generic restriction on $U_2=U_5$ has the following irreducible factor degrees over $K$:
$$
 4,\quad 5\ \text{(twice)},\quad 40.
$$
The degree-five factor gives one closed point, not two. Thus the residual upper count 43 drops to 42, giving $m\le 34+42=76$ and, by the earlier unit argument, $d\le 57$. The line $U_1=U_5$ also has an explicit degree-seven factor. Reversal gives its counterpart on $U_2=U_6$.

## A local criterion

Write the eight independent lower inputs as $w_i$ and let $Y$ be their lower hypersurface. We can translate all inputs to put one chosen value at zero. For a lower field $r(w)=a+2bw+cw^2$ write
$$
 z_i=\frac{a+b(w_i+w_{i+1})+cw_iw_{i+1}}{w_{i+1}-w_i}.
$$
As in the earlier open chart, if the $z_i$ form a projective orbit with distinct labels, the inputs are pairwise distinct, and $r$ has no root among them, the point lies on $Y$. This continues to hold for distinct inputs and distinct orbit labels if exactly one internal input is a root. Indeed the two incident outputs are opposite discriminant values and are distinct, hence the root is simple. Use these two outputs and a third as orbit coordinates together with the orbit parameter. Fix the third and the parameter. Use one seed per nonroot block and solve all nonincident updates, which are invertible. At the marked input the incident outputs are independent of both neighbouring inputs. Thus the Jacobian in the two chosen orbit coordinates of the two remaining equations is the identity up to sign. The formal implicit function theorem allows the marked input to move off the root. Two distinct internal roots are impossible here since they would force at least three edges at two prescribed values. In all applications below other inputs are nonroots at the special point and remain so after perturbation.

These arguments use the formal implicit function theorem only over fields of characteristic zero. In each instance the invertible linear part solves successively for the coefficients of every positive order.

## Simple root repeated at two positions

Consider positions $i,j=(2,5)$ or $(1,5)$, put $w_i=w_j=0$, and take $r(w)=2w+cw^2$. The two forced ordered pairs of incident values are $(-1,1)$. Write $n=j-i$. Suppose the seven labels form an actual orbit of exact period $n$ and all other inputs are distinct nonroots.

This configuration is in $Y$ at general choices satisfying these conditions. To verify the smoothing, use the coordinates $x=w/(2+cw)$, so $z=(x+x')/(x'-x)$. Take three orbit coordinates at positions $i-1,i$ and a third, distinct, label, and vary the primitive multiplier $\lambda$ in the orbit representation $N(\lambda^k)$. Use one initial $x$ for each nonroot block, solving the nonincident transitions. At the special point, the derivative of either incident output with respect to its neighbours is zero. The two differences comparing the repeated ordered pairs therefore have linear parts in $x_i,x_j$ with coefficient rows
$$
 (-2/x_{i-1},2/x_{j-1}),\qquad (2/x_{i+1},-2/x_{j+1}).
$$
These are independent for general block seeds. The first and last blocks can be varied independently, while fixing the middle block and orbit. The remaining two incident equations then determine the two marked orbit coordinates to first order. Indeed the repeated coordinate differences are identically zero at fixed primitive multiplier, and the individual coordinate derivatives are the identity. This gives the required invertible four-by-four Jacobian. On perturbing $\lambda$ the orbit labels become distinct. The two marked inputs cannot still coincide at a root. If they coincide away from the root the following additional observation is useful. Their velocities are unequal for generic seeds. Both orbit differences have nonzero multiplier derivatives since $N$ is invertible and $\lambda^n=1$. A common velocity would force a fixed ratio of the two row sums above, impossible as the first and last seeds vary independently. Thus the generic perturbed inputs are distinct. The local criterion applies.

**Line 25.** Write $(A,B,C,D,E,F)=(w_0,w_1,w_3,w_4,w_6,w_7)$ after translation. The three nonincident outputs must satisfy $z_0=z_3=z_6$. For any nonincident edge, using reciprocal inputs $a'=1/w_k$ and $b'=1/w_{k+1}$, one has $z=(a'+b'+c)/(a'-b')$. Equality of all three outputs therefore says that the three pairs of reciprocals lie on a common affine line. The equation is
$$
 R=(D-B)FC(E-A)-(F-B)DE(C-A)=0.
$$
This is irreducible in the input variables. In reciprocal coordinates it is a two-by-two determinant of four independent differences, and after clearing denominators there are no coordinate factors. At its generic point the affine line recovers $c$ and the common value. Any three distinct values repeated with period three form the required orbit, so the smoothing proves divisibility by $R$.

**Line 15.** Write $(B,C,D,E,F)=(w_2,w_3,w_4,w_6,w_7)$ after translation. Put
$$
\begin{aligned}
 Q&=BC(F-E)-EF(C-B),& N&=(E+F)(C-B)-(B+C)(F-E),\\
 A&=BC(E+F)-EF(B+C),& T&=Q(C+D)+NCD.
\end{aligned}
$$
The equality of $z_2,z_6$ gives $c=N/Q$, $z_2=A/Q$. Thus $z_3=T/(Q(D-C))$. The four consecutive values $-1,1,z_2,z_3$ form an orbit of period four exactly when they are distinct and their ordered cross ratio is two, as for $1,\mathrm i,-1,-\mathrm i$. This gives the septic
$$
 S=(Q-3A)(D-C)Q+(3Q-A)T=0.
$$
Conversely these formulas give the general such configuration. For clarity, $S$ is linear in $D$, with relatively prime constant and leading coefficients over $\mathbb Q[B,C,E,F]$ (checked by the exact gcd in the script). Thus it is irreducible and suffices to work on the open just described. This open is nonempty by taking a generic period-four orbit with its first two labels fixed at $-1,1$, a generic $c$ and three independent block seeds. In particular $Q\ne0$ since the two starting values for the common transition can vary independently. The smoothing proves divisibility by $S$.

## Double root on line 25

Use the previous $A,B,C,D,E,F$ convention. The new factor is
$$
 J=(B-A)CDEF-2(D-C)ABEF+(F-E)ABCD.
$$
In reciprocal variables this is linear after clearing units, and it has no coordinate factor, so it is irreducible. We prove that $J^2$ divides the restriction of the lower hypersurface equation to this line. This proof is needed because modular repeated factors by themselves establish no repeated factor in characteristic zero.

At the generic point of $J=0$ take inputs $(A,B,0,C,D,s,E,F)$ with $s=0$ initially. Let $r(w)=w^2+2Lw+M$ with $L=M=0$ initially. Then $z_1,z_2,z_4,z_5$ are zero, and $1/z_0,1/z_3,1/z_6$ are in arithmetic progression by $J=0$. All three are nonzero and distinct generically. Choose a primitive cube root $\omega$. Write $\lambda^3=1+\tau$, with $\lambda(0)=\omega$, and prescribe the orbit
$$
 z_k=h+\frac{b}{(\lambda^k-1)/\tau-e}.
$$
Its three special arguments for $k=0,3,6$ are $0,1,2+\tau$. Initially $h=0$, and the nonconstant arithmetic progression determines $b\ne0,e$. At the remaining positions the formula is read as $h+b\tau/(\lambda^k-1-e\tau)$.

Hold $A,B,C,D,E$ fixed. The seven equations equating these orbit outputs to the polarized outputs determine seven series $s,L,M,h,b,e,F$ in $\tau$. Here is the invertible linear calculation. A dot denotes derivative at zero. The four incident derivatives on the input side in order $1,2,4,5$ are
$$
 -\dot L-\dot M/B,\quad \dot L+\dot M/C,\quad
 -\dot s-\dot L-\dot M/D,\quad \dot s+\dot L+\dot M/E .
$$
On the orbit side, entries $1,4$ both give $\dot h+b/(\omega-1)$ and entries $2,5$ both give $\dot h+b/(\omega^2-1)$. Subtraction shows
$$
 \dot s=\dot M(1/B-1/D)=\dot M(1/C-1/E).
$$
The two multipliers differ generically on $J=0$, so $\dot M=\dot s=0$. The two remaining equations give $\dot h=b/2$ and $\dot L\ne0$. Equations at $0,3$ now determine $\dot b,\dot e$ by the two affine reciprocal coordinates. Finally the equation at $6$ determines $\dot F$ since $\partial_F (1/z_6)=1/F^2$ at the special point.

In this arc the generic input values are distinct. In fact $s$ cannot vanish identically. If it did, then $z_4-z_1=M(1/B-1/D)$ and $z_5-z_2=M(1/E-1/C)$ would have a fixed ratio. The orbit formula would instead impose
$$
 \frac{1/B-1/D}{1/E-1/C}=
 \frac{\omega/(\omega-1)^2}{\omega^2/(\omega^2-1)^2}=1
$$
by taking the leading terms of order two (the factors $\lambda^{k+3}-\lambda^k=\lambda^k\tau$ supply the second order). This extra linear relation is not implied by $J=0$. All nonincident inputs remain nonroots. The local criterion proves the arc lies in $Y$.

To see the contact, define $H_z=1/z_6-2/z_3+1/z_0$. The orbit identity is
$$
 \frac1{z_6-h}-\frac2{z_3-h}+\frac1{z_0-h}=\frac{\tau}{b}.
$$
Its derivative gives $\dot H_z+2\dot h/b^2=1/b$, hence $\dot H_z=0$. On the input side,
$$
 0=\dot H_z=\dot F/F^2-\dot L
 (A^{-2}-B^{-2}-2C^{-2}+2D^{-2}+E^{-2}-F^{-2}).
$$
The parenthesis is nonzero generically, as its quadratic in the reciprocals does not vanish identically on their hyperplane. Thus $\dot F\ne0$. The arc has $\dot s=0$ and varying $F$ only among the other inputs. Both the equation of $Y$ restricted to $s=0$ and its partial derivative in $F$ vanish at the generic point of $J$. As $J$ is irreducible and linear in $F$, this proves the asserted square divisibility.

## Restriction and finite checks

The polynomial divisibilities on independent input diagonals persist on substituting the first-axis linear forms. The earlier plane calculation identifies the equation obtained in this way with the degree-56 form. For a fixed equality line the generic coefficient field is $K$. The script `splits.py` uses the earlier determinant reconstruction, takes out labelled linear factors to the earlier plane multiplicities and tests full degrees and exact divisions. In the first row the extra factors are disjoint from every other equality line. On line 25 the product $JR$ times the remaining degree-40 polynomial is squarefree and disjoint from the vanishing of the plane derivative in $v$. The same derivative check applies to the septic. Thus the generic factors are disjoint from all labelled points and represent smooth points. The squared contact contributes precisely one degree-five closed point, since the relevant branch is smooth.

Using the monic specialization argument from `rank/DIAGONALS.md`, intersect the possible degree coarsenings across three previous rows. For the septic also use a fourth direct univariate test of degree seven. The only coarsenings for $J,R$, the residual on 25 and $S$ are respectively $(5),(4),(40),(7)$. The residual on 15, after removing the septic, has possible degrees $(42)$ or $(1,41)$. Both possibilities give the same upper bound on new closed points by the earlier rational-point exclusion. All computations use prime 100003 and the actual observation rows are printed. The geometric proof above is independent of modular repetition.
