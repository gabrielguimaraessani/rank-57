#set document(title: "The generic Mordell–Weil group of an ordered difference chain", author: "Gabriel Magalhães Nunes Guimarães", date: datetime(year: 2026, month: 12, day: 28))
#let navy = rgb("#152f46")
#let teal = rgb("#006d66")
#let grey = rgb("#446274")
#let pale = rgb("#eef7f6")
#let light = rgb("#cbdcdd")
#let sans = "DejaVu Sans"
#let sf(body, sz: 9pt, col: teal) = text(body, font:sans, size:sz, fill:col)
#let top(title, subtitle) = {
  heading(level:1,title)
  block(above:5pt,below:13pt,width:100%,sf(subtitle,sz:10.3pt,col:grey))
}
#let claim(tag,body) = block(width:100%,inset:10pt,above:9pt,below:10pt,fill:pale,stroke:(left:2pt+teal))[
  #sf(upper(tag),sz:8.5pt) #v(1pt)
  #body
]
#let sub(body) = heading(level:2,body)
#let caption(body) = block(width:100%,above:4pt,below:8pt)[#sf(body,sz:8.6pt,col:grey)]
#set page(paper:"a4",margin:(top:21mm,bottom:21mm,left:21mm,right:21mm),
  header:context [#sf([ORDERED DIFFERENCES   /   GENERIC RANK],sz:8pt) #h(1fr) #sf([PREPRINT],sz:8pt,col:grey)
  #v(-3pt)
  #line(length:100%,stroke:.5pt+light)],
  footer:context [#line(length:100%,stroke:.5pt+light)
   #v(-3pt)
   #sf([28 DECEMBER 2026   /   VERSION 1.0.0],sz:8pt,col:grey)#h(1fr)#sf([#counter(page).display("1")  /  #counter(page).final().at(0)],sz:8pt)])
#set text(font:"Libertinus Serif",size:13pt,fill:navy,lang:"en")
#set par(justify:true,leading:.76em,spacing:.8em)
#show heading.where(level:1): it => block(above:0pt,below:6pt)[#text(it.body,size:21.3pt,weight:"semibold")]
#show heading.where(level:2): it => block(above:12pt,below:6pt)[#text(it.body,size:13.6pt,weight:"semibold",fill:teal)]
#show math.equation.where(block:true): set block(above:7.6pt,below:7.6pt)
#show link: set text(fill:teal)
#let br=pagebreak
#let matab(..cells) = table(columns:(.9fr,1.3fr,1.35fr,1.3fr),align:(center,center,center,center),stroke:none,fill:(x,y)=>if y==0 {navy} else if calc.odd(y) {pale}, inset:6pt, ..cells)
#let th(body)=sf(body,sz:8.5pt,col:white)
#let tab(cols,..cells)=table(columns:cols,align:(x,y)=>if x==0{left}else{center},stroke:none,fill:(x,y)=>if y==0 {navy} else if calc.odd(y) {pale},inset:5pt,..cells)
#text(size:23pt,weight:"semibold")[The generic Mordell–Weil group of an#linebreak()ordered difference chain]
#v(3pt)
#sf([Nine observations, an integral basis and a quadratic change of constants],sz:10.3pt)
#v(6pt)
#text(size:12pt,weight:"semibold")[Gabriel Magalhães Nunes Guimarães] #h(1fr) #sf([#link("https://orcid.org/0000-0001-6289-2233")[ORCID 0000-0001-6289-2233]   ·   Version 1.0.0],sz:9pt)
#v(8pt)
Consider the operation
$ T_(A,B)(x,z) = (z-x)/(1+A x+B x z). $
Apply it to consecutive pairs three times, using a separate pair of coefficients in each layer. Require the final row to be a nonzero constant. The ten parameters are six coefficients, that constant and the first entry of each preceding row. Given just nine observations, the earlier nine-term study constructs the smooth complete curve $X$ of explanations. Its genus is 321.

#claim("Main result")[
Let $J="Jac"(X)$ and let $K=QQ(x_0, dots, x_8)$ with independent observations. For an algebraic field of constants $k$ over $QQ$, write $K_k=k(x_0, dots, x_8)$. Then
$ J(K_k) ≅ cases(ZZ^(57) & "if " sqrt(5) in.not k, ZZ^(62) & "if " sqrt(5) in k). $
The isomorphisms are of abelian groups. The argument gives integral bases and the action on them under changes of constants.
]
#image("basis-counts.png",width:100%)
#caption[The chart groups the degree-zero basis by origin. The first group includes the corrected hyperplane class in place of one labelled point of degree one. The second row already accounts for all algebraic constants.]
#sub[Interpretation]
A rational divisor class can involve a whole orbit of points. The rank therefore measures a different object from the number of individual explanations. We obtain a necessary rank condition for arithmetic ambiguity, while unrestricted Hilbert-generic uniqueness with nine observations remains open.
#caption[Computer-assisted working note. The arguments depend on the supplied earlier curve calculations. Independent mathematical review is pending.]
#br()
#top([1. The upper bound],[One repeated factor changes the count of distinct closed points.])
Use the first-axis chart $q(w)=u+2v w+w^2$. Write
$ U_i=(u+(x_i+x_(i+1))v+x_i x_(i+1))/(x_(i+1)-x_i), quad 0<=i<=7. $
If $r(w)=h+2k w+l w^2$ is the lower field, its polarized values are
$ z_i=(h+k(U_i+U_(i+1))+l U_i U_(i+1))/(U_(i+1)-U_i). $
Generically the $z_i$ are consecutive images under a common projectivity. The older chart excludes first roots, repeated $U$, lower roots and exceptional orbit limits. Its omitted points generate the Picard group. Section 4 below explains the integral version.

#sub[Counting the coincidence lines]
Let $m$ count closed points on the normalization over the union of the 28 lines $U_i=U_j$. The earlier study gives 34 orbits over labelled centres and an upper bound of 43 further points using nine rows at the prime 100003. The old count allowed four on the line $U_2=U_5$. Translate that common value to zero, giving the row $(A,B,0,C,D,0,E,F)$. Set
$ Q_5=(B-A)C D E F-2(D-C)A B E F+(F-E)A B C D. $
When $Q_5=0$, three reciprocal orbit values are in arithmetic progression. A formal arc at a primitive cube root of unity lets the last input vary to first order while preserving the coincidence to first order. This proves double contact. The full calculation is in #raw("SPLITS.md").
#claim("The corrected count")[
After removal of the labelled factors, the degrees on this line are 4, 5 with multiplicity two, and 40. Their reduced product is squarefree. The smooth quintic contributes one closed point. Consequently
$ m<=34+42=76, quad "rank" J(K)<=m-19<=57. $
]
The subtraction uses the principal divisors of ratios of lines, the lower-field evaluations and eight independent relations from the orbit. The count is insensitive to prospective lower or orbit points which fail to occur. The supplement gives the exact valuation matrices.
#sub[Why the subtraction is 19]
Let $k<=8$ and $a<=16$ count the remaining lower-root and exceptional orbit points. Start with $9+m+k+a$ generators. The line ratios supply 36 independent relations. The remaining units contribute at least $max(0,k-1)+max(0,a-8)$. Subtracting one for degree gives $m-19$ as an upper bound.
#br()
#top([2. The lower bound],[A residue computation that detects independent divisor classes.])
Let $H$ be the pole fibre of $u$ of degree 56. To each selected reduced divisor $D$ attach the degree-zero class $[56D-deg(D)H]$. The list has 34 labelled sums, 14 sums on coincidence lines away from the labelled centres and nine orbit sums. The last group includes two sums over branches at fifth-root nodes.
#sub[Why a relation would force a kernel]
If a multiple of a relation is principal, write its divisor as $"div"(f)$. Extend each observation derivation $delta$ by fixing $u$. In a local coordinate $u=a+t^e$ one has $delta t=-(delta a)/(e t^(e-1))$. Write $f=t^n g$ with $g(0) != 0$. Pair $(delta f)/f$ with every regular differential $omega=w(t) dif t$ and sum residues. At an unramified point this gives, up to common sign, $n(delta a)(omega/dif u)$. At simple ramification the contribution is
$ (delta a)/2 (n w'(0)+ (g'(0))/(g(0)) w(0)). $
The second coefficient is a free local variable shared by all directions. The fibre over infinity is fixed. Its column vanishes and the degree equation removes it at the end.
#tab((2.6fr,1fr,1fr),th[Residue test],th[Columns],th[Rank],
 [Two fifth-root sums],[845],[845],
 [Individual fifth-root branches],[879],[879],
 [Two separate septics on line 16],[880],[880])
