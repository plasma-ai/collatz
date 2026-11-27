---
name: theory/g0_cycles/L11670_single_phase_conductor_invariant/_proof
desc: "The exact gcd proof for signed single-phase seeds and reached native cycles."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11670_single_phase_conductor_invariant/_proof

***

Since d is odd, powers of 2 are units modulo every prime power dividing
d. The equation 2^bY=2^aX-cd therefore gives

    gcd(Y,d)=gcd(X,d)=1.

For the accelerated successor Y'=(3Y+d)/2^e, the same reasoning and
gcd(3,d)=1 give

    gcd(Y',d)=gcd(3Y+d,d)=gcd(Y,d).

Induction proves the assertion for any finite transient. If a cycle
with word W is reached at Z, then Z/d=C(W)/D(W). The left side has
reduced denominator d. The right side has reduced denominator q(W).
Thus q(W)=d, including all prime powers.

This proof neither bounds a transient nor guarantees it ends. It also
does not claim that a bounded single-phase state set contains arbitrary
nonlinear or multi-phase constructions. A source-dependent formula
with unrestricted c can represent any integer tautologically at unit
forcing, but that observation supplies no finite transducer and no new
cycle. At larger forcing the congruence modulo d still restricts the
possible seeds.

The native large-prime control and its actual smaller-maximum return
are retained in the
[[research/g0_cycles/nonaffine_words/antiperiod_admission/basin_limits|basin examples]].
They show that preserved conductor does not preclude an actual
same-period rank reduction. This proof is author-recorded only.
