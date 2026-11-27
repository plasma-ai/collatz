---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/primitive_repairs
desc: "Exact failures of reduced-height congruences, reversal exchanges and companion constructions, with the complete H31 sum-floor profile."
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/primitive_repairs

***

The source domain is one primitive positive ordinary forcing-one return,
constant H, both actual conductors, the entire inverse grid and original
globally least rank. No example below is a counterexample to E_min. The
conclusion remains open: after q_M|K_i, exclude q_D|J_i in the primitive
sum branch or construct a lower-rank ordinary word.

## Sum-denominator reduction

Write delta=den(z), 2^H=-1 mod delta, and N_i=delta*z_i. Since N_i
is prime to delta, the homogeneous reduction is

    2^alpha_i N_(i+1)=3N_i mod delta.

Writing alpha_i=q_i H+r_i, 1<=r_i<=H, gives

    2^r_i N_(i+1)=(-1)^q_i 3N_i mod delta.

Multiplying around the same word gives exactly delta|(2^a-3^t).
Neither the term for the actual difference denominator nor any inverse
grid integer appears. This is an identity, not a new constraint on d.
The H2 sum cycle (19/5,31/5,49/5) illustrates the identity while its
paired difference denominator is 59. It is only a scope illustration;
the proof that the returned congruence is the old one is algebraic for
all H. A repair retaining the missing carries is the original complete
conductor problem; no new implication was extracted from this reduction.

## Reversal-set exchange, with the full grid retained in the test

For the same sum word, toggling two reversals changes E-O by twice the
signed intervening arc. A new integral W needs that change to vanish
modulo the *complete* remaining difference conductor. The original grid
does not assert this.

An exact closed ordinary changed-forcing countercontrol has H=3,
beta=(4,6,5), f=30678317, and all three positions reversed. Its oriented
pairs are

    (7783025,166631), (15589105,422089), (3993073,151261).

They obey the full source, every inverse grid and the primitive literal
word. Deleting the first two reversals keeps every sum but produces pairs

    (40486693/5,636709/5),
    (17178229/5,9706357/5),
    (3201973/5,2851729/5).

The signed numerators are 985 and 1081; the arc is 48, and the remaining
conductor is 5. Thus the original residue is zero, the new one is one.
This refutes automatic exchange from the grid in the general algebraic
domain. It does not refute a forcing-one theorem using additional source
information.

There is also a forcing-one test on the actual difference domain. Let
gamma be the held H31 one-reversal word, X=2^a, Y=3^t and G=Y/X<2^-100.
Three copies, each terminally reversed, retain W=1. Keep only the last
of those three reversals. The exact new difference is

    W_new=(1+G+G^2)/(1-G+G^2),     1<W_new<2.

It is not integral. This retains the literal height divisor and the
original actual difference integrality, but the starting repeated
presentation has a shorter primitive rank and nonintegral sum. It is
therefore a countertest to the proposed automatic transfer, not to the
target domain. Both tests point to the same missing arc divisibility.

## Source-floor test on every H31 phase

The suggestion that the known W-integral example has S<B+1 throughout
is false. An exact traversal of all 11545611 normal edges gives
3264955 half phases with S<B+1 and 8280656 with S>B+1. The first phase
above is 16; its magnitude is 4251920573 and prefix exponent total 31.
The maximum magnitude is 4948022932601471, at phase 1296977. The total
exponent is 23091106, the final exponent 32 and the earlier maximum 24.

For the calculation, at the initial W=1,

    S_0=(B+1)/c*(1+G)/(1-G).

At normal phase i>0, W_i=-Y_i and mu_i=3^i/2^A_i, so cancellation of
the forcing gives the exact formula

    S_i/(B+1)=(Y_i+2*mu_i/(1-G))/c.

The checker proves the correction is strictly between zero and two at
every phase. It uses 3^3<2^5 and 5i-3A_i<=-3, or an exact rational
prefix check; the largest prefix mu needing that check is 3/4. Since
Y_i,c are odd and Y_i!=c, the sign is determined by Y_i-c. There is no
floating-point classification. The base S is between one and two and
is below B+1. The surviving assertion would have to force *some* small
ordinary phase on every eligible full source. This test supplies no such
uniform theorem and no new SC example in the guarded residual.

## A companion intended to supply the missing second copy

One attempt to use repeated-row packing creates a second row
over the primitive sum by reflection W -> -W. That fails before any
analytic estimate: its inverse pair is (B*sigma,l/B). The first value
is even and the second is nonintegral for odd l and H>0. Thus the
companion is not an ordinary odd source.

A minimal grid repair is to reflect the odd smaller phase about an
integer center. Put z=S/(B+1), k=floor(z/2),

    sigma_star=2k-sigma,  l_star=S-B*sigma_star.

This preserves S and oddness where the positive cone survives. It does
not transport the prescribed word. At the required literal forcing-one
window (213,35)->(5,53), H=3, S=493, it gives (341,19). Its actual
successors are (1,29), with exponents (10,1), instead of the required
normal pair (4,4) or reversed pair (7,1). The second corrected pair at
the next source sum would be (53,5), so the corrected path does not close
even this window. This is a local counterexample to the rounding map's
transport assertion, not a global-cycle obstruction.

The full repair would need an integer choice of centers at every phase
that realizes a new closed admissible row and reduces original rank.
For example, at a normal step with the old and new flags both normal,
substitution forces 2^alpha*k_next=3k+1. At changed flags the full S,W
remain in the center equation. There is no automatic choice of centers
from integrality of the old row. Calling that choice a rounding theorem
would assume the new ordinary orbit that the operation was meant to
construct. No such supplier was established here.

## Standing and post-mortem

The reduced-height modular formula is proved, but adds no condition.
Automatic exchange from the grid, a uniformly small H31 sum, and the
naive and rounded companion transports are false at the precise scopes
above. The forcing-one, globally least, complete-conductor assertion is
still unknown; the controls do not refute it. No strictly weaker K
classification follows.

The main gap remains open. The tests identify why these attempts fail:
the modular reduction loses the carries, the exchange changes an unchecked
whole signed sum, and the companion fails the ordinary odd grid or exact
word transport. Retrying one of them needs a new identity carrying the
complete conductor, not another local bound or finite modulus. The repeated-row packing theorem is a uniform necessary condition, but
it cannot be imported into this branch without two *distinct ordinary*
copies sharing the same sum word. These operations supply no construction of that missing companion.


The [local evidence](evidence/_index.md) reconstructs the forcing control, the rounded companion, all named changed-map cycles and the complete H31 profile. The three-copy H31 formula is the displayed algebraic consequence, not a claimed new ordinary source.
