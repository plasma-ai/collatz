---
name: theory/g0_cycles/L8628_ordinary_unbounded_reset_shadows/_proof
desc: "Ordinary crossing seeds have arbitrarily long rational-shadow tails after the first pure reset run, while staying in a strict subcone."
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:15:00Z
---

# theory/g0_cycles/L8628_ordinary_unbounded_reset_shadows/_proof

***

The C=2 entry form is the T row of [[theory/g0_cycles/L8626_initial_paired_high_resets/_index|L8626]].

For every N>=1 set B=8+5N. There is a positive integer m satisfying

    3^(16m)=6377/2025 mod2^B.

Existence follows by elementary bit lifting: 3^16 has exact dyadic
distance 2^6 from 1, and 6377/2025=1+4352/2025 lies in
1+2^8 Z_2. At each extra bit the choices m and m+2^(k-7)
give opposite lifts modulo 2^k. The least residue has m=4 mod8.
Only this finite congruence is used; m is an ordinary positive integer.

Set e=24m+3 and use the C=2,T state with the actual left input X=1.
It is supplied by the positive seed

    L=(3*2^e-143)/17,
    X_seed=1, Y_seed=2^e+L,

and the native row (2,2). Choose initial phases T,B to obtain
new phases B,T. The alternative initial B,B gives T,T as well.
The right input at the new T phase is

    Y=(15*2^e-103)/17.

After its 16m+1 pure R2 rows it reaches phase B and the actual
positive ordinary integer

    Y_crit=(90*3^(16m)-73)/17.                   (13.1)

The defining congruence gives Y_crit=557/45 modulo 2^(9+5N).
The rational calibration 557/45 follows 2222 to 23/5, then
the native positive R1 cycle 122 repeatedly. Hence the *ordinary*
Y_crit follows 2222(122)^N. This is an exact ordinary finite
shadow, not a rational closed source substituted for the antecedent.

The left input remains 1 under twos throughout. Every state on the
constructed paired path satisfies

    0<M=2^d-Y<2^d<4^d.

Thus post-pure tail length and the required fixed left look-ahead are
unbounded, while confinement holds strongly. An all-twos left cylinder
of depth 2N does not yet decide a right forbidden row; its remaining
precision is consumed inside the certified native tail. This rules out
repairing the method by one fixed prefix depth. It does not refute
adaptive certificates, the shortest-face radius premise, or the cone.

`ordinary_shadows.py` constructs N=1..12 by exact modular arithmetic,
without materializing the enormous input powers. All twelve adaptive
covers eventually close. The largest tested e is
51928665989210667747, with a 37-row left prefix and 85 cover nodes;
its certified right prefix is enormously longer. This is arithmetic
parameter testing, not a larger face census or universal coverage.

Positivity of Y is preserved by the ordinary map. The initial entry has
0<M<2^e, and a left two sends M to (3M+2^d-1)/2^b,
which is less than 2^(d+2-b). Positive debt persists: the initial
right pure segment increases the debt with a left all-two word, and
the displayed tail has b<=2. This proves the subcone assertion.
