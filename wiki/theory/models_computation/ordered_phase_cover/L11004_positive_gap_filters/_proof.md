---
name: theory/models_computation/ordered_phase_cover/L11004_positive_gap_filters/_proof
desc: "Proof with full original conductor, exact hypotheses and control scope."
tags: []
sources: []
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:37:55Z
---

# theory/models_computation/ordered_phase_cover/L11004_positive_gap_filters/_proof

***

## Positive correlated gaps

The actual fixed-order hypothesis is essential here. It is supplied for
ordinary M<8h and for the stated good rational cells by [[theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover/_index|L10995]];
it is not assumed for arbitrary sources. Put t=A-r. Multiplication by
Y^t implements the complete effective successor, including its factor
one-half at the seam. Thus

\[
(2-3Y^t)U=Y^tP.
\]

Set G=(1-Y)U. Its zeroth coefficient is U_0-U_(r-1)/2>0;
every other coefficient is U_q-U_(q-1)>0. Twisted convolution has only
positive weights, one or one-half. Hence V=GR has every coefficient
strictly positive for every nonzero R>=0. Commutativity gives

\[
(2-3Y^t)V=Y^tH,\qquad H=P(1-Y)R.
\]

At time j the effective exponent is
b_j=floor((j+1)A/r)-floor(jA/r). Iterating the displayed native
recurrence for exactly r steps from time s gives

\[
D V_{As\bmod r}=
 \sum_{d=0}^{r-1}3^{r-1-d}
 2^{\lfloor(s+d)A/r\rfloor-\lfloor sA/r\rfloor}
 H_{A(s+d)\bmod r}.
\]

If H vanishes outside [s,s+ell], the right side is
3^(r-1-ell)N, with N the same sum restricted to 0<=d<=ell and
power 3^(ell-d). This proves strict nonvanishing. The proof retains all
correlated phases and the exact input; spatial nonzero alone would not
suffice.

## Original integrality and size

For the full-modulus root Y, [[theory/models_computation/ordered_phase_cover/L10999_coupled_conductor_filters/_index|L10999]] gives
C_0=3^(r-1)P(Y) modulo D. Compression is a unit multiple of H(Y).
Consequently original integrality D|C_0 implies D|N after clearing
only a power of two. A filter Q need not be a unit, so there is no
general equality of gcds for this multiplication.

After clearing H to integer coefficients, let B=sum_q |H_q|. The floor
estimate gives |N|<2B*3^ell*2^delta. The qualified [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] estimate,
with the normalization and source standing detailed in
[[theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_index|the sparse endpoint proof]], gives
N/D<1046B r^(133/10)/3^(r-ell). This proves the criterion.
Stripping only powers of two and three from a nonzero N can improve
the direct certificate, since both are units modulo the same D.

## Restricted signed filters and wider fixed-order labels

For Q=sum q_iY^i, put S=sum q_i. The unique solution of
(1-Y)R=Q has R_i=S+sum_(j<=i)q_j. In particular when S=0,
nonnegative prefix sums prove nonvanishing. For equal-size subset
differences this is exactly dominance of the two ordered subsets.
No theorem here supplies such a collision in every cancellation kernel.

If an actual fixed-order source has 0<=k_q<=K, take R=1 and clear
2^(K+1) from (1-Y)P. If s is its support size, its l1 norm B is at
most 2^(K+1)s. The criterion applies with its actual largest temporal
gap. This includes K<=2 for M<8h. Unlike the signed-unit endpoint
proof, positivity remains valid when a boundary coefficient is divisible
by three. Arbitrary K gives no uniform cost bound.

## Exact tests and failed descent

The shared replay checks 39 positive filters, including candidates that
fail the size bound, and positive cumulative certificates for both full
306-phase witnesses. The latter retain original gcds one and 929,
have l1(Q)=3089 and 493, and cancel 24 consecutive times. A separate
dense band source admits indicator R of weights one and ten cancelling
12 and 24 times; those Q have coefficients in {-1,0,1} and sum zero.
These are finite constructions, not uniform existence bounds.

Positive filtered phases are not automatically a smaller ordinary unit
cycle. The normalized rational 19/5 example has
G=(7,11,13)/10. In temporal order its cleared vector is (7,13,11),
with effective exponents (1,2,2); its forcing is (5,5,-5), not (1,1,1).
This refutes the unrestricted denominator-clearing descent shortcut.
The native negative-offset and multiplier-five controls are reconstructed
without changing their offset, multiplier, or unit condition, and none
passes a strict ordinary exclusion test.
