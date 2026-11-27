---
name: theory/models_computation/L5821_center_reset_obstruction
desc: An additive orbit count rules out all paying center -1 resets at a known convergent index, and excludes the fixed-center reset at 135135 at every forward depth.
tags: []
sources: []
id: L5821
statement: |
  For the section map S(n)=(3n+1)/2 on odd n, 3n/4 on
  n=0 mod 4, and (n-2)/4 on n=2 mod 4, define I(n)=B-2A
  on its certified basin of 0, where A counts the odd and
  0 mod 4 branches before first reaching 0, and B counts
  one binary division on an odd branch and two otherwise.
  Start at a positive integer n and a nonpositive dyadic
  reference c. Follow any actual forward prefix, then an
  integer-guarded inverse head whose formal reference
  image is -1, and then V to consume the remaining
  nonnegative ternary reserve v3(n-c)+A-j, where j is
  the head's number of U/V letters. If this produces
  0<=m<n and n,m have certified terminating orbits, then
  I(n)>=I(m). In particular, no such reset captures n=13,
  at any forward or inverse depth and for any c<=0 dyadic:
  I(13)=-12, whereas I(m)>=0 for every 0<=m<13.
  For the fixed reference c=-3, no such reset captures
  n=135135 either. Its only possible smaller endpoints
  are 22522, 45045, and 90091; the necessary count
  identities fail for all three. Nevertheless
  S^117(135135)=142961=S^3(84717), with 84717<135135.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:51:26Z
---

# theory/models_computation/L5821_center_reset_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5821_center_reset_obstruction/_proof|_proof]]: A terminal orbit count obstructs every nonpositive dyadic center reset at 13 and the fixed center -3 reset at 135135.

[[theory/models_computation/L5821_center_reset_obstruction/evidence/_index|evidence/]]: Complete integer trajectories check the additive obstruction and the unrestricted certificate it does not exclude.

***

This refutes universal coverage by the center-reset supplier, including
arbitrarily long heads. It does not refute the guarded packet production in
[[theory/models_computation/L5820_packet_shadow_reset/_index|L5820]], or
unrestricted smaller-co-orbit capture. A reset can remain a useful optional
production without being a complete supplier.

The repair in [[theory/models_computation/L5822_ranked_inverse_budget/_index|L5822]]
tests the original integer threshold throughout an inverse search, without
requiring the formal reference to reach a chosen center. Its finite query
terminates; universal selection of a paying query remains open.

## Standing and evidence

Author-recorded proof, tier 0. Run:

```sh
uv run --no-sync python wiki/theory/models_computation/L5821_center_reset_obstruction/evidence/main.py
```

The additive identity is proved algebraically. The counterexamples use only
the complete finite trajectories named in the statement. An unknown orbit
receives no value of $I$.

## Roadmap

The stated obstruction has no remaining author proof gap. It identifies a
missing class of productions; it supplies no obstruction to the full inverse
reserve or a universal capture proof.