#caption[All three matrices have 2,889 equations, from nine directions and 321 regular differentials. The 752 free variables comprise 750 smooth ramification points and two cusps.]
#sub[What transfers]
For the first test the remaining 93 columns comprise 70 individual marks and 23 sums. The equations lift using the adjoint basis, simple branch equations and the verified local motions. A nonzero maximal minor modulo 100003 stays nonzero over the function field. This proves independence before imposing Galois invariance. Taking the 34 orbit sums of the 70 marks gives $34+23=57$. The bound in Section 1 is attained.
#sub[An alternative list]
A second 845-column test replaces part of the list using the sum of the 750 smooth critical points. It retains all eleven three-label orbit sums. The matrix again has full column rank.
#br()
#top([3. The five extra classes],[Adjoining the square root of five accounts for every increase.])
The five gains come from distinct pairs of conjugate divisors. In each pair an orbit sum defined over $K$ separates into two sums. The difference supplies an additional direction.
#tab((2.65fr,1.25fr,1fr),th[Source],th[Degrees],th[Gain],
 [Tacnodes 035 and 247],[$2 arrow.r 1+1$],[2],
 [Period five on line 16],[$14 arrow.r 7+7$],[1],
 [Two order-five node sums],[$18 arrow.r 9+9$],[2])
