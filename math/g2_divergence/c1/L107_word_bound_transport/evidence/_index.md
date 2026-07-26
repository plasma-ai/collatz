---
name: g2_divergence/c1/L107_word_bound_transport/evidence
desc: |
  Machine evidence for L107: exhaustive word enumeration on two
  concrete size-law devices (integer device with true-tree O
  availability; free-word device), both signs and several anchors,
  verifying the exponent ceiling, the per-depth word bound with
  its sharper binomial form, the decorated-truncation bound, and
  the free-device near-attainment of the combinatorics. Exact
  arithmetic only.
tags: []
sources: []
created: 2026-07-23T21:36:35Z
updated: 2026-07-24T03:39:31Z
---

# g2_divergence/c1/L107_word_bound_transport/evidence

[[g2_divergence/c1/L107_word_bound_transport/_index|..]]

[[g2_divergence/c1/L107_word_bound_transport/evidence/main.py|main.py]]: Exhaustive
word enumeration in exact arithmetic on the integer and free-word
devices, both signs and all seed anchors: the exponent ceiling
E(w) <= 2d + lg(x) (with slack so boundary violations are caught),
the per-depth word bound in both binomial and power forms, the
decorated-truncation bound, and the free-device attainment of the
word-count ceiling within 4^d. Deterministic, well under 1 s.

[[g2_divergence/c1/L107_word_bound_transport/evidence/verify/_index|verify/]]:
Second-route check for L107 from the fresh-context adversarial round: a genuine
k = 2 R1 element model with adversarial rotating lift choices -- the only
harness anywhere exercising k >= 2 and schedule choice -- exhaustively
enumerated with size-only pruning both signs against (a)/(b)/(c), plus an
independent sharper elementary ceiling (E(w) <= d + lg x for eps = +1 from the
size codomain alone) and a DP recount of the weak-compositions identity. Exit
0 = all legs pass.

***

`main.py` certifies the accounting of (a)-(c) cell by cell over a
printed uniformity grid (2 devices x 2 signs x anchors x depths)
and checks non-vacuousness: on the free-word device from the
size-1 anchor the word-count ceiling of (b) is attained within the
analysis factor 4^d. The free device is not an R1 element model
(its O is available where R1's O-domain law forbids it); what it
certifies is the combinatorics, never R1-internal tightness.
Deterministic; both modes run in well under a second.
