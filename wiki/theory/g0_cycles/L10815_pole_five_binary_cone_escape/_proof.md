---
name: theory/g0_cycles/L10815_pole_five_binary_cone_escape/_proof
desc: "A cyclic carry product forces a violated binary-cone facet, while full determinant admission supplies integer target cycles."
tags: []
sources: []
created: 2026-10-28T23:49:45Z
updated: 2026-10-28T23:49:45Z
---

# theory/g0_cycles/L10815_pole_five_binary_cone_escape/_proof

***

Write b=A-K for the number of twos and O=2K-A for the number of ones.
Both are positive. Extend B by B_(i+K)=B_i+A, so that Y^K=2^A and
(Y^jW)_i=2^B_(i+j). The finite geometric sum gives

    (Y-2)H=EW,  E=2^b-1.

Since B_(i+j)>=i+j, every coordinate of 2H is integral. For a positive
integer source at forcing c, its scaled coordinates satisfy (Y-3)C=cW.
Consequently Z=6H-2EW and Q=4EC-6cH are integral, and

    (Y-3)Q=cZ.

To prove positivity put r_i=2H_i/(EW_i)-1. The identity for H yields

    r_(i+1)=r_i+1 if e_i=1,
    r_(i+1)=r_i/2 if e_i=2.

The composed map has slope 2^(-b)<1 and a positive constant term.
Its unique cyclic solution is strictly positive at every phase. Therefore

    Z_i=EW_i(1+3r_i)>0.

The inverse

    (Y-3)^(-1)=D^(-1) sum_(j=0)^(K-1)3^(K-1-j)Y^j

has nonnegative entries and sends positive vectors to positive vectors.
Thus Q=c(Y-3)^(-1)Z>0.

Multiplying successive r ratios around the cycle gives

    product_(i:e_i=1)(1+1/r_i)=2^b.

Since 3^7>2^11 and 2^A>3^K, one has 7A>11K, or 3b>4O.
If r_i>=2/3 at every old one, the last product instead implies

    2^(3b)<=(125/8)^O<16^O=2^(4O),

which is impossible. Choose an old-one phase j with r_j<2/3. At that
phase the literal prefix ratio is two and the carry increases by one, so

    (YZ)_j/Z_j=2(4+3r_j)/(1+3r_j)>4.

Every binary literal vector T obeys (YT)_j<=4T_j. Linearity implies
that any nonnegative literal decomposition of Z has a positive-weight
component violating this inequality. Its j-th letter is at least three.

For any K-letter target f with total A,

    sum_i(f_i-1)=b.

A letter at least three leaves at most b-1 letters greater than one.
If f is primitive, its first rank coordinate is b and its second is less
than b, the second coordinate of the primitive binary source. If f is a
q-fold repetition with q>1, its primitive first coordinate is b/q<b.
Thus the forced component always has smaller primitive rank.

It remains to justify the admission clause using the entire determinant.
For any positive word f its closed point is y_0=c*rho(f)/D>0.
For the cyclic rotation f' of f the exact numerator identity is

    2^f_0 rho(f')=3rho(f)+D.

The odd number D is coprime to every power of two, so D|c*rho(f)
propagates to every rotation. Each y_i is therefore a positive integer.
The numerators rho(f_i,...), c and D are odd, so every y_i is odd and
the displayed rows have the exact valuations f_i. This proves the actual
closed integer orbit, rather than only an integral scaled cofactor.

At c=1 the base odd cycle has only exponent two in every presentation.
Our counts A<2K exclude that presentation. Hence the forced component is
nontrivial. The conclusion is conditional on a fully admitted literal
decomposition; the argument does not construct one.

The native 3x-1 cycles have a different forcing sign and determinant sign;
the native 5x+1 cycles change the multiplier and are not binary. They do
not satisfy the hypotheses used in the count inequality and positive
inverse. The retained exact evidence checks these controls, the positive
base cycle and the negative 3x+1 cycles with their actual signs. No
maximum-decrease assertion is made for a mixture component.
