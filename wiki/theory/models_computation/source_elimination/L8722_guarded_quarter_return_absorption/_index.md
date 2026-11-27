---
name: theory/models_computation/source_elimination/L8722_guarded_quarter_return_absorption
title: Guarded quarter absorption after finite paired returns
desc: A fixed original quarter source merges after any finite native paired-return code followed by a specified exit; one cylinder stays unpaid by elementary sources at every reserve at least fourteen.
tags: []
sources: []
id: L8722
statement: >-
  For the positive shortcut 3x+1 map let R=2^i w, U=3^i w,
  i>=3, w>0 and gcd(w,6)=1. Define the physical paired words P,Pq,H0,H1,D0,D1,F,G
  on this card. On U=11 mod 64 set m0=(3U+31)/64. For any finite binary
  code e1,...,et whose actual driver states satisfy m_(j-1)=r_ej mod 2^22,
  where r0=2469887, r1=4007935, and
  m_j=(4782969*m_(j-1)+B_ej)/4194304 with B0=6867833,B1=6886265,
  if m_t=1754 mod 2048 then the native words P H_e1 ... H_et F and
  Pq D_e1 ... D_et G merge U-1 and U/9-1. Thus the unchanged canonical
  source Q=R/4 pays R. Every finite code followed by this exit has one
  original binary cylinder and infinitely many positive ordinary originals
  at every i>=3. The one-symbol code (0) has length 39 and exact guard U=134986246795 mod 2^39.
  On its stronger guard U=684742060683 mod 2^40, for every i>=14 all
  forward-normalization prices through endpoint clock 39 exceed R, and
  every valid direct odd-only price there is at least R, although Q=R/4
  merges at 39. Every fixed finite code has a finite computable reserve
  threshold with the analogous elementary-nonpayment property after its
  guard is strengthened by an odd endpoint. No universal exit occurrence,
  coverage of other exits, or convergence assertion is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:39:47Z
---

# Guarded quarter absorption after finite paired returns

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L8722_guarded_quarter_return_absorption/_proof|_proof]]: Exact affine identities preserve one original quarter source through finite returns; a positive rational price table proves uniform separation from elementary payments.

***

Use native physical letters E(x)=x/2 and O(x)=(3x+1)/2. The paired
words in the statement, read from left to right, are

```text
P  = EOEEEO                  Pq = EOEOOE
H0 = EEOOOOOOOOOOEEEOOOEOEE   D0 = OOOOOOOOOOOOEOEEEEEEEO
H1 = EEOOOOOOOOOEEOOEOOEOEE   D1 = OOOOOOOOOOOEOOEEEEEEEO
F  = OEEOEEEEOEO             G  = EOEEOEOOOEE
```

For positive a set kappa(a)=2^v3(a)*a/3^v3(a), and let
rho(n)=kappa(oddpart(n)+1). A direct odd-only price at y is
kappa(y+1), retained only when it is even. The [proof](_proof.md)
establishes the exact native identities, the finite-code induction, and
the elementary-nonpayment inequalities.

**Standing.** Proved at author tier 0. The finite checks and a second
implementation support the written proof; they are not independent
verification or formalization. The complete supplier for every original
remains unproved.

**Context.** [[theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_index|The expanding paired returns]]
provide the return language addressed here; their identities are
re-derived in the proof. [[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|The constant-fiber quarter construction]]
is a related mechanism on a different guard. The present clause supplies
a distinct paid exit, not a universal replacement for those guards.

## Controls and integrality

The source Q=R/4 stays attached to the same original across every
return. Exact positive integrality forces both native words. Compatible
finite binary cylinders establish realizability, not an infinite
itinerary or occurrence for a preassigned positive integer.

The entire natural grammar has a 3x-1 mirror with pair (3m+1,m),
opposite return guards and exit m=294 mod 2048. A proof of universal
occurrence would therefore need an additional map-specific ingredient.
Failure of fixed-input control fixtures is not a global sign separator.

## Evidence

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery/_index|The exact evidence]]
recomputes native residues, affine constants, all 72 price rows, finite
codes, complete bounded search fixtures, and the natural opposite-sign
controls. The arbitrary finite-code statement follows from induction,
and the unbounded-reserve assertion from the finite rational coefficient
bound, not from sampling.

## Roadmap

The guarded statement is complete. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/word_surgery|residual native-pair construction]]
still needs positive-integer exit occurrence or a well-founded progress
certificate for the unabsorbed branches. Its full supplier remains
equivalent to convergence.
