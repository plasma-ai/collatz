---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break
desc: |
  Open lead (a walling result with structure): what a fixed-window
  rung-to-rung transfer of the windowed coset minima can and cannot
  be -- the exact quantity that fails to transfer (the integer lift
  of the transported carry), a proof that the natural repairs are
  circular, and the measured binding structure
  (membership dead at two pairs, lift alone binding at the
  anchor-perfect pairs). Kills the cocycle-repulsion opener; the
  windowed-minimum door itself stays open. Tier-0 lead material.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-30T04:25:00Z
updated: 2026-10-08T01:55:27Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/_index|evidence/]]: Machine evidence for the rung-transfer break, labeled by what each
file actually checks: main.py asserts the refutations and both
circularity identities (exit 0 = green); adversarial.py asserts only
its four guarded-fragment R2 rows (membership, scalar, anchor-lift,
and onset outputs are printed reports); window_census.py prints the
census with no expected-value predicate. The asserting reproduction
of the report-only data is the independent verifier's legs.

***

**Independent corroboration.** The
[[research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/_index|transport_window_induction]]
route and the closed-form transport-shift law of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/_index|ladder_step_closure]],
which carries the shared identity layer, reproduce this dossier's anchor
phases on their own harnesses: the offset drifts 27 and 84 at the two
anchor-perfect pairs (the measured shifts δ = −27 / −84 below), the
β = 0 shifts 1686, 1001113 and 1146192361748037144726 of the
single-shift law, and the transported-sign rules. The 0-hit membership
walls are cited there from this dossier, not reproduced.

**Status: open.** What a fixed-window rung-to-rung transfer of
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s windowed
coset minima can and cannot be, with the exact quantity that fails to
transfer and a proof that the natural repair is circular. No bound is
produced here and no repulsion mechanism or divergence statement is
claimed, so the standing kill battery of the
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound
door]] does not attach; it attaches to any successor candidate posed
with content. Runnable evidence: `evidence/main.py` (the refutations
and both circularity identities; stdlib, exact integers, deterministic),
`evidence/adversarial.py` (the binding decomposition; only its four
guarded-fragment R2 rows are assertions — the membership, scalar,
anchor-lift, and onset quantities are printed reports), and
`evidence/window_census.py` (the exhaustive membership census, printed
as a report with no expected-value predicate).

**Verification and repair record.** Fresh-context adjudication by an
independent verifier (its report retained as
[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/verify/report|the
retained verification report under evidence/verify/]]) returned
**refuted-as-stated for the package as a whole**, with 12 of 14 asserted results
surviving on structurally disjoint legs: the three refutations, both
circularity identities and the pinned cocycle, the zero-hit membership
censuses and single-shift laws, the anchor-perfect lifts, the guarded
fragment with its four μ-rows, the 14-cell scalar data, the twin seam,
and the alternate-ladder robustness. Three defects were found, and
the text below carries a repair for each: the onset-within-one clause
is narrowed to the bit-length surrogate its battery actually prints,
with the two counterexample cells recorded below as the narrowing
witness; the CIRC-2 consequence sentence is reworded to the equivalence
the identity proves, not an impossibility; and the two author evidence
legs with no failing input (`window_census.py`, and all but the R2 rows
of `adversarial.py`) are relabeled as printed reports here and on the
evidence index. The verifier's independent legs reproduced those
quantities with assertions, but the legs are not retained in this tree, so
the report-only quantities rest on the printed reports and the retained
report's per-result verdicts. No surviving formula changes. The
arithmetic consumes no claim premise; identifying these residues with the
route's actual transported carries leans on the tier-0
ladder_step_closure identity, so that reading carries tier-0 standing.
The lead remains author-recorded.

