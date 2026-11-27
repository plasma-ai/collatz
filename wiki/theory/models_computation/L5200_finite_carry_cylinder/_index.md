---
name: theory/models_computation/L5200_finite_carry_cylinder
title: "L5200: finite binary carry cylinders"
desc: "Exact finite diagrams for shortcut cycles, with antidiagonal digit recovery and reconstruction from carries and parity history."
tags: []
sources: []
id: L5200
statement: "For odd integers m>=3 and s, finite zero-tailed binary digit fields periodic in time, with e_t=b_(t,0), a_t=1+(m-1)e_t, b_(t,-1)=0, c_(t,0)=s e_t and a_t b_(t,j)+c_(t,j)=b_(t+1,j-1)+2c_(t,j+1), are exactly nonnegative integer cycles of T_(m,s). Their carries are unique. The incoming antidiagonal chain D_u(j)=c_(u-j,j) determines A_u(j)=b_(u-j,j) by A_u(j)=sum_(h>j)D_u(h) modulo 2, and n_u=sum_(j>=1)D_u(j) product_(1<=i<j)a_(u-i)."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:16:17Z
updated: 2026-10-26T12:16:17Z
---

# L5200: finite binary carry cylinders

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5200_finite_carry_cylinder/_proof|_proof]]: Telescoping the finite tiles recovers the original integer map; descending antidiagonals recovers digits and labels.

***

Here T_(m,s)(n)=n/2 for even n and (mn+s)/2 for odd n.
Time lies in Z/p for any positive p; a cycle may repeat its least period.
Digits belong to {0,1}, carries to Z, and a uniform finite height bounds
the support of both. These boundary and domain hypotheses are part of
the statement. The parity in the digit-recovery formula is represented
by its value in {0,1}. Empty products equal one.

The [proof](_proof.md) gives the telescoping identity, the unique carries,
and both antidiagonal formulas. The endpoint reconstruction consumes the
old parity history as well as D; it does not assert that D alone determines
the endpoint across arbitrary trajectories.

**Standing.** Author-recorded tier 0. The proof has no external mathematical
premises and has not received independent verification.

## Verification

Read the proof and run the exact fixtures and finite classifications from
the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

Those finite checks illustrate the formulas and distinguish digit reuse
from carry reuse. The universal statement rests on the proof.

## Roadmap

The equivalence and reconstruction are closed at author standing.
The [[research/models_computation/finite_binary_carry_surgery/_index|whole-cycle surgery sketch]]
uses these identities but still lacks a compatible descent construction.
