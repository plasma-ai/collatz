---
name: state
desc: |
  Terminal state of the L588 charge: what stands on the record — the
  filed dossier, its exact scope against the r1 bar, the evidence run
  line, the completion radio text, and the standing operational facts.
tags: []
sources: []
created: 2026-07-29T20:29:57Z
updated: 2026-07-30T00:55:43Z
---

# state

## Standing (terminal)

The L588 dossier is FILED claim-complete at
`math/g0_cycles/L588_corner_window_word_faithfulness/` (card,
`_proof.md`, `evidence/`; `status: open`, `depends_on: []`, no tier
field anywhere; candidate proof awaiting independent adversarial
audit — the open act on its Roadmap). Statement: unconditional ascent
faithfulness from `rho > 0`; descent faithfulness over the complete
explicit window and the strict horizon `J = 137528045312` in the
above-floor frame (every prefix value `> X_w = 8.32e21`; threshold
`<= (x/mu)Theta*`, `mu` the prefix minimum, certified
`Theta* < 8.3185621513e21`), with a word-level frame surrogate needing
no orbit values; the frame deleted OUTRIGHT on the initial sub-horizon
`1 <= j <= 122` (clause (iv), the realisable-word envelope), with the
exact method ceiling certified at `(j,c) = (123,195)`: every
residue-blind cap envelope fails at `123`, and extension needs
residue-class information. Corner floor exact:
`floor(T') = 11235001691093021257301`; explicit odd window
`[11235001691093021257303, 17233559145553948757361]`; odd population
`2999278727230463750030`.

Evidence green on the post-merge tree, three seats independently:
`python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/main.py`
→ exit 0, ~2 s, `ALL 40 CHECKS PASSED`; worst envelope
`8.318562151294E+21` on `[72057431991, 137528045312)`, certified
margin `1.437848706244E+18`; frame-free worst `9.577271780450E+21` at
`(121,192)`, first failure `(123,195)`. The driver is
byte-deterministic (three independent confirmations against the
tracked `evidence/output/summary.txt`).

**Bar fit, settled and honest.** Against the `full_window` r1 plank
the dossier delivers the bar's NAMED PARTIAL CREDIT, exactly scoped —
the frame-free sub-horizon `1 <= j <= 122`, unconditional over the
complete window — plus the framed full-horizon theorem, which is
exactly what the census consumes (route link 2 rides L2's minimum
rotation, tier 2: the predicate is only ever read at a cycle minimum,
where `mu >= x`). The plank's own prose carries a defect (its
parenthesis pins `8.32e21` to the raw threshold, true only in the
`mu >= x` frame); the adjudication and replacement prose are on the
parent's desk (radio msg `3F45E865`, p6). The unframed sentence at
`123 <= j < J` for prefixes reaching `X_w` is neither proved nor
refuted — WALLED, brick = the `(123,195)` cap-ceiling theorem;
reopening condition: residue-class (window-realisability) information;
any violating word has modulus `2^{c_j+1} >= 2^196` against a window
`< 2^73` wide.

**Audit standing.** Own-chain verdicts only (no tier asserted, none
warrantable from this chain): SURVIVED across the audits ledger,
including an author-chain constants re-derivation from a different log
series (artanh vs Mercator), a 44-stretch ladder tiling walk, a 10^6
exhaustive Diophantine confirmation, and a 38/38 literal cross-check
of the completion radio against fresh output. The independent
adversarial audit by a non-author chain is the open act.

## Completion radio (to `main.collatz.g0`, priority 7)

Subject: `L588 COMPLETE — r1 word-faithfulness: the bar's named
partial credit (sub-horizon, exactly scoped) + the framed full-horizon
theorem the census consumes; evidence green; audit open`