**The objects (L568's pinned statement form; b = 0, ⟨2⟩-side).** Along
the transport spine `(3,2), (5,3), (8,5), (19,12), (27,17), (46,29),
(65,41), (84,53), (149,94)` put `e_k = 2^{A_k} − 3^{K_k}`,
`D_k = |e_k|`, `ε_k = sgn(e_k)`; for `σ ∈ {±1}` and `t ≥ 0`,

```
y_t = [σ 2^t D_{k-1}^{-1}]_{D_k} in (0, D_k),   s_t = (y_t D_{k-1} - σ 2^t)/D_k,
r_t = [s_t]_{D_{k-1}},   s_t = r_t + λ_t D_{k-1},   u = t mod ord_{D_{k-1}}(2),
```

a least-chain head being an odd `y` with `2y < D`, and the window
`[0, 200000)`. The step arithmetic behind the transport is the exact
conductor step identity of the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/_index|ladder_step_closure
lead]].

**Three refutations, exact.** All at `(5,3) → (8,5)`, `D_{k-1} = 5`,
`D_k = 13`, `5^{-1} ≡ 8 (mod 13)`:

- **(LIFT) The period-reduced transfer is false.** At `σ = +1`, `t = 9`:
  `y = 1` (a least-chain head and the window minimum), `s = (1·5 − 2^9)/13 =
  −39`, `r = [−39]_5 = 1` (itself the only least-chain head mod 5, so
  `B^tr = 1`), `ord_5(2) = 4`, `u = 1`. The transfer
  `y D_{k-1} ≥ D_k B^tr − 2^u` asserts `5 ≥ 11` — false. The discarded
  quantity is the integer lift `λ = (−39 − 1)/5 = −8`.
- **(COLL) The period-reduced coordinate does not determine the
  representative.** On the same cell and sign, `t = 1` and `t = 9` are both
  least-chain-head offsets with the identical reduced datum `(u, r) = (1, 1)`,
  but `y = 3` (with `λ = 0`) and `y = 1` (with `λ = −8`). Hence no function of
  `(u, r)` alone reconstructs `y`. This does not by itself exclude a transfer
  carrying an extra lift or absolute-index coordinate.
- **(CHAIN) Chain-head compatibility fails independently.** At `σ = −1`,
  `t = 0`: `y = [−5^{-1}]_{13} = 5` is a current least-chain head, but its
  exact carry is `s = (5·5 + 1)/13 = 2`, even, hence not a previous
  least-chain head. So a setwise transport of chain-deduped minima needs an
  offset-reanchoring statement on top of any lift control. The failure is at
  a non-minimizing offset, so it refutes the all-head interface, not a
  minimizer-only statement.

**(VAC) The fixed 200000-offset window is outside the guarded regime.**
Every spine conductor is below `2^{149}`, so at every non-base pair
`⌈(D_k − 2^{199999})/D_{k-1}⌉ ≤ 0`: the direct pinned-window formula is
numerically true and carries no transport content.

**(CIRC) The natural repair is the target restated — an identity.**
Exactly, at every pair, sign and offset:

```
λ_t · D_k · D_{k-1}  =  D_{k-1} y_t  −  D_k r_t  −  σ 2^t          (CIRC-1)
```

with `|D_{k-1} y_t − D_k r_t| < D_k D_{k-1}` throughout, so

```
λ_t  =  −σ 2^t/(D_k D_{k-1})  +  θ_t ,   θ_t = y_t/D_k − r_t/D_{k-1},  |θ_t| < 1.
```

Two consequences, both exact:

1. Writing `y_{t+1} = 2y_t − q_t D_k` and `r_{t+1} = 2r_t − p_t D_{k-1}`
   with wrap bits `p_t, q_t ∈ {0,1}` gives the integer cocycle
   `λ_{t+1} = 2λ_t + p_t − q_t`; by (CIRC-1) its partial sums are
   **pinned**, `Σ_{j<t} 2^{t-1-j}(q_j − p_j) = −λ_t` identically. So the
   wrap-bit differences are not a free object: a statement forbidding
   "long biased runs" of `p_t − q_t` at the minimizing offsets is a
   statement bounding `y_t` there.
