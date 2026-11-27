---
name: theory/g2_divergence/L4710_phase_content_loss
title: Binary content forced by an incompatible integer reference
desc: Requiring one affine form to vanish modulo a high binary power at two references transfers their early phase mismatch into mandatory scalar content.
tags: []
sources: []
id: L4710
statement: >-
  Let L>=1 be an integer and let r,n_0,A,B be integers, with (A,B) nonzero,
  A*r+B=0 modulo 2^L and A*n_0+B=0 modulo 2^L.
  If k=v2(r-n_0)<L, then 2^(L-k) divides both A and B.
  In particular the full content g=gcd(A,B)>0 has v2(g)>=L-k.
  If A*n_0+B=2^(L+s)*u with integer s>=0 and odd integer u, the primitive
  form (A/g,B/g) has valuation at n_0 at most k+s.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T22:28:42Z
---

# Binary content forced by an incompatible integer reference

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
No independent review is claimed.

Subtract the congruences. Since 2^L divides A(r-n_0) and
v2(r-n_0)=k, 2^(L-k) divides A. The congruence at n_0 then forces
the same divisor into B. The content bound follows. In the nonzero
evaluation case, dividing by g leaves valuation L+s-v2(g)<=k+s.
This proof includes A=0 or B=0; only the zero pair is excluded.

In an aligned carry bank every raw image vanishes modulo 2^L at the
tape's compatible least residue. Prescribing an integer selected value
at a different reference imposes the second congruence. It can therefore
consume all newly supplied baseline bits. This is an elementary phase
constraint, independent of H2, divergence and the map's multiplier.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/changing_supports|positive-congruence repair]]
uses the tape's guaranteed precision and permits rational selected
values on formal traces. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|finite evidence]]
checks the bound on three formal fixtures whose first mismatch with
the reference 3 is at bit two. No nonstabilization theorem follows
from this content bound alone.

## Roadmap

The content bound is proved at author standing and nothing in its
statement is open. Its use is diagnostic: a construction that measures
tape precision must work at the tape's own residue, as the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/changing_supports|positive-congruence repair]]
does, rather than at an imposed integer reference.
