# Index of the degree-corrected rank witnesses

Use the 57 or 62 degree-corrected classes in the main choice of `RANK.md`, with the indicated five pairs separated in the second case. The index of these classes in the full degree-zero group of rank $r$ is exactly
$$
 2\cdot 56^{r-1}.
$$
This refers to the main cut-4 and cut-5 choice, excluding the alternative test with the ramification divisor.

Indeed, the integral Picard basis uses cuts 3 and 4. All other retained generators agree with the rank witnesses before degree correction and after adjoining $H$. Modulo the other common generators the first eight unit relations of `INTEGRAL.md` express the cut-5 class as an integer multiple of the cut-3 class. Cramer's rule gives the absolute value of this multiple as $2/1$ by the two verified minors. Row permutations affect only the sign. Terms for absent classes are zero in these equations and the computation still holds. Thus replacing cut 3 by cut 5 gives a free subgroup of index two in the full Picard group.

Inside this subgroup take $O$ of degree one as in `INTEGRAL.md`. Write $h=H-56O$. A basis for its degree-zero kernel consists of $h$ and $D-\deg(D)O$ for all its basis elements $D$ other than $H,O$. This kernel has index two in the full degree-zero group since $O$ splits degree in both groups. The witness attached to $O$ is $-h$. Subtracting integer multiples of this witness from the others leaves $56(D-\deg(D)O)$. There are $r-1$ such vectors, proving the formula.