2. With the winding defect `Ω(t) := D_k λ_t D_{k-1} + σ(2^t − 2^u)`,

```
Ω(t)  =  D_{k-1} y_t  −  D_k r_t  −  σ 2^u                          (CIRC-2)
```

   identically, so the "reconstruction"
   `y_t D_{k-1} = D_k r_t + σ 2^u + Ω(t)` is a tautology. Since
   `r_t = [−σ 2^t D_k^{-1}]_{D_{k-1}}` and `u` are functions of `t` alone,
   `Ω(t) ≥ −E` **is** `y_t ≥ (D_k r_t + σ 2^u − E)/D_{k-1}`.

**Therefore a winding-repulsion hypothesis of that shape is no
reduction: by (CIRC-2) it is the windowed bound itself restated, so
posing it assumes the target** — an equivalent proof obligation, not a
proved impossibility (an independent proof of it would be an
independent proof of the bound) — and the escape via the wrap-bit
cocycle is the same circle. What survives as a genuine unknown
of the rung-recursion route is only the head/window re-anchoring
interface — whose membership form is measured dead at the pinned window
below, leaving the dominance form stated there as the route's single
open interface. This entry walls the cocycle-repulsion opener, not the
windowed-minimum door.

**The break is binding, with structure.** Attempts to route a k−1→k
transfer of the pinned-window minima AROUND the named break fail at
every tested pair, and the two break components are each separately
exhibited as the sole obstruction at some pair:

- **The membership (head-window) interface is dead as a uniform
  hypothesis.** Looking EVERY reduced carry `r_t`, t ∈ [0, 200000), up
  in the PREVIOUS rung's pinned-window value dictionary (both prev
  signs): at `(46,29)→(65,41)` and `(65,41)→(84,53)`, **0/200000 hits at
  both signs and both prev-sign windows** — not one carry in the entire
  pinned window is a value the previous pinned window ever takes.
  Nothing for a previous windowed bound to bite on.
- **Where membership lives, the shift law is exact over the whole
  window.** At the hit-carrying pairs the census finds EXACTLY ONE
  distinct shift `(τ − t) mod ord` across all 200000 offsets: 1686 at
  `D_p = 7153` (200000/200000 hits), 1001113 at 5077565
  (199973/200000 — the misses are exactly t < 27), and
  1146192361748037144726 at 40432553845953101497907 (199916/200000 —
  exactly t < 84), with the prev-sign flips (σ′ = −σ at 7153 and
  4.04e22, σ′ = +σ at 5077565) read off the membership data directly.
- **Where the anchor is perfect, the lift alone kills the transfer.**
  At `(27,17)→(46,29)` and `(84,53)→(149,94)` the pinned minimizer's
  carry IS a previous-window value at measured shift δ = −27 and −84,
  both signs. Yet the exact lift λ at those minimizers has signed bit
  length −63843/+71674 and −108069/+159673: the reconstruction
  `y·D_p = D(r + λD_p) + σ2^t` cancels ~2^100000-sized terms to a
  23–43-digit minimum. A transfer carrying (r, t) but not λ is wrong by
  those orders; a transfer carrying λ is the target restated, by
  (CIRC-1)/(CIRC-2).
