---
name: theory/g1_tower/L600_post_tape_universality/evidence/verify
desc: |
  The keeper harness legs of the independent adversarial pass that
  adjudicated the pre-repair statement refuted-as-stated -- the
  refutation leg builds the unbounded-clearance witness family behind
  the CLEARANCE FENCE against THEOREM 2's claimed constancy -- while
  THEOREM 1, LEMMA A, and zero post-tape access survived: the
  reproduction leg re-derives them by a structurally disjoint route
  (backward cylinder residues, bitwise Hensel lifting of q). The
  repaired card consumed those findings.
tags: []
sources: []
created: 2026-07-30T15:57:27Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L600_post_tape_universality/evidence/verify

[[theory/g1_tower/L600_post_tape_universality/evidence/_index|..]]

[[theory/g1_tower/L600_post_tape_universality/evidence/verify/README|README]]: Run sheet for the independent L600 attack harness: the exact
bounded rerun commands, structural disjointness (backward cylinder
residues by the closed carry formula, bitwise Hensel lifting of q,
forward T only as the final check), what each leg establishes — the
surviving THEOREM 1 reproduction and the CLEARANCE FENCE's
unbounded-clearance refutation — and both negative controls.

[[theory/g1_tower/L600_post_tape_universality/evidence/verify/audit_surfaces.py|audit_surfaces.py]]: ...

[[theory/g1_tower/L600_post_tape_universality/evidence/verify/census_gate_record|census_gate_record]]: The verdict of record of a batch isolated fresh-context adversarial
pass on L600's evidence surface, graded accepted: the evidence gate
was refuted-as-stated — the 1,781,129-hop census count was ungated
(a doubled accumulator still exited 0 with ALL CHECKS PASS). No
mathematical defect was named on L600's fenced statement; its cited
uses of L379, L577, and L326 match the live cards. The live evidence
carries the adjudicated repair: an exact-count hop-census gate on
extended_post_tape2.py.

[[theory/g1_tower/L600_post_tape_universality/evidence/verify/l600_clearance_refutation.py|l600_clearance_refutation.py]]: ...

[[theory/g1_tower/L600_post_tape_universality/evidence/verify/l600_reproduction.py|l600_reproduction.py]]: ...

[[theory/g1_tower/L600_post_tape_universality/evidence/verify/mutation_matrix.py|mutation_matrix.py]]: ...

***

Exact bounded reruns from the repository root:

```sh
python3 collatz/theory/g1_tower/L600_post_tape_universality/evidence/verify/l600_reproduction.py \
  --max-h 8 --boundary-max-n 64
python3 collatz/theory/g1_tower/L600_post_tape_universality/evidence/verify/l600_clearance_refutation.py \
  --max-depth 64
```

GREEN: the reproduction leg prints 255 THEOREM-1 words, all nine
boundary seeds, `NEGATIVE CONTROL: flipped first parity letter
rejected`, and ends `L600 INDEPENDENT REPRODUCTION PASS: ...` with
exit code 0; the refutation leg prints compatible classes through
depth 64 with largest certified lower bound `Q0>=188`, the arbitrary
progressions `t = t_0 + s*2^(K-2)`, `NEGATIVE CONTROL: flipped q
residue bit rejected at every depth`, and ends `L600 CLEARANCE
REFUTATION PASS: ...` with exit code 0.

`audit_surfaces.py` takes an extraction of the evidence as it stood on
2026-08-01 (`mutation_matrix.py` drives it); it is declared historical and
is not rerun.
