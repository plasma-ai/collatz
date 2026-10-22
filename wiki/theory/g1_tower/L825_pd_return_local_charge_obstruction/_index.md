---
name: theory/g1_tower/L825_pd_return_local_charge_obstruction
desc: |
  No bounded-below affine charge on adjacent binary patterns and depth
  decreases uniformly at every sufficiently deep selected pd return.
  Repeatable multiplication-by-three carries and convergent terminal
  completions obstruct this proposed sufficient G1 certificate at every
  depth threshold.
tags: []
sources: []
id: L825
statement: |
  Let T(n)=(3n+1)/2 for odd positive integers n and T(n)=n/2 for even n.
  Put d(n)=v_2(n+1) and s_n(k)=3d(T^k(n))-2k. Say that n is pd if
  s_n(k)<=3d(n) for every k>=0. The score has a finite attained maximum;
  let tau(n) be its least maximizing index and define
  F(n)=T^(1+tau(T(n)))(n). For an odd positive integer m, in its ordinary
  finite binary representation let Z(m) count adjacent 00 pairs, O(m)
  count adjacent 11 pairs, R(m) count runs of ones, and ell(m) be its
  length. Write m(n)=(n+1)/2^d(n). There do not exist real coefficients
  a,b,c,e, a real lower bound B, and an integer D>=0 such that the function
  V(n)=a Z(m(n))+b O(m(n))+c R(m(n))+e d(n) simultaneously satisfies
  V(n)>=B and V(F(n))<=V(n)-1 for every positive pd n with d(n)>=D.
  In particular no nonnegative rational choice of these four charges
  supplies this sufficient descent certificate for the H1 horn.
  The obstruction uses convergent natural seeds, and asserts neither
  H1 for those seeds nor a failure of G1-K. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-10-20T11:47:35Z
updated: 2026-10-20T11:47:35Z
---

# theory/g1_tower/L825_pd_return_local_charge_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|_proof]]: Exact selected pd returns, carry-cycle constraints, and convergent
terminal completions proving the all-threshold local-charge obstruction.

[[theory/g1_tower/L825_pd_return_local_charge_obstruction/evidence/_index|evidence/]]: Exact carry-cycle, finite-dual, terminal-completion and keyhole controls
for L825. The universal obstruction is proved in prose; these retained
witnesses provide finite executable checks.

***

## Significance

This rules out a specified arithmetic construction for the G1 kill. Finite
binary support gives finite pattern counts, but no bounded-below affine
combination of those counts and the initial depth can decrease at all deep
selected pd returns. The result covers signed coefficients as well as
nonnegative ones. It does not cover longer-pattern charges, a non-additive
function of the full binary word, or a rule using the entire H1 tail.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|keyhole attack sketch explains the conditional descent-to-G1-K implication]]
and its precise failure. The proof here is self-contained; that proposed
consumer is not a premise of the obstruction.

## Proof

The
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|proof constructs the selected return, four repeatable carry cycles, and terminal power-of-two completions]].
The completions supply actual positive natural seeds whose full parity
continuations are known. They defeat the ranking law at every threshold,
not just in a sampled range.

## Scope and sign-site

The map is the shortcut `3n+1` map. The identities
`T(n)+1=3(n+1)/2` on odd inputs and
`2^L T^L(n)=3^O n+C_v` retain the positive carry. The construction chooses
an exponent using `2^(L+h)=C_v (mod 3^O)` and then realizes the terminal
state `2^h`. Changing the affine sign changes that congruence and the
witness. No sign-independent kill follows.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L825_pd_return_local_charge_obstruction/evidence/main.py
```

The checker uses exact integers and the shared evidence harness. It
replays the carry cycles and their pumped witnesses, the four-row finite
dual witness, the explicit depth-4 terminal completion, and bounded
modular and keyhole controls. Its
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/evidence/_index|evidence page states the finite coverage and its relation to the universal proof]].

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI. The finite
checks are author checks. No independent review or formal proof is
asserted. The universal quantifiers are supported by the written
construction and pumping argument, not by finite sampling.

## Roadmap

The stated obstruction has no remaining proof obligation in the recorded
argument. The G1 kill remains open; the linked research sketch records
what a replacement certificate must supply.
