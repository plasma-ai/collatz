---
name: spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor
desc: |
  The sustainable-class residue floor: ∃G_V ↑ ∞ with the least odd seed
  realizing a V-sustainable pd-interval of clock length L bounded below
  by G_V(L) — any growing G_V finitises (S) with an explicit F(B). The
  fixed-t rung is candidate-proved: a prefix with exactly t zero letters
  forces log2(n+1) ≥ (j−t)/Σ_{r≤t}(log2 3)^r, exhaustively consistent to
  j = 60, t ≤ 6. The printed shelf holds no antecedent; Rozier's Lemma
  6.1 is the solved supercritical base case; the two named obstructions
  (t growing linearly on sustainable intervals; the factor-vs-prefix
  bridge) are the lead's open content.
tags: []
sources: []
status: open
created: 2026-07-30T09:20:00Z
updated: 2026-07-30T08:21:36Z
---

# spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/_index|evidence/]]: The fixed-t floor's machine face: residue_floor.py enumerates
min I_0(j, j-t) exactly by cylinder residues (validated against a
direct carry recurrence through j = 12); check_proved_floor.py checks
every enumerated minimum against the candidate proof's rational
certificate floor(log2(n+1))*(8^(t+1)-5^(t+1)) >= 3*5^t*(j-t). main.py
runs both bounded (j <= 20, t = 2..6) and exits 0 iff all checks pass.

***

**Status: open (tier 0, author-recorded). The floor statement is a
conjecture; the fixed-t rung is a candidate proof with an exhaustive
machine face; nothing is a claim of record.**

## The floor statement (conjecture — the lead)

With `I_0(j, q)` the odd seeds `n < 2^j` whose first `j` shortcut-parity
letters contain exactly `q` ones (Terras bijection: one residue class
mod `2^j` per word):

> **(G_V floor.)** For every `V ≥ 1` there is `G_V(L) → ∞` such that any
> odd `n` whose orbit realizes a V-sustainable pd-interval of clock
> length `L` — with the prefix-through-window selection: the whole
> initial segment ending at the window — satisfies `n ≥ G_V(L)`.

Any growing `G_V` finitises: `SUST_T(B, V) ≤ G_V^{-1}(2^B)` gives (S)
with an explicit `F(B)` — (S) being a sufficient condition for L527,
strictly stronger unless finitised, never a reduction. The floor is the
first candidate on this ladder strictly weaker than L529 (it does not
preclude divergence, only cheap divergence at every bitlength) yet
sufficient for the sandwich rung. It is bar-lawful against the
rank-1 door's obstruction record (consumes the seed's bitlength
structurally, through the cylinder residue `R_N` of L600/L601 — never as
cardinality) and against the
[[spine_potential/L527_g1_tower_kill/leads/rdx_finitisation_splitting/_index|w* wall]]
(an integer floor is not a universal implication from word-level laws:
the ghost has no integer residue, and the rare-dips witnesses cannot be
posed against it). Sign-site: the `x + 1` depth shift and the carry
inverses `2^{−l} mod 3^k` — the floor object is carry-determined.

## The fixed-t rung (candidate proof; the solved base)

> **(Fixed-t prefix floor.)** If the first `j` shortcut-parity letters of
> a positive seed `n` contain exactly `t` zeros, then with
> `A_t = Σ_{r=0}^{t} (log₂3)^r`:
>
>     log₂(n + 1) ≥ (j − t)/A_t,   i.e.   n ≥ 2^{(j−t)/A_t} − 1.

*Proof sketch.* Split the one letters into at most `t + 1` maximal runs
of lengths `d_0, …, d_{r−1}`, `D_k = Σ_{i<k} d_i`. At odd steps
`T(x) + 1 = 3(x+1)/2`; at even steps `T(x) + 1 ≤ x + 1`; so the start
`y_k` of the `k`th run has `log₂(y_k + 1) ≤ B + (log₂3 − 1)·D_k` with
`B = log₂(n+1)`. A run of `d_k` consecutive odd letters requires
`2^{d_k} | y_k + 1`, so `d_k ≤ B + (log₂3 − 1)·D_k`, hence
`D_{k+1} ≤ B + log₂3·D_k`, and induction gives `q = D_r ≤ B·A_t`. No
termination, distinctness, pd, or future-orbit assumption is used;
leading/consecutive zeros only reduce the run count; a prefix-truncated
final run still forces its observed divisibility. The exact certificate
`log₂3 < 8/5` (from `3^5 < 2^8`) yields the rational form
`log₂(n+1) > 3·5^t·(j−t)/(8^{t+1} − 5^{t+1})`. At `t = 1` the shape
recovers Rozier's one-zero bound with `j − 1` in place of the sharper
printed `j` — a genuine generalization in `t`, not a reproof of the
endpoint constant.

