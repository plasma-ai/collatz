---
name: research/g0_cycles/area1_shell_l372/doors/level_uniform_certificates
desc: |
  Dormant door: close shell strata at all levels by certificate
  primes alone. The saturation law prices it -- survivors scale as
  (stratum size)/T_ell, so a level-uniform route needs primes of
  D_j with 2-3 rank T_ell on the order of q_j, a Stewart-grade
  input; at the deepest known prime (17218217 | D_43, full rank) the
  available pair rank ~1.6e13 sits seven orders below the needed
  ~2.4e20 (its own rank ell - 1 ~ 1.7e7 is some thirteen orders short).
tags: []
sources: []
statement: |
  Certify the area-1 (or wider) shell empty at every convergent
  level by exhibiting, per level j, primes ell | D_j whose subgroup
  <2, 3> mod ell has order T_ell large enough that the sweep
  families' coset conditions have no joint survivor -- uniformly in
  j, i.e. with T_ell on the order of q_j.
status: dormant
created: 2026-07-23T18:20:00Z
updated: 2026-10-07T22:29:55Z
---

# research/g0_cycles/area1_shell_l372/doors/level_uniform_certificates

[[research/g0_cycles/area1_shell_l372/doors/_index|..]]

***

The certificate route works beautifully at fixed levels -- the
j = 13 joint certificate (15661 and 714517, survivor counts 15 and
2, zero joint) and the beyond-scan exclusions at j = 15, 18, 19 are
exhibits, and each is re-verified in this claim's evidence. The
saturation law is what stops the route from becoming a theorem: a
prime cuts survivors only by its rank T_ell, so covering a level of
size ~ q_j needs T_ell on that order. Proposition R's unconditional
rank floor is a 2/3 power, and no known result supplies primes of
D_j with near-full rank at every level -- that is a Stewart-grade
multiplicative-order input. At the fence cell the gap is concrete:
17218217 has FULL rank ell - 1 ~ 1.7e7 with pair rank ~1.6e13
available in the cell's ledger, against a needed ~2.4e20.

Dormant rather than walled: nothing forbids the input existing (and
the shell theorem itself no longer needs it -- the size-valuation
mechanism replaced it at area 1); the door reopens if a
Stewart-grade rank supply appears, at which point it would also
price the two-defect frontier's corner family.
