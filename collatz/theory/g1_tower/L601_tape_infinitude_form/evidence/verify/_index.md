---
name: theory/g1_tower/L601_tape_infinitude_form/evidence/verify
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
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L601_tape_infinitude_form/evidence/verify

[[theory/g1_tower/L601_tape_infinitude_form/evidence/_index|..]]

[[theory/g1_tower/L601_tape_infinitude_form/evidence/verify/README|README]]: Run sheet for the independent L601 attack harness: the exact
bounded rerun commands, structural disjointness (closed cylinder
residues from C_N and O_N against the author's bit-toggling lift),
what each leg establishes — the proposition's boundary cases with
the naive-form fence's exact witness, and the ramp-and-reset
quantifier fence against weakening H1 — plus both negative
controls.

[[theory/g1_tower/L601_tape_infinitude_form/evidence/verify/l601_h1_weakening.py|l601_h1_weakening.py]]: ...

[[theory/g1_tower/L601_tape_infinitude_form/evidence/verify/l601_reproduction.py|l601_reproduction.py]]: ...

[[theory/g1_tower/L601_tape_infinitude_form/evidence/verify/subkappa_audit_author_gating.py|subkappa_audit_author_gating.py]]: ...

[[theory/g1_tower/L601_tape_infinitude_form/evidence/verify/subkappa_check_quantifiers.py|subkappa_check_quantifiers.py]]: ...

[[theory/g1_tower/L601_tape_infinitude_form/evidence/verify/subkappa_record|subkappa_record]]: A reviewer-filed, not graded verdict on the commissioned sub_kappa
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
python3 collatz/theory/g1_tower/L601_tape_infinitude_form/evidence/verify/l601_reproduction.py \
  --boundary-max-n 64 --linear-length 512
python3 collatz/theory/g1_tower/L601_tape_infinitude_form/evidence/verify/l601_h1_weakening.py \
  --max-peak 256
```

GREEN: the reproduction leg prints all nine boundary seeds, the three
boundary-word classes, `NEGATIVE CONTROL: shifted cylinder carry
rejected`, the exact linear corner through `N = 512`, and ends
`L601 INDEPENDENT REPRODUCTION PASS: ...` with exit code 0; the
weakening leg prints `NEGATIVE CONTROL: forbidden depth jump 2->5
rejected` and ends with the `H1-WEAKENING WITNESS: ...` summary and
exit code 0.
