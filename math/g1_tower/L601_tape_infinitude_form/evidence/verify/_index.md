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
updated: 2026-08-05T02:50:54Z
---

# g1_tower/L601_tape_infinitude_form/evidence/verify

[[g1_tower/L601_tape_infinitude_form/evidence/_index|..]]

[[g1_tower/L601_tape_infinitude_form/evidence/verify/README|README]]: Run sheet for the independent L601 attack harness: the exact
bounded rerun commands, structural disjointness (closed cylinder
residues from C_N and O_N against the author's bit-toggling lift),
what each leg establishes — the proposition's boundary cases with
the naive-form fence's exact witness, and the ramp-and-reset
quantifier fence against weakening H1 — plus both negative
controls.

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
subject and its plausible referent, L601's terminating-tape
quantifier surfaces: refuted-as-stated — the name resolves to no
pinned object, "pd times recur" accepts a singleton inventory, and
a residue corruption leaves the aggregate green. The finite-support
realization, divergence transfer, TIF* equivalence, H1 quantifier
order, vacuity convention, and H1-implies-DIV* collapse survived
re-derivation. No grading iteration ran.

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
