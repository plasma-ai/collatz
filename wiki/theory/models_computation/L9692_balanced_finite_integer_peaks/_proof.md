---
name: theory/models_computation/L9692_balanced_finite_integer_peaks/_proof
title: "Proof of L9692"
desc: "Strict homogeneous peak inequalities survive along arbitrarily large representatives of one exact native cylinder."
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Proof of L9692

Fix $L\geq1$ and write $\alpha=\log_2 3$. For the finitely many
$1\leq k\leq L$, none of $k\alpha$ is integral. Choose a rational
$\theta>\alpha$ sufficiently close to it, and less than two, that
the floors and ceilings of all these multiples are unchanged. Put

$$
e_j=\lceil(j+1)\theta\rceil-\lceil j\theta\rceil,
\qquad -L\leq j<L.
$$

These letters lie in $\{1,2\}$ and form a balanced mechanical factor:
any two factors of a given length have sums differing by at most one.

The labels along the prescribed branches are affine functions of the
initial label. Relative to the central label, the homogeneous ratio
at a later position j is

$$
3^j/2^{\lceil j\theta\rceil}<1 \quad (1\leq j\leq L),
$$

and the ratio at position $-k$ is

$$
2^{\lfloor k\theta\rfloor}/3^k<1 \quad (1\leq k\leq L).
$$

The floor and ceiling choice gives both strict inequalities. Consequently
the central affine label has greater slope, as a function of the initial
label, than any other label on the finite path. Above a finite bound it
is strictly largest. Every label is positive above another finite bound.

It remains to impose the exact integer dynamics. Let w be the whole
word, n its length, E its sum, and $N_w$ its numerator. Its native
cylinder is the odd residue class

$$
x_{-L}\equiv(2^E-N_w)(3^n)^{-1}\pmod{2^{E+1}}.
$$

This makes $F_w(x_{-L})$ odd in the 2-adic integers. To see that
every intermediate branch is native, use
$N_{(a,v)}=3^{|v|}+2^aN_v$. The full congruence first forces
$3x_{-L}+1$ to be divisible by $2^a$. The remaining relation, reduced
modulo two, makes its quotient odd. Induct on the remaining word.
Equivalently the successive 2-adic quotients are ordinary integers
because their only possible denominators are powers of two.

There are arbitrarily large positive representatives of the cylinder.
Choose one exceeding all the affine bounds. The resulting path is
positive, ordinary and native, with its unique largest label at the
center. All unhalved productions are $3x_j+1$ and every following
halving is smaller, so its whole maximum is $3x_0+1$.

For example,

$$
(2553,1915,2873,2155,3233,2425,1819,2729,2047)
$$

has exponent word $(2,1,2,1,2,2,1,2)$ and whole maximum 9700.
The two endpoints are different; neither this example nor the argument
asserts a closed integer cycle.