#sub[Separating the two septics]
On $U_1=U_6$ translate the repeated value to zero. A simple lower root leads to the orbit $(-1,1,W,Z,T,-1,1)$. Transform the first five values projectively so the first three are $infinity,0,1$. The next two must be $phi,phi^2$, with $phi^2-phi-1=0$. Elimination gives two conjugate septics. Their norm is precisely the degree-14 factor in the certificate. The weighted trace using $phi$ separates their two columns. The determinant of this change of columns is a square root of five up to sign.
#sub[Excluding other splittings]
All factors after extension of constants of an irreducible arithmetic polynomial have equal degree. At the same rational prime and a fixed prime above it, one Frobenius element permutes these factors in the same way for every squarefree test row. For a cycle of length $k$ on factors of degree $b$, the root-cycle lengths are multiples of $k$ summing to $k b$. The verifier enumerates these possibilities, including all compatible allocations to factors. The earlier classification excludes further plane points of degree one.
#claim("Over algebraic constants")[
The equality-line count becomes $36+43=79$. The exceptional orbit list grows from 16 to 18. The unit argument now gives $79-17=62$. The 880-column test attains it over $K(sqrt(5))$.
]
At the two tacnodes the local branches are exchanged by conjugation. At each exceptional node the two limiting branches are distinguished by $lambda+lambda^(-1)$ for a primitive fifth root $lambda$. Both distinctions use the same quadratic field.
#br()
#top([4. Integral generation],[A different choice of two cuts removes the need to divide by two.])
Scale the two fields by $q(x_0)=1$ and $r(U_0)=1$. Normalize the denominator of the advancing projectivity at $z_0$ to be one. In these coordinates,
$ q(w)=1+a(w-x_0)+b(w-x_0)^2, $
$ r(w)=1+c(w-U_0)+d(w-U_0)^2, quad
 M(z)=(e+f(z-z_0))/(1+g(z-z_0)). $
