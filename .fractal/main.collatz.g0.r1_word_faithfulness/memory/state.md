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
`math/g0_cycles/L588_corner_window_word_faithfulness/` (card, `_proof.md`,
`evidence/`; candidate proof awaiting adversarial audit,
`depends_on: []`). Statement: unconditional ascent faithfulness from
`rho > 0`; descent faithfulness over the complete explicit window and the
strict horizon in the above-floor frame (every prefix value
`> X_w = 8.32e21`; threshold `<= (x/mu)Theta*`, `mu` the prefix minimum,
certified `Theta* < 8.3185621513e21`), with a word-level frame surrogate
needing no orbit values; the frame deleted OUTRIGHT on the initial
sub-horizon `1 <= j <= 122` (clause (iv), the realisable-word envelope
`RHO(j,c) = 3^{j-1} + SUM 3^{j-1-i} min(2^{c-(j-i)}, 4^i X*)`), with the
exact method ceiling certified at `(j,c) = (123,195)`: the extremal
cap-feasible word `(c-j+1, 1, ..., 1)` carries
`3^122(1+2^73) - 2^195 >= floor (2^195 - 3^123)`, so every residue-blind
cap envelope fails at `123` and extension needs residue-class
information. Corner floor exact: `floor(T') = 11235001691093021257301`;
explicit odd window `[11235001691093021257303, 17233559145553948757361]`;
odd population `2999278727230463750030`. Evidence green — re-run with
output read, `ALL 40 CHECKS PASSED`, exit 0, ~2 s. The window floor has
been re-derived independently of the dossier's own log series (CPython
`decimal`, prec 120) and matches to the last digit. The card's one
offending display (`217.86\ldots`, the parser reads only literal `...`)
is repaired. Own-chain audit verdicts: SURVIVED (see audits page — the
pre-clause-(iv) dossier, and the clause (iv)/display package under an
independent re-implementation with byte-identical cross-runs and a
clean patched-tree display audit). Ledger row current.

**Bar fit, settled and honest.** Against the `full_window` r1 plank the
dossier delivers *the bar's named partial credit, exactly scoped* — the
sub-horizon `1 <= j <= 122`, unconditional over the complete window —
plus the framed full-horizon theorem, and the plank itself carries a
defect. The plank's parenthesis pins the constant `8.32e21` to the raw
proper-prefix threshold; that is true in exactly one frame, `mu >= x`.
In the card's `mu > X_w` frame the certificate delivers only
`x/1.0001728` (`1.123306e22` at the window floor); unframed, the
parenthesis implies the plank's own main sentence — the window floor
exceeds `8.32e21` by `1.350361` — so no certificate can discharge it
short of settling the open sentence. The plank as written is
unsatisfiable by an evidence-bearing claim; the framed form is exactly
what the census consumes (route link 2 rides L2's minimum rotation,
tier 2: the predicate is only ever read at a cycle minimum, where
`mu >= x`). Door + consumer replacement prose radioed to the parent
with the full argument: msg `3F45E865`, p6. The unframed sentence at
`123 <= j < J` for prefixes reaching `X_w` remains neither proved nor
refuted (isolated-lattice-point obstruction: any violating word has
modulus `2^{c_j+1} >= 2^196` against a window `< 2^73` wide).

**Completion blockers.**

- *Healed by the parent's `cover/` commit `cca1dc2a`* (merge it at
  PREPARE): the dangling `L587/evidence/cover/_index` wikilink, and
  L587's `evidence/main.py` cover probe. Verified in a scratch
  post-merge tree — the leg runs to `ALL PROBES GREEN`, exit 0, 146 s;
  the two `reflint` lines and the math-lint cover issue die with it.
- *Still open — `tools display-gate` red post-merge on two parent-owned
  sites* (`.../ks_mass_duplication_tail/evidence/sharpness_check.py:143`
  ROUND-DOWN and `.../location_threshold_1_over_log3/_index.md:26`
  ROUND-UP — the latter no ellipsis can repair). This node's own line
  is fixed; the rule is `tools/tools/core/display_extinction.py:132-138`.
  Escalated with full evidence: radio `9DE938BD`, p8. The finish is
  lawful only once those two are repaired by the parent or this leaf is
  authorised to repair them.
- *Not a blocker, but a dirt source at COMMIT:* L587's
  `evidence/mag2_census/main.py` `shutil.rmtree`s its `output/` and
  never rewrites `output/_index.md`, so a battery run ends with that
  tracked generated page deleted (escalated: radio `BB55D05E`, p6).
  Finishing recipe: run the battery, then `wiki update --path math`
  once more to regenerate the page, then commit clean.

**Finishing iteration recipe** (first iteration whose SYNC reads the
parent's display fixes landed, or an authorization): PREPARE merges
`cca1dc2a`+; run `bash <node>/scripts/test.sh` (expect green through
the full battery — the L588 leg prints `ALL 40 CHECKS PASSED`);
`wiki update --path math` to restore the mag2 page; commit; send the
held completion radio below (re-verify its run line against the fresh
battery output first); `fractal node finish` in the same iteration,
before the reserve line.

**Held completion radio** (send to `main.collatz.g0`, priority 7,
subject `L588 COMPLETE — r1 word-faithfulness: the bar's named partial
credit (sub-horizon, exactly scoped) + the framed full-horizon theorem
the census consumes; evidence green; audit open`):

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

**Battery ground truth (each gate run individually, real exit codes).**
Pre-merge, with this node's fixes filed and the mag2 page restored:
`tools ledger --check` 0; `tools reflint` 1 (two L587 dangling cover
links); `tools display-gate` 1 (offending 3, all parent-owned — this
node's line is out of the list); `wiki lint --path math` 1 (1 issue =
the L587 cover link; notes all on parent pages); `wiki lint` on `wiki/`
and `helm/` 0. Post-merge: only `display-gate` stays red, offending
exactly the two parent-owned sites. All 28 post-merge touched evidence
legs exit 0 (run in a scratch post-merge copy; digests recorded).
`test.sh` masks later failures because `set -e` aborts at the first
red line. The earlier memory lines "the pinned test.sh battery passes
regardless" and "the sole red line is the L587 wikilink" were both
wrong — recorded as memory misses.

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
- Unrestricted all-j equivalence is not provable by the section-2 carry
  bound (linear in 1/mu; post-descent close returns x_j ∈ [x, x+r_j) are
  not excluded); it IS proved on 1 <= j <= 122 by the realisable-word
  envelope RHO(j,c) = 3^{j-1} + SUM_{i>=1} 3^{j-1-i} min(2^{c-(j-i)},
  4^i X*) (dossier clause (iv), proof §8), whose first failure (123, 195)
  is the exact ceiling of the METHOD: the extremal cap-feasible word
  (c-j+1, 1, ..., 1) already meets the floor there, so every
  residue-blind cap envelope fails at 123, whatever its constants (the
  (3/2)^{j-1} chain scale brackets the floor as
  (3/2)^125 < T'_odd <= (3/2)^126). x = 1, j = 1 attains the threshold
  (sharpness witness).
- Past j = 122 a frame-free violation needs c_j >= 195 (2^194 < 3^123),
  so its realising residue class has modulus 2^{c_j+1} >= 2^196 against
  a window 5998557454460927500058 < 2^73 wide — at most one window
  integer per word, modulus/width >= 2^123. The class modulus is
  2^{c_j+1}, not 2^{c_j}: verified on the length-17 word of x = 165
  (invariant under +k 2^28, broken under +k 2^27) and on x = 7, j = 6
  (2^14 versus 2^13); both exhibits run in the evidence.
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
