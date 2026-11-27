---
name: theory/g1_tower/L3608_toll_record_dictionary
desc: Exact positive tolls identify maximal binary records modulo twice their endpoint scale and bound every unreduced structural record by the original bank height.
tags: []
sources: []
id: L3608
statement: |
  On a positive shortcut-T orbit, start at an even state x_e and put
  B=x_e+1. At time e+T, T>=1, write x_(e+T)+1=2^d*m with m odd,
  let a count odd steps on [e,e+T), and set K=T+d. For an even
  step at e+tau let a_tau count earlier odd steps in that interval.
  Then epsilon=sum_(even tau<T)2^tau/3^a_tau>=1 and
  D=3^a*epsilon=2^K*m-3^a*B is positive odd. In n=3^a*B-1,
  the all-one segment immediately below bit K has length
  K-bit_length(D modulo 2^K). The length of the maximal run ending
  at bit K-1, or zero if none ends there, is instead
  ell=(K-bit_length(D modulo 2^(K+1)))_+.
  If D<2^K then D/2^K=epsilon*m/(B+epsilon)<1,
  m<=B and ell<log2(B+1). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:51:48Z
updated: 2026-10-27T00:51:48Z
---

# theory/g1_tower/L3608_toll_record_dictionary

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3608_toll_record_dictionary/_proof|_proof]]: Positive affine composition, exact endpoint parity, and the source-height bound for structural visibility.

[[theory/g1_tower/L3608_toll_record_dictionary/evidence/_index|evidence/]]: Exact finite toll, maximal-record, structural-visibility and shifted-reset checks on retained positive-integer controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary
and needs no Diophantine premise. It distinguishes a segment below an
arbitrary bit from a maximal run ending there.

**Role.** This identifies the exact arithmetic input needed by the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/record_transport|original-bank
record-transport argument]]. Canonical reduction is modulo 2^(K+1).
Reduction modulo 2^K can report a segment which extends past bit K
and therefore is not the designated maximal record. The
[[theory/g1_tower/_index|G1 area]] supplies the target context.

The [[theory/g1_tower/L3608_toll_record_dictionary/evidence/_index|exact evidence]]
checks the formulas on finite positive orbits, including the complete deep
pd control, the CRT control and stretches with intervening odd letters.
It also checks the two structural records in the L3601 family. No infinite
orbit or low-price tail is inferred from the finite sample.

## Roadmap

The dictionary and structural bound are closed at author standing. Deriving
sufficient profitable original-bank records from H1 is open in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/reset_storage|storage
analysis]], which retains the full normalized toll and the endpoint parity.
