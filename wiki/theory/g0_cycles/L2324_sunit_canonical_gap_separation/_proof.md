---
name: theory/g0_cycles/L2324_sunit_canonical_gap_separation/_proof
desc: "Restricted asymptotic canonical-gap separation from a relative S-unit bound, with actual divisors and vanishing subsums retained."
tags: []
sources: ["evertse_1984_sums_of_s_units"]
created: "2026-10-27T18:38:32Z"
updated: 2026-10-27T18:42:13Z
---

# theory/g0_cycles/L2324_sunit_canonical_gap_separation/_proof

***

## Published premise and exact specialization

The external premise is Evertse, *On sums of S-units and linear
recurrences* (1984), Theorem 2, printed page 228, display (14), at the
standing recorded on the
[[../library/evertse_1984_sums_of_s_units/_index|source card]]. Its statement
and the vector-height convention on page 226 are the inputs; its proof
is imported, not reconstructed here. This is a published theorem, not
an assumption that an unexamined preprint is correct.

For every epsilon>0 and fixed N, the specialization to Q,
S={infinity,2,3} and T={infinity} gives c_(epsilon,N)>0 such that

```text
|sum_j z_j| >= c_(epsilon,N)*max_j|z_j|*Q^(-epsilon)       (SU)
```

for at most N signed units z_j=+/-2^a*3^b, provided there is no nonempty
zero subsum. Here Q is the projective height of their coordinate vector.
To see the specialization, multiply all coordinates by one positive
2,3-unit to obtain primitive integer coordinates y_j. The product of the
S-adic absolute values of each coordinate is one. The maximum absolute
coordinate and projective height both equal Q. Display (14) gives
|sum y_j|>=c*Q^(1-epsilon). Rescale and take the minimum of the finitely
many constants for one through N terms. A one-term sum also satisfies
the bound directly. No effective c or usable numerical onset is supplied.

The no-zero-subsum hypothesis is essential. The relevant Q is that of the
surviving coordinates, not the height of their sum, a two-sign regrouping,
or a source state.

## Actual canonical coefficients and their unit expansion

Use the literal source and normalization of
[[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322]], and the
PS law of [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317]].
For two nonzero original canonical forms set

```text
s_i=v2(D*T_i),  t_i=v3(D*T_i),
u_i=sign(T_i)*2^(-s_i)*3^(-t_i),
Z=u_1*T_1-u_2*T_2=R*x_r+C,
h=floor(log2 xmin),
W=max_(active labels t) floor(log2 x_t)-h,
V=max_i(s_i+t_i*log2 3).
```

All quantities are realized on one source; no independence of heights,
signs or valuations is assumed. Inactive presentation labels do not
contribute to W.

For a triangle with three different heights, take its maximum height
as phase and write the weights as 2^a_j with min a_j=0. Its actual
primitive divisor is

```text
g=gcd_j(2^a_j-1)=2^d-1,   d=gcd_j a_j.
```

The equality follows from gcd(2^a-1,2^b-1)=2^gcd(a,b)-1. Its coefficients
are differences of two powers of two divided by g. A triangle with only
two active coefficients is reduced first to its primitive pair (+1,-1).
Its third presentation label may be arbitrarily high and supplies no
clearing divisor. For the all-equal-height fallback (1,-2,1), take g=1.
Let G=g_1*g_2 for these remaining divisors. Then 1<=G<=2^(2W).

Multiplying R by G gives at most 24 signed pure 2,3-unit terms. Each of
the at most six original label terms is a difference of two powers of
two times the other divisor 2^d-1, hence at most four units. If that
divisor equals one, use the single multiplier one. Primitive pairs and
fallback vectors need no more terms. This expansion uses the actual
primitive coefficients; it does not introduce a new legal selector.

If R!=0, remove nonempty zero subsums until none remains. The residual
is nonempty and still sums to G*R. Write Q for its projective height and
M for its largest absolute term divided by G. Equation (SU), with N=24,
gives

```text
|R| >= c_epsilon*M*Q^(-epsilon).                       (RS)
```

This deletion is only in the leading coefficient. Keep the complete
original affine constant C in Z. A removed leading group may represent
a nonzero constant form. For example, on the retained K=15601,E=24727,
input-1 source,

```text
T_1=x_14+6*x_28-7*x_38,     (s_1,t_1)=(5,2),
T_2=x_15+2*x_21-3*x_34,    (s_2,t_2)=(3,3)
```

form an actual close gap. At r=14, the leading units
-2^(-4)*3^(-2) and +2^(-4)*3^(-2) cancel, but their combined affine
constant is 1/432. The whole expression has
R=-10865395/6597069766656 and C=666458629325/6597069766656.
Discarding the constant would change the gap.

## Uniform valley geometry

Positive corrections to the homogeneous recurrence give, on every
once-unrolled arc,

```text
x_t=P_(r,t)*x_r*2^(epsilon_(r,t)),
0<=epsilon_(r,t)<=Lambda<1,   P_(r,t)*x_r>=x_t/2.        (PC)
```

Indeed the sum of all log2(1+1/(3x_i)) over the cycle is Lambda, and the
arc uses a subset of its nonnegative summands.

All active labels of height at most h+W lie on a valley arc of length
L<=16W+64. Here is a coarse bound sufficient for the claim. At row 4j+p
of the climb, its partial multiplier is at least 3/8. Thus

```text
x_(4j+p)>=(3/8)*(81/64)^j*x0>=(3/8)*(81/64)^j*xmin.
```

