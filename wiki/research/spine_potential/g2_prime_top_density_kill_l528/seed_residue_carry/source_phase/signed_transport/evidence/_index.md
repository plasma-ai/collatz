---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/evidence
title: Exact signed-carry and packet evidence
desc: Deterministic ordinary-source checks for signed transport, depth envelopes, priced mergers and their finite failure cases.
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:22:38Z
---

# Exact signed-carry and packet evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/evidence/main.py|main.py]]: ...

***

This author-recorded driver supplements
[[theory/g2_divergence/L4727_signed_carry_transport/_index|the signed transport proof]]
and [[theory/g2_divergence/L4728_signed_cycle_packet/_index|the priced packet rewrite]],
and replays the failures in the owning research chapter. It is not an
independent review or an infinite ordinary-source realization theorem.

## Run and arithmetic

From the repository root, using the prepared repository environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/evidence/main.py
```

The full deterministic domain is the default; there is no reduced mode.
The run uses Python integers and Fraction arithmetic and takes a few
seconds on an ordinary workstation. It requires the shared tools.Checker
and evidence_parser. Obligations remain active under python -O and every
failed obligation produces a nonzero exit. Results are written only to
ignored evidence/output/results.json; cached output is never an input.

## Exact inputs and coverage

All required inputs are literals or explicit deterministic constructions
in util/. The CRT constructors choose one fixed positive source for each
finite prescribed word and then follow its actual continuation.

- histories.py checks the signed recurrence and lower-scale bound on
  positive odd x,y<130, -8<=s<=8, with adjacent carries of magnitude
  at most 8, for 3x+1,3x-1,5x+1. It checks 151039 negative-carry
  transitions in 6274 segments from odd n<12000 with companion 8n+15
  and a300-clock horizon, plus the named source histories and nine
  exact negative-orientation plateaus.
- returns.py verifies the signed return words(4,1,1,2,5) and
  (1,2,8,1,1), six finite self-loop/return cylinders, and paid
  realizations with h=10,16,32 and tail(1,1,1,2). Complete source
  and companion histories are checked to reach1. The literal h32
  merger is checked at clock 39 and state 2218513612153221997.
- transfer.py checks 18907 complete companion odd runs for odd
  n<4000 and y=2n+1 when all run states have |s|<=4 and |q|<=3.
  It checks the centered recurrence, lattice bound, zero-block
  structure and nearby original-depth witness. Exact cylinders with
  256 and 512 initial simultaneous exponent-one steps test depths
  beyond the proof's K135 cutoff. It checks 552 envelope-to-pd
  selections on six complete histories,331 envelope comparisons on
  the paid signed merger, and 4608 centered-recurrence edges for
  each of the three control maps. Positive control cycles survive.
- precision.py checks nine complete paid plateau sources with
  h=1,2,4,8,16,32,64,128,256, their re-anchored paid resets, six
  signed-kernel head rewrites, and 30 packet rewrite instances.
  The latter use h=1,2,3,4,8,16,32,64,128,256 and three lifts
  of each exact odd-part residue. The general theorem is symbolic;
  these instances test its identities and actual valuations.
- bank.py tests all 0<=s<h at h=2,4,8 and
  u=1,3,5,7,9,11,13,15,57. It checks 126 fully priced candidates
  on27 fixed source histories, of which10 merge within 64 further
  matched clocks. A finite non-hit is not an all-length negative.
- shadow.py recomputes terminal-killed shadow diagnostics on eight
  complete positive histories and one explicitly formal positive-real
  periodic tape. These finite shadows are not the infinite divergent
  potential on a convergent source.

Finite loops and source lists establish exactly these scopes. Large
numbers of repeated recurrence obligations do not increase proof
standing. The infinite transfer and height conclusions rely on their
written proofs, not on census counts or the existence of finite lifts.
