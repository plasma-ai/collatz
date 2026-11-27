---
name: theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/finite_bounds
title: "Finite quotient-core coefficient bounds"
desc: "A reverse-word recurrence and explicit integer error enclosures certify finite fixed-height and all-twist bounds without an asymptotic extrapolation."
tags: []
sources: []
created: "2026-10-25T02:00:00Z"
updated: 2026-10-25T02:14:24Z
---

# Finite quotient-core coefficient bounds

***

## Reverse-word recurrence

There is an efficient exact recurrence for this particular column. Fix
h and u. Reverse a word and write B_i for its reversed partial heights,
with B_0=0 and B_r=h. Direct multiplication gives

    u X_r/3^r = u 2^(-h) sum_(i=0)^(r-1) 2^(B_i)/3^(i+1) mod 1.

All powers of two with negative exponent are interpreted at the relevant
odd modulus. Put Z_0(0)=1, Z_0(s)=0 otherwise, and define

    v_(i,s)=e(-u 2^(s-h)/3^(i+1)),
    Z_(i+1)(t)=sum_(s<t) 2^(s-t) v_(i,s) Z_i(s).                 (P9)

Then Z_r(h)=c_r(h;u). In one row, the convolution satisfies

    R_t=(R_(t-1)+v_(i,t-1)Z_i(t-1))/2.

Thus all c_r(h;u), r<=R, need O(hR) arithmetic operations, rather than a
full 3^R-state distribution. This is an arithmetic-operation count;
integer precision and bit complexity grow with the requested certificate.
It does not assert any asymptotic cancellation in P9.

The exact tests in `evidence/util/fibers.py` compare 660 full
crossing residue histograms (16,388 original words), verify 3,069 reversed
word phases by modular integer arithmetic, and verify 4,080 dyadic gauge
identities by rational arithmetic. A further 165 small coefficient
comparisons agree with direct enumeration; those last comparisons use
floating arithmetic and are only implementation checks.

## Certified finite parameter sets

Use the actual E=7 family in
[[research/models_computation/tao_power_rate/overlap_continuation|the inherited-frequency construction]],
with L=6M-4, H=2L-5, N2=6M-2, D=floor(8M log_2 3)-4M-12,
k=D-11, and h=H-k. Here u=u_M is the least positive odd integer prime
to three with u>=3^N2/2^D. Set delta=3/100,
use the exact rational center r_bar=L-k(L-1)/(H-1), and test every integer
r in [ceil(r_bar-delta L),floor(r_bar+delta L)]. The family parameters are
computed with integers: floor(8M log_2 3) is the bit length of 3^(8M) minus
one. No floating logarithm chooses a frequency or a band endpoint.

`evidence/util/enclosures.py` certifies

    max_band |f^-_(r,h)(u_M)| < 2^(-floor(L/4))                  (P10)

for precisely M in {10,20,40,80,160,320}. There are 225 tested depths.
The listed decimal upper bounds are rounded upward; the executable calculation
constructs an exact rational bound for each coefficient and compares it with
the displayed power of two.

| M | L | h=H-k | bits in u_M | Tested depths | Upper bound for the band |
|---|---|---|---|---|---|
| 10 | 56 | 44 | 18 | 22..24 | 1.55e-7 |
| 20 | 116 | 77 | 27 | 37..43 | 9.30e-13 |
| 40 | 236 | 143 | 43 | 66..79 | 2.39e-22 |
| 80 | 476 | 276 | 76 | 125..153 | 1.83e-43 |
| 160 | 956 | 542 | 143 | 244..300 | 1.37e-84 |
| 320 | 1916 | 1073 | 275 | 481..595 | 4.19e-168 |

The actual all-twist obligation was also tested, rather than replacing it
entirely by the weaker endpoint question. For a fixed r, the forward word
recurrence computes all coefficients through T=4r in O(rT) arithmetic
operations. Its phase is applied AFTER the geometric convolution and is
e(-u 2^(-s)/3^(r-i)) at current prefix length i and new height s. Then

    sup_tau |Phi_r(u,tau)|
      <= sum_(s=r)^T |c_r(s;u)| + P(A_r>T),
    P(A_r>T)=2^(-T) sum_(j=0)^(r-1) binom(T,j).                 (P11)