Machine face (`evidence/`): two independent enumerators of
`min I_0(j, j−t)` agree on every row through `j = 24`; the exhaustive
exact enumeration through `j = 60`, `t ≤ 6` (56,048,997 zero-position
patterns) shows no finite-range collapse (minima at `j = 60` carry 47,
45, 44, 38, 37 bits for `t = 2..6`); all 280 enumerated minima pass the
rational certificate with minimum integer slack 162.

## The printed shelf (why this lead is the near-miss's missing face)

The literature's only proved seed floors stop at criticality: Rozier
2017 (arXiv 1510.01610) proves the entropy floor for ones-ratios
`r ≤ r_H ≈ 0.609` on distinct-term windows (Theorem 2.6), the exact
`min I_0(j,q) = 2^{j−2q}` at `r ≤ 1/2` (Lemma 2.4), and — the one
printed floor strictly inside the supercritical regime — the
one-even-letter closed form `min I_0(j, j−1) ≥ 2^{j/(1+log₂3)} − 2`
(Lemma 6.1, by inverse powers of 2 mod `3^k`); his Lower Bound
Hypothesis (all ratios, polynomial correction) sits strictly above the
whole sandwich (LBH ⟹ full Collatz via his Lemma 3.1, whose selection
consumes the tail and the bitlength lawfully). Between the proved
stratum and the conjectural stratum (LBH; Rozier–Terracol Conjectures
6.1/6.2, each implying full Collatz) the shelf is empty: no printed
statement is equivalent to, implied by, or between (S_tail) and (S), and
the printed depth-demand shelf contains exactly the local 2-adic cap
`d ≤ log₂(x+1)` — the sustainable-horizon object has no printed
antecedent. The fixed-t rung above generalizes the Lemma 6.1 mechanism
from `t = 1` to every fixed `t`.

## The two named obstructions (the open content)

1. **t grows on sustainable intervals.** `A_t ≈ (log₂3)^t` degenerates
   exponentially; on a V-sustainable interval the zero count `t` is
   generally proportional to the clock length, so the fixed-t floor is
   vacuous there. The needed step: cap the *effective* `t` using the
   sustainable class's own structure — the R-A pd-sparsity law prices
   the class's clock/depth geometry (sustained stretches bank more than
   `2/5` of clock in odd mass plus `V/5` per anchor); whether that
   converts into a sub-linear effective zero count, or into a different
   aggregation of the run inequality that survives linear `t`, is the
   posed sub-problem.
2. **The factor-vs-prefix bridge.** The floor charges the window's
   prefix; deep sustainable windows of a small seed are word-factors,
   and a residue floor for a factor constrains only `x_k mod 2^L` —
   content-free against a divergent value. The prefix-through-window
   selection avoids this only if the sustainable class is thin enough
   that prefix freedom is not free — the entropy pricing
   (`G_V(L) ≈ 2^{(1−H_V)L}`, the C-SUST linear-`F(B)` shape; observed
   SUST data run smaller) is heuristic, not proof.

Calibration inherited verbatim from the SUST lead: every enumerated or
sampled seed terminates, so finiteness on searched domains is a
triviality — the machine faces measure shape only and are no evidence
for (S).

## What would sharpen this

An adversarial walk of the fixed-t candidate proof (one page,
elementary); the `t = 2` closed-form parametrization through the Lemma
6.1 mechanism (two applications of the inverse-power structure) as a
sharper base; and either obstruction 1 or 2 turned into a posed
inequality — obstruction 1 first, since R-A already prices the class.

## Owner's grade (the front that owns this ladder)

**ADOPTED — rank 2 of the finitisation-gap intake.** A growing `G_V`
would finitise (S) with an explicit `F(B)` — this is a real instrument
design on the counting face, with the fixed-t rung candidate-proved and
an exhaustive machine face. The two named obstructions (t growing
linearly on sustainable intervals; the factor-vs-prefix bridge) are the
lead's honest open content and are claim-sized: spawn material for a
leaf if either resists two poses. Composes with the relaxation-wall
verdict (every size-aggregation floor caps at `d_V` bits — the counting
face must fund `G_V`, not a size floor).
