# The period-five factor on the line 16

Work on $U_1=U_6$ and translate the common value to zero. Write $b,c,d,e$ for the reciprocals of the translated $U_2,U_3,U_4,U_5$. For a field $r(w)=2w+tw^2$ let
$$
 B=b+\theta,\ C=c+\theta,\ D=d+\theta,\ E=e+\theta,\qquad \theta=t/2 .
$$
The seven orbit values have the form $(-1,1,W,Z,T,-1,1)$. Under $z\mapsto(z-1)/(z+1)$ the middle three values become $C/B,D/C,E/D$. Therefore the period-five condition, on the open where the five labels are distinct, is
$$
 BD=\phi C^2,\qquad CE=\phi D^2,\qquad \phi^2-\phi-1=0 .
$$
Indeed after dilation the first five transformed values must be $\infty,0,1,\phi,\phi^2$. A projectivity sending $\infty,0,1$ to $0,1,\phi$ has form $a/(a-x)$ with $a=\phi/(\phi-1)$. The fifth value must be $a$ to return to infinity. Thus $a/(a-\phi)=a$, giving $a=1+\phi=\phi^2$ and the stated equation. This also proves sufficiency. For comparison with the program, the two cross ratios in `period5.py` become
$$
 \frac{BD}{C^2},\qquad \frac{D(CD-BE)}{E(C^2-BD)}.
$$
Setting both equal to $\phi$ gives the same equations because $\phi(2-\phi)=1/\phi$.

## Elimination and degree

Put
$$
 P=b+d-c-e-2\phi(c-d),\qquad Q=bd-ce-\phi(c^2-d^2).
$$
Subtracting the two quadratic equations gives $P\theta+Q=0$. Thus, on the general locus, $\theta=-Q/P$. Define
$$
 J_\phi=\frac{(bP-Q)(dP-Q)-\phi(cP-Q)^2}{c-d}.
$$
The numerator vanishes identically at $c=d$. The quotient is a translation-invariant cubic in $b,c,d,e$. Its individual degrees are $2,3,3,2$. For instance the coefficients of $b^2,e^2,c^3,d^3$ are $e-d,c-b,-4\phi-2,4\phi+2$ respectively. After multiplying by the product of the four translated inputs to powers $2,3,3,2$ respectively, substitution of reciprocals gives a homogeneous septic $S_\phi$ without coordinate factors.

Here is an irreducibility check before the first-axis substitution. The three differences $b-c,d-e,c-d$ at a solution are proportional to
$$
 [\phi-q : q^2(1-\phi q) : q(1-q)],\qquad q=D/C.
$$
These are degree-three forms after homogenizing in $q$, with no common zero, including at infinity. Their image is not a line. Indeed the first and second coordinates divided by the last have separate poles at zero and infinity respectively. Thus the product of image degree and generic degree of the map is three, by pulling back a general line. The image is an irreducible cubic. It is contained in $J_\phi=0$, hence equals that cubic. The sum $P$ is nonzero generically because it is a nonzero linear form in the three differences. Inverting the four coordinates and clearing the minimal denominators preserves irreducibility. The conjugate septics are distinct by the coefficients above. Their product is rational and homogeneous of degree 14.

## Membership of the factor

The general solution supplies an actual period-five orbit with the two prescribed simple-root occurrences. The smoothing argument for a repeated simple root in `SPLITS.md` applies also to $(i,j)=(1,6)$. In the coordinate $w/(2+tw)$ the three free seeds belong to the blocks of indices $\{0\}$, $\{2,3,4,5\}$ and $\{7\}$. The two rows of the linearized comparison at the marked roots are independent for general choices of the outer two seeds. The two ordered pairs of marked labels separate under variation of the primitive fifth root, and the two input velocities are unequal for general seeds. Thus the configuration deforms into the lower hypersurface's open chart. The general point of each septic belongs to that hypersurface. By closedness both conjugate septics divide its line restriction in the free row variables.

Now substitute the eight linear forms from the first-axis plane. The degree-14 product remains a factor of the restriction. At the verification sample, `period5.py` finds 14 distinct roots off the other equality lines satisfying the two equations on the nondegenerate chart. Since the homogeneous product has degree at most 14, these exhaust its roots as soon as the product is not identically zero after reduction. This follows, for instance, by checking any value off its zeros, or by the full-degree calculation in `check_five.py`. The sample is unramified in the first-coordinate projection. Thus the reduced sum is defined over the observation field. The argument does not require irreducibility after first-axis substitution.
