---
name: wall/wallb/d1/L226_blocked_corner_read/evidence
desc: |
  Machine evidence for L226: chain replay of the source, partner,
  and Phi-image at t = 1..10 + 87 with exact letters and margin
  identities (nu = 27 + 608·2^(2t), nu* = 27 + 527·2^(2t)), the
  exact undercut gap 3^4 2^(2t) with residue-match depth 2t, C2'a
  bookkeeping, the parity channel, germ shallowness, the
  germ-quiet staircase, the W2(i) identity, and the strictly
  negative span response. Exact integers in every verdict path.
tags: []
sources: []
created: 2026-07-24T02:00:00Z
updated: 2026-07-24T02:00:00Z
---

# wall/wallb/d1/L226_blocked_corner_read/evidence

[[wall/wallb/d1/L226_blocked_corner_read/_index|..]]

[[wall/wallb/d1/L226_blocked_corner_read/evidence/main.py|main.py]]:
Self-contained exact-integer replay of the blocked-corner family at t = 1..10
plus the t = 87 structural member: legs F1-F5 (source, partner, and Phi-image
chains with exact letters, margin identities, and closed-form numerators; the
nu* < nu undercut with gap 3^4 2^(2t); the blocked read; the C2'a residue
bookkeeping) and P1/S1-S4 (last-letter parity, germ coordinates, the T-orbit
staircase, the W2(i) back-propagation identity, the strictly negative span
response). `--quick` 92 checks, full 167; under 1 s either way.

***

One self-contained suite (the chain machinery, the certified D3
evaluator, and the exact response comparator are re-derived in-file).
Per replayed t: legs F1–F2 verify both chains forward with exact
letters (integrality, oddness, the words, the t-uniform fixed tail,
the margin identities, both closed-form numerators); F3 builds the
Phi-image, confirms numerator invariance and class transport, and
forward-verifies it as a realized c = +1 chain; F4 checks the exact
undercut gap 3^4 2^(2t) and the residue-match depth v_2(nu − nu*) =
2t, with the blocked read as arithmetic (letters >= 1, Phi adds 27,
26 <= 27); F5 checks C2'a on all three chains; P1 the last-letter
parities; S1 the germ coordinates (2, 1, and 2t+5 at the mirror); S2
the staircase formulas, exact 3/4 descent, and germ-quietness; S3 the
W2(i) identity D3(v_0) = max(6, D3(bottom) − 2·jend) by evaluating
both sides; S4 the strictly negative span response by exact integer
comparison. A header check certifies the stopping-rule constant
3^3 < 2^5 and the backward derivation of the fixed tail from v_4 = 1.

Runtimes: `--quick` executes 92 checks (t = 1..5 plus the t = 87
structural member) in well under 1 s; full mode executes 167 checks
(t = 1..10 plus 87), also under 1 s. Exit 0 = green in both modes.
