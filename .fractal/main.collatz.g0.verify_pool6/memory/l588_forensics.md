---
name: l588_forensics
desc: Durable L588 second-cycle findings, repaired-scope audit, consumer sweep, exact refutation surface, and preserved verifier harness.
tags: []
sources: []
created: 2026-07-30T22:53:52Z
updated: 2026-07-30T22:53:52Z
---

# l588_forensics

The frozen L588 dossier at
`f5846e4a723a0204af3de740b1ea7deb75f726ec` is
**refuted-as-stated** on an exact keeper-inventory contradiction:
`evidence/verify/_index.md` advertises three flipping controls, while its
README, aggregate runner, and fresh aggregate output contain four. The adopted
`frame_scope.py` prose is also stale: it says the pinned statement is
unqualified even though the pinned repair explicitly requires `x > X_w`.

The repaired mathematical statement survived the fresh attack:

- the exact `x = 1` old counterexample is explicitly excluded by `x > X_w`;
- the first-descent derivation actually supplies the required proper-prefix
  frame;
- the corner window begins at
  `11235001691093021257303 > 1.35 X_w`;
- the display records
  `floor(T') = 11235001691093021257301`;
- the realisable-word envelope passes through `j = 122` and its cap-only
  method first fails at `(j,c) = (123,195)`;
- every frozen external consumer is either historical/generated, explicitly
  conditional and framed, or restricted to the corner window and `j <= 122`.

The self-extracting verifier is
`harness/lot2_l588/exact_audit.py`. It enumerates exponent compositions first,
solves their unique odd residue classes modulo `2^(c+1)`, and only then
cross-checks the literal odd map, sharing neither the author's start-first
enumeration nor its logarithm machinery. Run from the repository root:

```sh
ulimit -t 300
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/exact_audit.py --root .
```

Its frame, modulus, and coverage-repair controls each turn exactly one named
leg red. The report is `report.md`.

Any successor wording about the `j = 123` obstruction must preserve its
proved scope: the displayed chain and realisability caps cannot yield a
frame-free envelope there. The dossier does not prove that every conceivable
frame-deletion argument must use residue classes.
