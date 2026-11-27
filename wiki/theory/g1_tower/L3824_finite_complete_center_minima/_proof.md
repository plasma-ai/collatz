---
name: theory/g1_tower/L3824_finite_complete_center_minima/_proof
desc: "Complete finite center minima on actual integer words show why extra denominator and source content cannot be discarded."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L3824_finite_complete_center_minima/_proof

***

## Exact original rows and computational certificate

The inputs are the words named content_27, chronology_379,
prefix_first_4099 and seed_seven in the sibling packet-tree
evidence's assets/words.json. The linked evidence replays every
letter of each original shortcut orbit, including shallow stretches,
and derives every depth, phase, bank, D,K,C from that replay. It
then eliminates the intermediate banks to obtain the stated rows.
It does not choose a new source for any endpoint.

[[theory/g1_tower/L3823_complete_rational_center_grid/_index|L3823 proves the complete finite cover]].
Use T=2^(N-2) for each of the first three rows. Exact integer checks
verify T<=2^(N-1) and T(m+1)<=(M+1)3^S. The implementation enumerates
all axes, proper convergents, canonical gcds, exact rational Z, and
every divisor-grid tuple under that theorem's finite bound. Divisor
generation uses deterministic trial division, without probable-prime
assumptions. Every accepted pair is reduced and reconstructed
independently through its common denominator and full gcd.

| Original integer | M | m | N | S | Minimum W | q0 | qj | Primitive Q |
| ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: |
| 27 | 7 | 7 | 27 | 17 | 320416 | 1 | 53/76 | 527 |
| 379 | 95 | 1 | 29 | 14 | 2657280 | -51/173 | -5/32 | 5 |
| 4099 | 1025 | 1 | 37 | 17 | 328746816 | -1 | -23/608 | 527 |

Each minimum is strictly below its threshold, so completeness below
T proves global optimality over all positive centered rational pairs,
not just a sampled height range. The primitive rays (r0,b0) are
(608,585),(524288,4671),(622592,585), respectively. The rerunnable
certificate and fixed witness checks are
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/evidence/_index|the complete-center evidence entry point]].

## Two restrictions that lose actual minimizers

On the 379 row fix (r0,b0)=(9092,81). Its axes are s=2,z=4,
primitive residual Q=-649, and all of the following prices lie below
T=134217728. The full ray minimum is attained at

    q0=-7/24, qj=-5/32,
    e=2273, f=4, d=3, c0=27, k=1, tau=8,
    W=47849472.

The minimum restricted to tau=1 is W=72771072, at
q0=-292/27,qj=-1/4,k=1. In the first construction L=96,
the centered-bank gcd is k=1, and the final smooth gcd is 324.
The complete enumeration proves both minima on this fixed ray.

On the 27 row fix (r0,b0)=(2273,2187), with s=0,z=7,Q=-649.
Its unrestricted minimum is W=3784968 at
q0=-557/729,qj=-1,k=2,tau=1. With k=1 the minimum is W=5939648,
at q0=572/243,qj=2. Both lie below T=33554432, so the same
complete cover proves the comparison. Paying k and tau does not
justify fixing either to one: improved alignment can outweigh them.

## Controls and computational scope

The seven row is 28=27+1. Every price has W>=M+1=2, and
q0=qj=0 gives W=2. Thus this control has a direct exact proof.
The regular-ramp, shallow-burst and source-507 inputs have M+1>=T;
their original source price already excludes W<T.

The three nontrivial searches visit 1951784 grid tuples and
1063542 reduced rational pairs, with 6641 below-threshold pairs,
including 1396 with tau>1. The driver pins these counts and the
displayed witnesses. A separate bounded-center enumeration checks
that every cheap pair it produces occurs in the complete list.
These counts are reproducibility checks, not an orbit distribution
or an infinite asymptotic estimate. The finite gains are compatible
with the fixed-dimensional theorem's nonzero constant.

**Verification record.** This is an author-recorded proof, tier 0. Its external inputs and finite computational scope are explicit above. No independent review or solution of L527 is claimed.
