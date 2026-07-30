---
name: state
desc: |
  Working state of the L588 charge: the reconstructed mechanism, the
  plan-time probe numbers, and the filing conventions. Describes what
  stands, not when it landed.
tags: []
sources: []
created: 2026-07-29T20:29:57Z
updated: 2026-07-29T20:29:57Z
---

# state

## Standing

The L588 dossier is FILED at
`math/g0_cycles/L588_corner_window_word_faithfulness/` (card, _proof.md,
and evidence/main.py; candidate proof awaiting adversarial audit,
`depends_on: []`): statement strengthened beyond the plan's pre-descent
frame to the above-floor frame (every prefix value > X_w = 8.32e21;
threshold <= (x/mu) Theta*, mu = min prefix value, certified
Theta* < 8.3185621513e21), plus a word-level sufficient frame condition
needing no orbit values. Corner floor exact: floor(T') =
11235001691093021257301; explicit odd window
[11235001691093021257303, 17233559145553948757361]. Evidence green at
the filed path (ALL 32 CHECKS PASSED, exit 0, ~2 s; `--deep-anchor`
documents the optional full-horizon scan). REVIEW audit verdict:
SURVIVED (see audits page). RESOLVE's full-range C cross-check (all
j < J, 44 running minima = ladder rungs) stands in
`tmp/resolve/rerun/` with digests. Ledger row regenerated; test.sh
battery passes.

**Known blocker for a strictly-clean lint line, parent-owned:**
L587's evidence card (committed at the spawn baseline) wikilinks a
`cover/` probe never committed — the sole `wiki lint --path math`
issue; radioed to the parent (msg E4BB1E80). Out of this node's write
fence; the pinned test.sh battery passes regardless.

## The charge

Mint and prove L588 — descent word-faithfulness at the corner window —
per the r1 bar of
`math/g0_cycles/L369_corner_slice_2e58/doors/full_window/_index.md`.
Claim directory (REVIEW files it):
`math/g0_cycles/L588_corner_window_word_faithfulness/`. Exactly id L588,
never another. Unconditional statement, explicit integer constants,
`depends_on: []`.

## Mechanism (reconstructed and probe-verified)

- Syracuse frame: 2^{c_j} x_j = 3^j x + rho_j;
  r_j = rho_j/3^j; 2^{eps_j} = (x + r_j)/x_j, eps_j = c_j − j·log2(3).
- Ascent faithfulness = rho > 0, unconditional (bar's clause verbatim).
- Descent failure at j ⟺ x ≤ rho_j/(2^{c_j} − 3^j) ⟺ x_j ∈ [x, x + r_j).
- Pre-descent frame (x_i ≥ x for i < j — the census/cycle-minimum frame):
  r_j ≤ (j/3)(1 + 1/(3x))^{j-1}; one-sided CF bound eps_j ≥ δ(j) =
  ⌈jα⌉ − jα ≥ δ(ladder rung). Envelope max over j < J* ≈ 8.318e21
  ≤ 8.32e21 < T' (corner cell floor ≈ 1.1e22).
- UNRESTRICTED all-j equivalence is NOT provable this way (post-descent
  close returns x_j ∈ [x, x+r_j) are not excluded); the claim states the
  pre-descent frame and a scope note. x = 1, j = 1 attains the threshold
  (sharpness witness).
- Horizon: J* = 137528045312 IS a convergent denominator of α = log2 3
  (upper side, δ(q_23) ≈ 1.296e-12); at j = J* the threshold bound jumps
  to ≈ 5.1e22 > window floor — the envelope dies exactly at the
  convergent; that is the named obstruction to extension.
- Top ladder rungs: q_21 = 6586818670 (δ ≈ 1.4600e-11);
  q_21 + q_22 = 72057431991 (δ ≈ 7.946e-12); argmax stretch is
  [q_21+q_22, q_23).
- One-sided ladder lemma, elementary proof: consecutive upper rungs
  (q,p), (q+q_low, p+p_low); unimodular basis ((q,p),(q_low,p_low));
  (j,⌈jα⌉) = u(q,p) + v(q_low,p_low); 0 < err < δ(rung) forces u ≥ 1
  then v ≥ 1, so j ≥ q + q_low.
- α-enclosure stdlib-only: exact Fraction series (ln 2 = Σ 1/(k 2^k),
  ln(3/2) = Σ 1/(k 3^k)) with geometric tail bounds; ~1e-60 suffices
  (corner clause needs K·err ≪ δ_c ≈ 1.3e-22, K ≈ 2.06e20).
- Corner clause: T' = (1 − (2/3)^K)/(2^{δ_c} − 1) > 8.32e21 certified;
  (2/3)^K < 1e-17 via exact check 2^100·10^17 < 3^100.

## Foundations (live-read; re-read every PREPARE)

L1/L2 tier 2; L369/L371 tier 1; L227–L230 tier 1 conditional
(descriptive constants only — L588 consumes none of their hypotheses);
L573/L574/L575 REFUTED — never lean on them; L526 open shell. Scout
survey = design input only.

## Filing conventions (from L587, the freshest parent mint)

`status: open`, NO tier field, desc opens "Open claim (candidate proof
awaiting adversarial audit):", Roadmap: delivered boxes + open act = the
independent adversarial audit with author-chain's highest-risk surfaces
named. Tier language nowhere in tracked content. Evidence: stdlib,
deterministic, exit 0 = green, runtime documented; legal homes
(util/ assets/ output/). Gates before commit: `tools ledger --check`,
`tools reflint`, `wiki update --path math`, `wiki lint --path math`,
pre-commit outside math/lean.

## Loop wiring

ATTACK (codex, detached) writes ONLY `$NODE_DIR/tmp/attack/`
(SUMMARY.md first line = current iter ref); CONVERGE/RESOLVE stage in
their `promote/` trees; REVIEW alone files tracked paths; COMMIT posts
the outbox line. Completion radio: parent `main.collatz.g0`, claim id +
evidence run line; partial credit named exactly if scoped down.
