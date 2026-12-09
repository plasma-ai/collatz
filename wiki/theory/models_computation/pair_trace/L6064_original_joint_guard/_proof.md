---
name: theory/models_computation/pair_trace/L6064_original_joint_guard/_proof
desc: "Proof and exact scope of L6064."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L6064_original_joint_guard/_proof

***

## Pulling the endpoint guard back to the original integer

Fix an actual original word of length t, odd count O and carry C, so

    2^t y=3^O n+C.                                             (1)

The endpoint condition y=a modulo 3^P is equivalent to
3^O n=2^t a-C modulo 3^P. If P<=O it imposes compatibility
2^t a=C modulo 3^P and no new ternary condition on n. If P>O,
compatibility modulo 3^O is necessary, and the remaining condition is

    n=(2^t a-C)/3^O modulo 3^(P-O).                            (2)

An actual additional u future binary symbols, together with the old
word, select one n modulo 2^(t+u). This is the parity-word bijection:
at each step the odd multiplier is invertible modulo powers of two,
so each prescribed parity determines the next input bit uniquely.
(This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
Combining with (2), the compatible joint source cylinder has modulus

    2^(t+u) 3^max(P-O,0).                                     (3)

This is a CRT identity, not an independence or incidence assertion.
If 2^(t+u)>n, the least positive original binary representative is
already n. The ternary constraint tests that same integer; it does
not produce another source in a fixed original interval.

Every proposed incoming head (M,P,C_v) still requires

    2^M y-C_v=3^P m, m a positive integer,
    gamma=3^(P-O)2^(t-M)>1.                                   (4)

If (h,Q,C_a) is prepended, its entire numerator is

    2^(h+M)y-2^h C_v-3^P C_a,                                 (5)

and must be positive and divisible by 3^(P+Q). Any unit-source
condition requires its separate exact valuation. Removing the past
conductor in (2) never licenses removing the full conductor in (5).

## A complete finite source screen

Write A_t=3^O/2^t and J_t=(x_t+1)/A_t. An odd step preserves J;
an even step increases it by 1/A_t. The same identity on an incoming
head of clock W gives W(m+1)<=y+1, or gamma(m+1)<=J_t.
Consequently every gaining source through a fixed horizon H lies in
the finite pool 1,...,ceil(J_H)-1. This pool is conservative; no
incoming length, count or excursion cutoff is imposed.

All sources in 1,...,30 for n=27,H=59 and in 1,...,51329 for
n=51327,H=21 resolve to the explicit 1,2 cycle. Full source equations
give the first gains at 59 and 21, respectively. At 27 the endpoint
is 23 and there are the one-symbol head from 15 and the empty head
from 23. At 51327 the first heads are precisely

    30831 --111101--> 117065, gamma=32768/19683,
    46247 --11101--> 117065, gamma=65536/59049.

To test window uniqueness, choose the explicitly auxiliary finite label
L*=J_H+1/A_H. Then R_t*=L*A_t-x_t>1 for t<=H. With U_t=ceil(R_t*)
and 2^u>U_t-1, the interval [L*A_t-U_t,L*A_t-1] contains exactly
the actual y in its binary class. This happens at every tested time,
including all the times without a gain. The label is not the real
completion of either convergent orbit.

In particular, for actual 27 at t=58,y=46, set L*=48/A_58,U=2,u=2.
The window [46,47] has one member in the binary class 2 modulo 4
and its actual ternary class, but no strict gain. Thus local uniqueness
does not imply gain under these finite premises. It does not refute an
eventual statement requiring a true minimum-completion divergent source.

## Scope, conductor growth and controls

An incoming head with P odd symbols has clock at most (3/2)^P.
On any original with A_t->infinity, a gain therefore needs
P>log(A_t)/log(3/2). A fixed incoming conductor cannot supply late
gains. Allowing growing P leaves the actual source constraint (2);
the missing deterministic incidence estimate is not furnished by CRT.

Starts 27 and 31 differ modulo 8 and modulo 3, but T^3(27)=31.
Endpoint cells can therefore coincide asynchronously. Preserve original
source, time and clock rather than demanding permanent separation of
endpoint cells. Their literal descent/majorant-rejection times are
(59,65) and (56,62), as in the original survivor evidence.

On 3x-1, the same-source cycle 5 --110--> 5 has carry -5 and
clock 9/8>1. Its smaller-source JOIN fails: sources 1,...,4 resolve
without meeting 5,7,10. Thus clock gain and smaller-source JOIN cannot
be identified for the signed map. On 5x+1, the cycle at 13 has word
1110000, carry 39, clock 125/128 and the full conductor 5^3. No
ternary incoming guard transfers to that map. None of these finite
checks supplies an all-start selector or a signed annular estimate.
