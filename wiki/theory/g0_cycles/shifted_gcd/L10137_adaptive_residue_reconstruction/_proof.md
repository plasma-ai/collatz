---
name: theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/_proof
desc: "Proof of outgoing-height reconstruction, its exact cyclic scope and the failed naive threshold."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:41:39Z
---

# theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/_proof

For a rational with odd denominator, its residue modulo a power of two
means the numerator times the inverse denominator, in the usual least
nonnegative integer range. All indices below are cyclic.

Suppose

    2^e_i V_(i+1)=3V_i+d*t_i,
    Q_i is a power of two, 2^e_i divides Q_i, Q_i>3V_i+d*t_i.

Let R_i be the least residue modulo Q_i. If the V_i are ordinary integers,
then Q_i>V_i gives R_i=V_i, so every floor passes.

Conversely suppose R_i<=V_i at every phase. The integer
3R_i+d*t_i is divisible by 2^e_i, by reduction of the adjacent rational
row. Thus

    Z_i=(3R_i+d*t_i)/2^e_i

is a nonnegative integer at most V_(i+1). It is congruent to V_(i+1)
modulo Q_i/2^e_i. Both Q_i/2^e_i and Q_(i+1) exceed V_(i+1).
They are nested powers of two, and Z_i,R_(i+1) are integers in
[0,V_(i+1)] congruent modulo the smaller power. Consequently they
are equal. The R_i form the same complete cyclic affine itinerary.
Its assumed unique fixed point forces R_i=V_i throughout, proving
ordinary integrality.

This proof retains the closing equality and every adjacent integer
representative. It does not replace ordinary integers by a family of
2-adic or rational solutions. Positivity supplies the bounded interval.

## Computing a residue from a future context

Composing k actual future rows gives

    2^S V_(i+k)=3^k V_i+d*N_(i,k).

If Q_i divides 2^S, reduction gives

    R_i=[-d*3^(-k)*N_(i,k)] modulo Q_i.

Thus a finite future context whose exponent sum reaches the selected
precision computes exactly the residue of the closed rational value.
It does not determine whether its representative is below the real value.

## The naive threshold is false

For the primitive literal word (1,2,2), H=1 and trial d=1 give

    V=(14/5,21/5,17/5), Q=(4,8,4), R=(2,1,1).

Every Q_i>V_i and every R_i<=V_i, although none of these values is an
integer. This refutes the unrestricted naive lemma; it is outside the
H>=2 failure cells. The outgoing-height criterion rejects it.

## Exact relation to the target

For a positive literal word use the normalization of L2731:
D=2^E-3^K>0, V_i=d*N_i/D, d0=D/gcd(D,N_i). The composed multiplier
is 3^K/2^E<1, so uniqueness holds. Ordinary trial closure is exactly
d0|d. A trial with odd d<M=2^H-1 prime to three passes all the
outgoing-height floors precisely when d0|d. Such a trial exists
precisely when d0<M. L10136 already covers non-high words; any failure
is high and has minimum greater than one. Hence uniform rejection on
the remaining domain is equivalent to the original bound, not a
proved weaker supplier.

## Controls and scope

The reconstruction statement characterizes integrality; it cannot
exclude an existing ordinary cycle. Its positive-intercept form is
not a theorem excluding 3x-1 cycles. Changing the multiplier requires
changing the rows and the normalizing quantities. The local tests
preserve the unit, denominator-5, denominator-13, denominator-47 and
denominator-59 clearings. The nonclosed (3,5) prefix has no closing
fixed point to which this criterion can be applied.

The countermodels on the companion pages are high positive literal
cycles. Their trial values are nonordinary. They establish only the
stated failures of fixed floors and minimum selection.