- **The guarded zone is not where the problem lives.** Since every
  guarded carry (`2^t < D_k`) is canonical (`1 ≤ s < D_{k-1}`, a
  three-line argument in `evidence/main.py`'s setting) and lies in the
  transported coset, `s ≥ μ :=` the coset's full-period minimum, giving
  the unconditional guarded-zone fragment
  `m([0,T]) ≥ ⌈(D_k μ + 1)/D_{k-1}⌉` (σ=+1) and
  `≥ ⌈(D_k μ − 2^T)/D_{k-1}⌉` (σ=−1), `T = ⌊log2 D_k⌋` — no head
  interface, no window membership; verified at the four sweepable pairs
  with μ = 1, 1, 11/1, 13/73. At `(27,17)→(46,29)` σ=−1 the bound
  24775905 exceeds the pinned-window minimum 19344295, proving the
  pinned minimizer lies OUTSIDE the guarded zone there. The entire
  theorem gap is at unguarded offsets, where the lift lives.
- **A numerically alive non-route, fenced**: the pinned-window scalar
  substitution `m_g ≥ ⌈(D_k·m_{k−1}(W) − 2^T)/D_{k-1}⌉` holds at all 14
  non-base cells — it holds because pinned-window minima are tiny
  against typical `D_{k-1}`-sized carries, while its only candidate
  proof interface (membership) is 0-hit dead at two pairs: data, not a
  derivable shape.
- **What survives as the route's single open interface**: the dominance
  form "every guarded minimizing carry at rung k is ≥ the previous
  rung's pinned-window head minimum" — strictly weaker than membership,
  exactly what the 14/14 substitution data observe, and a lower bound on
  specific windowed-coset elements at O(log D) offsets. Even granted, it
  reaches only the guarded fragment, never the pinned-window minimum: a
  stepping stone, not a door-opener.

**The twin seam.** At the sign-blind spine conductor
`D = 1738366812781` (`−1 ∈ ⟨2⟩`, shift = half the order,
18107527734), the plus and twin FULL cosets coincide after the shift,
but the fixed anchored window minima differ: 10214057 vs 19344295 —
the shift is five orders of magnitude beyond the window length. So
"twin data free at sign-blind conductors" is a full-coset statement the
windowed reading does NOT inherit: twin data transfer requires
transporting the window anchor (or a full period). Every transfer
statement that survives above (the guarded fragment, the substitution
data) holds identically at both signs — they consume no sign, so per
the wall doctrine they prove nothing the twin does not also satisfy:
scaffolding, never kill material. The break itself is where the sign
lives: the lost lift's onset is magnitude-driven and sign-symmetric
(the first `λ ≠ 0` lands at the same offset for both signs, within 1
of the battery's printed bit-length surrogate
`⌊log2(D_k D_{k-1})⌋` at every pair — report-only data), while the
wrap-bit streams and the first-breaking cell are sign-dependent. The
real-logarithm reading of that onset law ("first `λ ≠ 0` within 1 of
`log2(D_k D_{k-1})` at every pair, both signs") is false; the
narrowing witness is two spine cells: at `(46,29) → (65,41)` both
signs have `λ_t = 0` through `t = 97` and `λ_98 = ∓1` while
`D_k D_{k-1} > 2^99`, so `log2(D_k D_{k-1}) − 98 > 1`; at
`(84,53) → (149,94)` the first nonzero lift is `λ_216 = ∓1` while
`D_k D_{k-1} > 2^217`.

**Scope.** `b = 0` on the ⟨2⟩ side only; the nine pinned spine rungs,
both signs, `t ∈ [0, 200000)`, doubling and halving orientations. The
refutations survive the convention ledger's disclosed alternate
ten-rung ladder (which omits `(5,3)`): its first non-degenerate pair is
`(8,5) → (19,12)`, where the period-reduced transfer fails at both
signs (`σ=+1`: `m=1` at `t=370`, `r=1`, `u=10`, `13 ≥ 6129` false;
`σ=−1`: `m=11` at `t=820`, `r=1`, `u=4`, `143 ≥ 7137` false). They also
survive quantification over **every** minimizing offset in the pinned
window rather than one period (118 and 117 minimizing offsets spanning
12 distinct `u` at that pair; no verdict moves). Pairs 7–8's minimizer
statements rest on the single pinned minimizer each cell has. Nothing
is claimed for `b ≠ 0`, the 3-prime side, unidentified consumer-window
anchors, or any asymptotic statement.
