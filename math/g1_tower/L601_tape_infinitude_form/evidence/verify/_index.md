---
name: g1_tower/L601_tape_infinitude_form/evidence/verify
desc: |
  The keeper harness legs of the independent adversarial pass that
  re-derived and confirmed the core nu/DIV*/H1 proposition, the
  boundary cases, the exact sandwich and the naive-form fence while
  the pinned card fell on its batch edge and template overclaim --
  the repaired card consumed those findings. Closed-formula
  cylinder/boundary reproduction plus the H1-weakening fence witness
  (unbounded pd depths, recurrent depth 2: DIV* holds, H1 fails).
tags: []
sources: []
created: 2026-07-30T15:57:27Z
updated: 2026-08-04T23:34:06Z
---

# g1_tower/L601_tape_infinitude_form/evidence/verify

[[g1_tower/L601_tape_infinitude_form/evidence/_index|..]]

[[g1_tower/L601_tape_infinitude_form/evidence/verify/README|README]]: The exact bounded rerun commands, the structural-disjointness
rationale against the author route, and the named failing input of
each leg.

[[g1_tower/L601_tape_infinitude_form/evidence/verify/l601_h1_weakening.py|l601_h1_weakening.py]]: The fence witness that "unbounded pd depths" cannot replace H1 in
the iff: ramp schedules d_{i+1} = floor((5d_i+2)/3) reset to depth 2
keep every anchor pd with unbounded peaks and recurrent depth 2, so
DIV* holds while H1 fails; the forbidden depth jump 2 -> 5 is the
named failing input.

[[g1_tower/L601_tape_infinitude_form/evidence/verify/l601_reproduction.py|l601_reproduction.py]]: Exact boundary and identity reproduction: the closed cylinder
residue computed directly from C_N and O_N against actual integer
seeds (boundary family 2^N-1, 2^N-3, 2^N-5; the even-start seed 6;
nu = 0 all-even; the eventually-zero rational corner), the exact
sandwich at every prefix, and the linear-corner critical word
O_N = min{o : 3^o >= 2^N} with 1 <= P_N < 3 while DIV* grows at
least linearly; a shifted cylinder carry as the named failing input.

[[g1_tower/L601_tape_infinitude_form/evidence/verify/subkappa_audit_author_gating.py|subkappa_audit_author_gating.py]]: The quantifier-audit gating reproducer: truncates every pd list to pd[-1:] and corrupts a low-bit residue in a temporary copy of this card's evidence, exiting 0 exactly while the aggregate stays green — the steward-filed defect.

[[g1_tower/L601_tape_infinitude_form/evidence/verify/subkappa_check_quantifiers.py|subkappa_check_quantifiers.py]]: The independent quantifier-model leg (residue-first enumeration, disjoint from the author's affine bit-lift): finite-tape roundtrips, the exact model instances separating eventually-always H1 from unbounded-but-not-H1 and the pd-free vacuity convention, and the saturation seeds; negative controls dictionary/tape/saturation/quantifier each exit nonzero (quantifier: singleton pd inventory {3} at K=4).

[[g1_tower/L601_tape_infinitude_form/evidence/verify/subkappa_record|subkappa_record]]: A steward-filed, UNGRADED verdict on the commissioned sub_kappa
subject and, as its designated plausible referent, L601's
terminating-tape quantifier surfaces: refuted-as-stated — the
commissioned name resolves to no object on the permitted pinned
surfaces, the "pd times recur" label accepts a singleton pd
inventory, and an isolated residue corruption changes every one-bit
tally while the aggregate stays green. The finite-support
realization, exact divergence transfer, TIF* equivalence, literal H1
quantifier order, pd-free vacuity convention, and H1-implies-DIV*
collapse were all re-derived and survived. No grading iteration ran;
this record carries steward-filed standing only.

***

Exact bounded reruns from the repository root:

```sh
python3 math/g1_tower/L601_tape_infinitude_form/evidence/verify/l601_reproduction.py \
  --boundary-max-n 64 --linear-length 512
python3 math/g1_tower/L601_tape_infinitude_form/evidence/verify/l601_h1_weakening.py \
  --max-peak 256
```

GREEN: the reproduction leg prints all nine boundary seeds, the three
boundary-word classes, `NEGATIVE CONTROL: shifted cylinder carry
rejected`, the exact linear corner through `N = 512`, and ends
`L601 INDEPENDENT REPRODUCTION PASS: ...` with exit code 0; the
weakening leg prints `NEGATIVE CONTROL: forbidden depth jump 2->5
rejected` and ends with the `H1-WEAKENING WITNESS: ...` summary and
exit code 0.
