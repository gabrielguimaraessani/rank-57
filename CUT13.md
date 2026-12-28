# The quadratic piece on lines 13 and 46

Write $H$ for the equation of the two-layer row hypersurface in eight entries. On $U_1=U_3$ translate the common value to zero and write the row as
$$
 (u,0,v,0,w,a,b,c).
$$
Here letters denote lower-row entries, independent of the plane-coordinate convention. We prove that this row belongs to $H=0$ whenever
$$
 a(c-b)-c(b-a)=0.
$$
This quadratic is irreducible, since it is linear in $c$ with coprime coefficients $2a-b$ and $-ab$. It is enough to prove the claim at its general point, where $c=ab/(2a-b)$ and the five entries $u,v,w,a,b$ together with the common translation have no restrictions besides open conditions. This freedom is important. The deformation below takes place in the space of lower rows, before substitution of the first-axis plane.

For the field $r(t)=A+2Bt+t^2$ use the polarized ratios
$$
 Z_i=\frac{A+B(U_i+U_{i+1})+U_iU_{i+1}}{U_{i+1}-U_i}.
$$
At $A=B=0$ these are $(0,0,0,0,R,S,S)$, where $R=wa/(a-w)$ and $S=ab/(b-a)=bc/(c-b)$. The values $0,R,S$ are pairwise distinct generically. Deform $U_3$ to $y$ and $U_7$ to $C$. With parameter $s$, prescribe
$$
 Z_i=P+\frac{L s^{4-i}}{D+s^{4-i}}\quad(i\le4),\qquad
 Z_i=P+\frac{L}{1+Ds^{i-4}}\quad(i>4).
$$
These seven values form a projective orbit for generic $s$. Initially $A=B=y=P=0$, $L=S$, $D=D_0=S/R-1$ and $C=c$.

At $s=0$ the first four equations linearize to
$$
 -A'/u-B'=P',\quad A'/v+B'=P',\quad
 -A'/v-B'-y'=P',\quad A'/w+B'+y'=P'+S/D_0.
$$
Thus
$$
 2P'=A'(1/v-1/u),\quad y'=-2P',\quad
 A'(1/w-2/v+1/u)=S/D_0.
$$
This block is invertible and $A'\ne0$ at the general point. For the remaining equations, first solve at edge 5 for $L'$, then at edge 4 for $D'$, then at edge 6 for $C'$. The nonzero diagonal entries in the residuals $Z_i$ minus prescribed values are $-1$, $S/(D_0+1)^2$, and $-b^2/(c-b)^2$. The formal implicit function theorem gives a simultaneous arc. The two problematic field evaluations at $0$ and $y$ both start with $A's$. All others and all adjacent gaps are units. Hence the punctured arc belongs to the invertible projective-orbit chart. By the two-layer reconstruction, $H$ vanishes on that chart and therefore at the limit.

Common translation preserves the hypersurface, proving the stated identity in arbitrary coordinates. Reversal gives the case $U_4=U_6$ with $a,b,c$ now equal to $U_0-U_4,U_1-U_4,U_2-U_4$ in either end-to-end order. Consequently, whenever the line restriction is genuinely quadratic with distinct roots off the other equality lines, these define two points of the plane curve. At simple intersections they give the reduced divisor on the normalization. The proof does not require invertible transitions at the limiting row.