These seven coefficients, together with $x_0,U_0,z_0$, identify the regular total chart with an open in affine ten-space. Its Picard group vanishes by factoriality and restriction of divisors. The same holds on the generic open by taking closures. The omitted closed points generate integrally.
#sub[Elimination with determinant one]
The line relations eliminate one fresh point per line with coefficient one. On line 25 eliminate the degree-40 point. At each surviving lower root the marked input is a free local coordinate and the field has a simple zero. Ratios of field evaluations thus identify the lower-root classes integrally modulo the previously retained classes. Choose cuts 3 and 4 instead of cuts 4 and 5. The eight remaining eliminations have determinant one, as checked by #raw("integral.py").
#tab((2fr,1fr,1fr),th[Picard generators],th[Over $K$],th[With $sqrt(5)$],
 [Hyperplane],[1],[1],[Labelled centres],[34],[36],
 [Other points on equality lines],[14],[15],[Orbit limits],[9],[11],[Total],[58],[63])
#sub[Torsion and descent]
In both columns the number of generators equals the rank. The kernel of the resulting surjection from a free abelian group has rank zero and is free, hence vanishes. Split off degree using a rational boundary point $O$. For each other generator use $[D-deg(D)O]$. This is an integral basis. Over the larger field 52 vectors are fixed and five pairs are exchanged. The five differences form a basis of the anti-invariants, so the constant quadratic twist by 5 has rank five. All other nonsquare rational constant twists have trivial group.
#br()
#top([5. Consequences for identification],[The arithmetic condition for a second explanation now has an explicit threshold.])
Write $L=k(x_0,dots,x_8)$ and let $L_n$ be the function field of the ordered product $X^n$ over $L$. A point of $J$ over $L_(n-1)(X)$ is a morphism from the complete curve into $J$. Evaluation at $O$ and the universal property of the Jacobian split off the group of endomorphisms. The accompanying infinitesimal calculation gives geometric endomorphism ring $ZZ$. Hence
$ J(L_n) ≅ J(L) ⊕ ZZ^n. $
#tab((2.6fr,1fr,1fr),th[Generic data],th[Rank],th[Points on $X$],
 [Rational constants, no mark],[57],[22],
 [One generic generating chain],[58],[23],
 [Two generic marks on one curve],[59],[24],
 [Constants containing $sqrt(5)$, no mark],[62],[26])
#caption[Only the last row uses enlarged constants. The point counts use rigidity of the complete curve. The unmarked points all belong to the boundary.]
#claim("Rational numerical inputs")[
Néron specialization gives rank at least 58 off a thin set of generating tuples. Under the indicated good-reduction theorem of Dogra, outside a density-zero set in the parameter boxes, a distinct rational regular rival requires specialized rank at least 59.
]
Rank 59 alone gives no construction of a competing chain. We have no frequency estimate for this rank jump. Proving that the collision set itself is thin is still an open question.
#sub[Guide to the evidence]
#text(size:10.6pt)[
Read #raw("RANK.md"), #raw("CONSTANTS.md"), #raw("INTEGRAL.md") and #raw("MARKS.md") in the archive. The earlier curve study supplies the geometric model, the branch lifts, adjoints, rigidity and boundary exclusions. The new finite tests and the proofs using them require separate evaluation. The external references below support the methods.

Earlier inputs: #link("https://doi.org/10.5281/zenodo.25724338")[Arithmetic Identifiability of Ordered Rational Difference Chains, v1.0.0] (DOI 10.5281/zenodo.25724338; concept DOI 10.5281/zenodo.25724337) and #link("https://doi.org/10.5281/zenodo.25724452")[Gonality, Rigidity and Rational Points for Ordered Difference Chains, v1.0.0] (DOI 10.5281/zenodo.25724452; concept DOI 10.5281/zenodo.25724451). Both are included unchanged under #raw("background/").
]
#v(3pt)
#sf([#link("https://www.jmilne.org/math/xnotes/JVs.pdf#page=19")[Milne, Jacobian Varieties, Prop. 6.1]   /   #link("https://arxiv.org/pdf/2206.04304#page=3")[Dogra, Theorem 1(1)]   /   #link("https://webspace.science.uu.nl/~looij101/AG2018.pdf")[Looijenga, Thm. 4.4.2] #linebreak() #link("https://journals.sns.it/index.php/annaliscienze/article/download/573/559/791")[André, On the Kodaira–Spencer map of Abelian schemes]   /   #link("https://arxiv.org/pdf/0909.0543")[Rauch formulas, §3.1]],sz:8.6pt)
