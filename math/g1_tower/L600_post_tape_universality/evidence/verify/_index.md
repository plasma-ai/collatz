---
name: g1_tower/L600_post_tape_universality/evidence/verify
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
updated: 2026-08-05T02:50:54Z
---

# g1_tower/L600_post_tape_universality/evidence/verify

[[g1_tower/L600_post_tape_universality/evidence/_index|..]]

[[g1_tower/L600_post_tape_universality/evidence/verify/README|README]]: Run sheet for the independent L600 attack harness: the exact
bounded rerun commands, structural disjointness (backward cylinder
residues by the closed carry formula, bitwise Hensel lifting of q,
forward T only as the final check), what each leg establishes — the
surviving THEOREM 1 reproduction and the CLEARANCE FENCE's
unbounded-clearance refutation — and both negative controls.

[[g1_tower/L600_post_tape_universality/evidence/verify/audit_surfaces.py|audit_surfaces.py]]: The pooled aggregator-gating audit (takes --frozen-root with the pre-repair extraction): demonstrated the ungated hop census here and the ungated instance-count/ray-label defects on the pooled pass's other two surfaces; red once a gate is repaired.

[[g1_tower/L600_post_tape_universality/evidence/verify/census_gate_record|census_gate_record]]: The verdict of record of a pooled isolated fresh-context adversarial
pass on L600's evidence surface, graded accepted: the evidence gate
was refuted-as-stated — the 1,781,129-hop census count was ungated
(a doubled accumulator still exited 0 with ALL CHECKS PASS). No
mathematical defect was named on L600's fenced statement; its cited
uses of L379, L577, and L326 match the live cards. The live evidence
carries the adjudicated repair: an exact-count hop-census gate on
extended_post_tape2.py.

[[g1_tower/L600_post_tape_universality/evidence/verify/l600_clearance_refutation.py|l600_clearance_refutation.py]]: The CLEARANCE FENCE's witness construction: for H = 2, w = (1,0),
each prescribed prefix W_r = (1,0,0,1^r,0) is lifted to its unique
compatible q_r mod 2^K inside the q ≡ 1 (mod 4) family, certifying
Q_0 >= 3r - 4 on arbitrarily late representatives; a flipped top bit
of the lifted q residue as the named failing input.

[[g1_tower/L600_post_tape_universality/evidence/verify/l600_reproduction.py|l600_reproduction.py]]: Independent reproduction of the surviving parts: every odd-start
word through H = 8 sent backward to its cylinder residue by the
closed carry formula, q recovered bitwise by Hensel lifting through
f(q) = (9^q-1)/8, forward T-iteration only as the final check; the
boundary family 2^N-1, 2^N-3, 2^N-5 with every prefix and eta bit;
a flipped first parity letter as the named failing input.

[[g1_tower/L600_post_tape_universality/evidence/verify/mutation_matrix.py|mutation_matrix.py]]: One external computed-result mutation for every remaining named leaf of the pooled pass's three evidence surfaces (takes --frozen-root); green only while the filed ungated-result defects reproduce and the repaired controls go red.

***

Exact bounded reruns from the repository root:

```sh
python3 math/g1_tower/L600_post_tape_universality/evidence/verify/l600_reproduction.py \
  --max-h 8 --boundary-max-n 64
python3 math/g1_tower/L600_post_tape_universality/evidence/verify/l600_clearance_refutation.py \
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