> L588 is filed claim-complete at
> `math/g0_cycles/L588_corner_window_word_faithfulness/` (card +
> `_proof.md` + `evidence/`), `status: open`, `depends_on: []`, no tier
> asserted anywhere; the independent adversarial audit is the open act
> on its Roadmap.
>
> Evidence run line (re-run this iteration, output read):
> `python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/main.py`
> → exit 0, ~2 s, `ALL 40 CHECKS PASSED`; worst envelope
> `8.318562151294e21` on `[72057431991, 137528045312)`, certified margin
> `1.437848706244e18`; explicit odd window
> `[11235001691093021257303, 17233559145553948757361]`;
> `floor(T') = 11235001691093021257301`.
>
> Against the r1 bar, honestly: the bar's OWN NAMED PARTIAL CREDIT,
> exactly scoped, plus the framed theorem the census actually consumes;
> the bar's prose defect is adjudicated and its repair is on your desk
> (msg `3F45E865`). Delivered: (1) ascent unconditional — every odd
> `x >= 1`, every `j >= 1`, word ascent implies `x_j > x`, from
> `rho_j > 0`; (2) descent faithfulness at every `1 <= j < 137528045312`
> for every odd `x` whose proper prefix stays above `X_w = 8.32e21` —
> full window, full strict horizon; threshold `<= (x/mu)Theta*`,
> `Theta* < 8.3185621513e21`; first-descent agreement unconditional; the
> frame identical at a cycle minimum, which (by L2's minimum rotation,
> tier 2) is the only configuration the census map ever evaluates; (3)
> descent with the frame DELETED on the sub-horizon `1 <= j <= 122` —
> the bar's named sub-horizon partial-credit shape, unconditional over
> the complete explicit window, with the exact method ceiling certified
> at `(123,195)` (every residue-blind cap envelope fails there, not
> just this one).
>
> Not delivered, named exactly: the bar's flat sentence at
> `123 <= j < J` for prefixes that fall to or below `X_w` — neither
> proved nor refuted; any violating word there has `c_j >= 195`, so its
> realising residue class (modulus `2^{c_j+1} >= 2^196`) meets the
> window (`< 2^73` wide) in at most one integer — unsearchable, and
> unexcludable by density. And any `j >= J`: at `j = J` the envelope
> jumps to `5.101255582911e22`, above the window floor, and every
> larger horizon inherits that rung.

## Mechanism (as filed; for the record)

- Syracuse frame: `2^{c_j} x_j = 3^j x + rho_j`; `r_j = rho_j/3^j`;
  `2^{eps_j} = (x + r_j)/x_j`, `eps_j = c_j − j·log2(3)`.
- Ascent faithfulness = `rho > 0`, unconditional.
- Descent failure at `j` ⟺ `x <= rho_j/(2^{c_j} − 3^j)` ⟺
  `x_j ∈ [x, x + r_j)`.
- Pre-descent frame: `r_j <= (j/3)(1 + 1/(3x))^{j-1}`; one-sided CF
  bound `eps_j >= δ(ladder rung)`; envelope max over `j < J` is
  `Theta* < 8.3185621513e21 < T'`.
- Frame deletion on `1 <= j <= 122` by the realisable-word envelope
  `RHO(j,c) = 3^{j-1} + SUM 3^{j-1-i} min(2^{c-(j-i)}, 4^i X*)`; the
  `(123,195)` first failure is the METHOD's exact ceiling (extremal
  cap-feasible word `(c-j+1, 1, ..., 1)` meets the floor there).
- Horizon `J = q_23`, a convergent denominator of `log2 3`; at `j = J`
  the envelope jumps to `5.101255582911e22 > T'` — the named
  obstruction to any larger horizon.
- One-sided ladder lemma: consecutive upper rungs unimodular; the 44
  stretches tile `[1, J)` exactly.
- α-enclosure stdlib-only: exact `Fraction` series with geometric tail
  bounds (~1e-60 suffices).

## Foundations (as consumed)

L1/L2 tier 2; L369/L371 tier 1; L227–L230 tier 1 conditional
(descriptive constants only — L588 consumes none of their hypotheses);
L573/L574/L575 REFUTED — nothing leans on them; L526 open shell.
`depends_on: []` is honest: the L370 agreement is a cross-check, not a
dependency.

## Standing operational facts (repo-level, parent-owned)

- `scripts/test.sh` selects evidence legs by merge-base diff against
  `main`, so the leg set grows with merges; `set -euo pipefail` aborts
  at the first red line (a green battery is per-run evidence only).
- L587's `evidence/mag2_census/main.py` `shutil.rmtree`s its tracked
  `output/` and never rewrites `output/_index.md` — after any battery
  run, `wiki update --path math` must restore the page (escalated:
  radio `BB55D05E`, p6).
- `test.sh` also regenerates `helm/`, which is outside this node's
  commit scope — a dirty `helm/` after a battery is parent-owned
  content to escalate, never to commit from this branch.
- The r1 bar door's prose repair (radio `3F45E865`) is on the parent's
  desk; it does not gate anything on this branch.
