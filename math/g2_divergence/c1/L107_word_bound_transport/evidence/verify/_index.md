---
name: g2_divergence/c1/L107_word_bound_transport/evidence/verify
desc: |
  Second-route check for L107 from the fresh-context adversarial
  round: a genuine k = 2 R1 element model with adversarial rotating
  lift choices -- the only harness anywhere exercising k >= 2 and
  schedule choice -- exhaustively enumerated with size-only pruning
  both signs against (a)/(b)/(c), plus an independent sharper
  elementary ceiling (E(w) <= d + lg x for eps = +1 from the size
  codomain alone) and a DP recount of the weak-compositions
  identity. Exit 0 = all legs pass.
tags: []
sources: []
created: 2026-07-24T03:18:43Z
updated: 2026-07-24T03:18:43Z
---

# g2_divergence/c1/L107_word_bound_transport/evidence/verify

[[g2_divergence/c1/L107_word_bound_transport/evidence/_index|..]]

[[g2_divergence/c1/L107_word_bound_transport/evidence/verify/main.py|main.py]]:
Clean-room from the filed statement: exhaustively enumerates a
genuine k = 2 R1 model with an adversarial rotating lift schedule,
both signs, under size-only pruning (no use of the (a) ceiling),
checking the exponent ceiling, both count forms, and the decorated
truncation bound on every word. Also derives and checks the sharper
R1-entailed ceiling E(w) <= d + lg x at eps = +1 and recounts the
weak-compositions identity by an independent DP; exact Fractions
only.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the c1 missing-ingredient band during L107's adversarial
verification round and committed here with one committer repair,
declared: the verifier's staged copy applied the leg-[3] DP
prefix-sum d times (counting exact-sum compositions) while comparing
against the sum-at-most form binom(B+d, d); the committed copy runs
the slack-variable round (d + 1 prefix sums), which is the identity
the claim's binomial form actually uses. Everything else is
verbatim. It is fully independent of the primary
[[g2_divergence/c1/L107_word_bound_transport/evidence/_index|evidence]]
harness: the k = 2 model, its adversarial lift schedule, and the
enumerator are built from the filed statement's restated size laws
alone.

**What it closes.** The primary harness exercises two k = 1-shaped
devices only. This route enumerates a genuine k = 2 class member
with a rotating adversarial lift schedule -- schedule choice and
k >= 2 are exactly the quantifiers the claim advertises and the
primary never varies -- with size-only pruning (no use of the (a)
ceiling, breaking the primary enumerator's mild circularity), and
checks (a), both count forms of (b), and (c) on every enumerated
word, both signs. The sharper-ceiling leg additionally confirms the
size codomain alone forces E(w) <= d + lg x at eps = +1, the
tightness remark recorded on the r1_internal_tightness door.

**Running it.** `python3 main.py` (< 1 s; flags ignored -- quick and
full are identical; exit 0 = green).