The tail in P11 is exact. `evidence/util/twists.py` gives certified
coefficient enclosures, not a tau grid or a local maximum. It proves

    sup_tau |Phi_r(u_M,tau)| < 2^(-floor(r/8))                  (P12)

at all 59 tested pairs, with the following exact scope:

| M | Tested r | Largest certified upper bound on the tested set |
|---|---|---|
| 10 | every r=22..24 | 7.85e-6 |
| 20 | every r=37..43 | 2.12e-9 |
| 40 | every r=66..79 | 1.76e-16 |
| 80 | every r=125..153 | 1.01e-30 |
| 160 | r=244,272,300 | 5.25e-58 |
| 320 | r=481,538,595 | 5.20e-112 |

The last two rows do NOT cover their whole bands. The center here is the
conditional hypergeometric center; it differs by a bounded amount from
the iid-binomial center in CB_delta. The largest all-twist bounds for the
larger M are dominated by the height-4r tail; no optimal rate is claimed.
Direct enumeration of 10,036 words also checks 228 forward coefficient
enclosures using integer arithmetic and the stated phase-error bounds.

These computations test exponentially growing actual cores, not a fixed
list of small cores reduced at deeper conductors. They give no induction
in M, no certificate for an untested parameter, and no extrapolated
positive exponent. They refute none of the live asymptotic hypotheses.

## Integer enclosure argument

This error account is part of the result and must accompany the code if
it is retained. Let S=2^P. Approximate pi at scale 2^32 S using

    pi=16 atan(1/5)-4 atan(1/239).

The alternating series for atan has an explicit next-term remainder.
Each retained rational term is floored once; the number of terms bounds
the accumulated error in scale units. The identity for pi follows from
tan(4 atan(1/5))=120/119 and
tan(4 atan(1/5)-atan(1/239))=1, with that angle in (0,pi/2).

For a centered residue z modulo q, floor 2*pi*z/q at scale S. The
algorithm computes an explicit bound d on this angle's error, in units
1/S. In the present inputs d=2. All approximate angles have modulus <4.

For exp(-ix), compute its Taylor series through degree N with integer
fixed-point terms. The truncation degree is chosen by the exact test

    81*4^(N+1)*S < (N+1)!.

Since exp(4)<81, its tail has modulus <1/S. Each term recurrence incurs
error <1/S; the total propagation of any one such error is bounded by
exp(4)<81. Thus the phase approximation has modulus error at most

    R0/S,       R0=81N+1+d.

To accelerate evaluations, every sixteenth phase is recomputed this way.
Between them the phase is squared, with integer rounding in each complex
component. If an error is E<=1, squaring enlarges it by at most 3E+2/S.
Consequently a uniform error bound for all sixteen phases is

    epsilon=R/S,    R=3^15(R0+1)-1.                            (P13)

The code checks R<S and 2rR<=S for each completed coefficient depth r.
The exact phase-dressed geometric operator has l1 norm at most one,
and the exact coefficient row has l1 norm at most one. In the reverse
recurrence P9, rounding of a running geometric sum has total propagation
less than two. Hence, with h entries, the row-error recurrence is bounded
by

    E_(i+1) <= (1+epsilon)E_i + epsilon + 4h/S,
    E_r <= 2r(R+4h)/S.                                      (P14)

Here (1+epsilon)^r<=exp(1/2)<2. For the forward recurrence, rounding the
geometric sum and then the phase multiplication gives the valid bound

    E_r <= 2r(R+8T)/S.                                      (P15)

The extra factor in P15 uses epsilon<=1/2, already checked above. These
are errors for the WHOLE row in l1, so they also bound any single entry.
An integer square root, rounded upward, bounds the modulus of every
computed complex entry. Add P14 and divide by the exact probability
p_r(h) for P10; sum the moduli, add P15 and the exact tail for P11-P12.
All comparisons with powers of two use rational/integer arithmetic.

No floating library trigonometric value or floating tail probability
enters those inequalities. Floating word comparisons are implementation checks only; integer
enclosures warrant the displayed inequalities. This is an author-derived certificate
method, not an independent verification tier.
