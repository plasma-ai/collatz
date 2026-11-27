---
name: theory/models_computation/source_elimination/L5276_local_half_rank_merger/_proof
title: "Proof: A local half-rank source merger"
desc: "A canonical source in the two-even parent class meets its half-rank source with one fewer even operation."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: A local half-rank source merger

Verification record: author-recorded. Exact finite witnesses are
recomputed by the shared guarded-word evidence. No independent review
or formal verification is claimed.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd
n, put kappa(a)=2^v3(a)*a/3^v3(a). Let S be the positive even integers
not divisible by 3. Write R=2^i*w in S, with gcd(w,6)=1. Its canonical
odd head R-1 reaches the first even endpoint Psi(R)=3^i*w-1 by i odd
steps. The unique parent P is the first positive-time return on endpoints
congruent to 2 modulo 6. Its formulas and literal even costs are

    P(R)=(3^i*w+1)/2, c=1, if 3^i*w=3 mod4;
    P(R)=(3^(i-1)*w+1)/2, c=2, if i>=2 and 3^i*w=1 mod4;
    P(R)=kappa((R+2)/4), c=2, if i=1 and w=3 mod4.


Let Q=2^i w, i>=2, with 3^i w=1 mod4. Set

    H=Q/2, A=(3^(i-1)w+1)/2, h=v2(A).

Then P(Q)=P(H)=A, with costs 2 and 1. With forward letters O=T on
odd inputs and E=T on even inputs, the canonical heads meet Psi(A) by

    Q-1: O^i     E E O^(h-1),
    H-1: O^(i-1) E   O^h.                                 (5)

Both have i+h-1 odd letters. Q's two even steps reach T(A-1); H's one
even step reaches A-1. This proves the literal smaller-source merger.
Also every R>2 with v2(R)=1 directly has P(R)<R: for R=2 mod8,
P(R)=(3R+2)/4; for R=6 mod8, P(R)=kappa((R+2)/4)<R.

Consequently a smallest unresolved original can only have

    R=2^i w, i>=2, 3^i w=3 mod4.                          (6)

This is original-source elimination, not a safe pruning of a side branch
belonging to another original.

## Controls and scope

All deductions concern literal positive integer trajectories of 3x+1.
The native 3x-1 cycles through 5 and 17 and the 5x+1 cycles through
13 and 17 remain in the evidence as controls. Lower bounds and scoped
families give no universal convergence conclusion for those maps.
For the word decoder, equal-constant algebra also holds with the
opposite sign, so it is native guard coverage that would need to
separate that control. For multiplier 5, the
[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|two long words]]
have different constants. The unresolved global coverage is explicit in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|the complete argument]].