Since (81/64)^3>2, any such label with
x_t<2^(W+1)*xmin occurs before row 12W+39. From a descent label to x0,
let m be the number of complete remaining descent blocks. The partial
descent multiplier is at most one, and the closing multiplier at most
9/4. Equation (PC) therefore implies

```text
x_t >= (2/9)*(64/9)^m*x0 >= (2/9)*4^m*xmin.
```

Thus m<W/2+2, and at most W+8 rows remain after that label, including
partial and closing rows. Closing labels already lie in this portion.
The two portions form one cyclic valley arc of length less than 13W+47.
If they cover the circle, K is no larger than their combined length.
The stated 16W+64 bound includes endpoints in either case.

Choose r as its first active label and S as the exponent sum to its last
one. Each PS exponent is at most six, so S<=6L. Every unit in the full
expansion has the form

```text
+/-2^(a-s_i-A_(r,t))*3^((t-r)-t_i),   0<=a<=2W+1.
```

The extra one covers the coefficient -2 of a fallback. Subtract the
minimum two-exponent and minimum three-exponent in any surviving subset
to obtain primitive integer coordinates. Their largest absolute value Q
satisfies

```text
log2 Q <= 2W+1+(6+log2 3)*L+2V
       <= 130W+513+2V.                                 (QH)
```

The coefficient power 2^a before actual normalization is at least one.
Even if every largest term disappears, (PC) gives

```text
M*x_r >= 2^(h-1-V)/G >= 2^(h-1-V-2W).                  (AM)
```

All active states are below 2^(W+1)*xmin, and every actual canonical
coefficient has absolute value at most 2^(W+1), including fallbacks.
L2322's whole-constant estimate therefore gives

```text
|C|<=3200*2^(2W),   |C|+2<=2^(12+2W).                  (AC)
```

These estimates are uniform in the period and block choices. Inactive
labels never enter the valley length or clearing bound.

## Separation without a nondegeneracy assumption

Fix a,b>=0 with b+4a<1, and suppose W<=a*h and V<=b*h. An alias R=0 has
gap zero or at least two by L2322. For R!=0, use a zero-subsum-free
residual as above, and put mu=1-b-4a>0. For h>=1, (QH) bounds log2 Q by
(130a+2b+513)*h. Choose epsilon>0 with
epsilon*(130a+2b+513)<=mu/4. Combining (RS) and (AM) gives

```text
|R|*x_r >= (c_epsilon/2)*2^((1-b-2a-mu/4)*h)
        = (c_epsilon/2)*2^((2a+3mu/4)*h).
```

For sufficiently large h this exceeds 2^(12+2a*h)>=|C|+2, contradicting
|R*x_r+C|<2. The threshold depends on a,b and the published S-unit
constants, but not on the source or actual canonical recipe.

In particular, take a=1/8 and b=1/4. Eventually any distinct close gap
whose active labels all have height at most h+h/8 must satisfy V>h/4.
This is an asymptotic restricted necessary normalization cost, not a
finite or unrestricted statement about every close gap.

## Stronger estimate when leading amplitude survives

Let B_u=max_(i,t)|u_i*c_(i,t)|, and let theta be the largest surviving
unit divided by the largest unit of the full expansion. At most four
expansion terms belong to one original label term. The triangle
inequality for that label's expansion and (PC) imply

```text
max_(full terms)|z_j|*x_r/G >= B_u*2^h/8.
```

Keeping normalized coefficients in L2322's offset estimate also gives
|C|<=1600*B_u*2^W. Consequently

```text
|Z| >= B_u*((c_epsilon/8)*theta*2^h*Q^(-epsilon)
                         -1600*2^W).                  (QA)
```

There is at least one nonzero integer coefficient, so B_u>=2^(-V).
Fix a,b,d>=0 with a+d<1 and b+d<1. Suppose W<=a*h, V<=b*h and a
zero-subsum-free residual can be chosen with theta>=2^(-d*h).
Choose epsilon so that its loss from (QH) is less than both
1-d-a and 1-d-b. The bracket in (QA) is then eventually positive,
and the complete lower bound tends to infinity. No distinct gap below
two remains. If the full expansion has no nonempty zero subsum, theta=1,
so any fixed a<1 and b<1 are allowed independently. A fixed positive
surviving fraction has the same eventual consequence, by taking an
arbitrarily small positive d.

No uniform lower bound on theta is asserted. Removing a leading relation
does not permit its affine constant to be removed.

## Scope and verification

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/finite_tests|finite tests]]
check the exact expansions and the geometry/height/amplitude inequalities
on five named witnesses and all 1691 close gaps in the declared windows.
Of those windows' expansions, 152 contain a zero subsum. The stated
removal loses a largest term in 41 cases and removes a nonzero affine
constant in 112 cases. Those are properties of that procedure, not all
possible choices. They explain the need for (AM) and for keeping C.

Verification: complete author argument conditional on the published
Theorem 2, tier 0. Its proof and ineffective constants are not verified
by the finite replay. No finite cutoff, probability estimate for realized
normalizations, all-height avoidance, or L526 conclusion is claimed.

The S-unit inequality itself is arithmetic, while the valley and offset
estimates use the positive 3x+1 correction and multipliers 81/64 and
9/64. They have not been asserted for the 3x-1 or 5x+1 control laws.
Rational sources remain rational throughout; integrality is used only
in the separate integer-norm obstruction to a supplier certificate.
