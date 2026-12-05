---
name: research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record
desc: |
  The lift-bit law of record (candidate proof; tier 0): the exact
  lift-bit/endpoint/parity dictionary; the grammar windows pinning
  every run, exit, gap and anchor-hop lift block to an explicit
  coset; the all-zero hop identified as THEOREM U; a deterministic
  H1-blind forcing fragment (conductor before depth); and the H1
  tail demand the eventually-zero tape must meet at late pd anchors.
  Bounds nothing, proves no divergence statement; the demand is
  satisfiable.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T04:30:00Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record/evidence/_index|evidence/]]: Three checker legs behind the lift-bit law of record: an independent
re-derivation of the dictionary, cosets and forcing fragment from the
displayed rules; the original grammar battery (4,000 real orbits, the
28,133 positive-clearance pd anchors, cell words, mutation controls);
and a brute-force parity-vector audit that never uses the
inverse-cylinder formula. main.py aggregates and exits 0 only on
all-green printed output.

***

**Status: open lead (tier 0 throughout, author-recorded; candidate proof
held at *awaiting adversarial audit* — a rung on this ladder, not a corpus
tier; no tier-1 or tier-2 language attaches to any sentence below). Mint
gated: any claim minted from these laws waits on a literature sweep (the
assembled clearance-conditioned digit-forcing law is new to this corpus
only; novelty against the literature is not established) — this entry is
a lead and mints no id.** Runnable
check: [evidence/main.py](evidence/main.py) — integer arithmetic on every
claim-bearing dictionary/grammar/coset leg; the C6 import-certificate leg
decides its two sign-critical inequalities by exact integer certificates
(`2^8 > 3^5`, `16·5 < 9^2`) and corroborates the remaining parameter
comparisons in floating point at margins ≥ 10^-2, so exact integer
arithmetic is not claimed on that leg; mutation controls firing, no
third-party imports.

## Setting

`T(x) = (3x+1)/2` at odd `x`, `x/2` at even. For a parity word
`w = (ω_0, ω_1, …)` put `O_N = Σ_{k<N} ω_k`, `G_N = 3^{O_N}`, and the
cylinder carry `C_0 = 0`, `C_{N+1} = 3^{ω_N}C_N + ω_N 2^N`, so that any
integer `x` realizing the first `N` letters has `2^N T^N(x) = G_N x + C_N`.
Let `R_N = [−C_N G_N^{−1}]_{2^N}` be the least residue realizing the
first `N` letters, `R_{N+1} = R_N + η_N 2^N` its lift bits, and
`α_N = (G_N R_N + C_N)/2^N = T^N(R_N)` the truncated endpoint. Write
`R̂_N = [−C_N G_N^{−1}]_{2^{N+1}} = R_N + β_N 2^N` (the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door's `A_N`).

## (A) THE DICTIONARY — candidate proof

For every word and every `N`:

1. `0 ≤ α_N < G_N`;
2. `β_N = α_N mod 2`;
3. the door's correction bit is exactly the parity letter, `σ_N = ω_N`
   — the door's display `η_N = bit_N(A_N) ⊕ σ_N` is CORRECT as printed,
   with no defect;
4. `η_N = bit_N(R̂_N) ⊕ ω_N = (α_N + ω_N) mod 2`.

Clause 3 is a confirmation of the frozen
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door's display: `η_N = bit_N(A_N) ⊕ σ_N` is confirmed correct as printed —
cross-reference only; the door page is not edited from here.

Equivalently: the two lifts `R_N`, `R_N + 2^N` have time-`N` endpoints
`α_N` and `α_N + G_N`; exactly one has the demanded parity, and it is
`R_{N+1}`. The update law is
`α_{N+1} = (3(α_N + η_N G_N) + 1)/2` when `ω_N = 1` and
`α_{N+1} = (α_N + η_N G_N)/2` when `ω_N = 0`; in particular the tempting
in-run form `(3α_N+1)/2` is valid ONLY on the zero-lift branch.

## (B) THE GRAMMAR WINDOWS — candidate proof

Put `q_{n,L} = (R_{n+L} − R_n)/2^n = Σ_{j<L} η_{n+j}2^j`; then
`α_n + G_n q_{n,L} = T^n(R_{n+L})` realizes the length-`L` block, and is
the unique such `q ∈ [0,2^L)`. At an anchor `r` of depth `D` with even
exit `e = r+D`:

- in-run: `q_{r,D} = [−(α_r+1)G_r^{−1}]_{2^D}`, so the window is all zero
  iff `2^D | α_r+1`;
- with the exit: `q_{r,D+1} = [(2^D−α_r−1)G_r^{−1}]_{2^{D+1}}`, all zero
  iff `v_2(α_r+1) = D`;
- even gap `0^g1` from `e`: `q_{e,g+1} = [(2^g−α_e)G_e^{−1}]_{2^{g+1}}`,
  all zero iff `v_2(α_e) = g`;
- consecutive anchors `r < r' = r+d+g`:
  `q_{r,d+g} = [(2^d3^{−d} − α_r − 1)G_r^{−1}]_{2^{d+g}}` (with `3^{−d}`
  read mod `2^g`), and with `h = (α_r + G_r q_{r,d+g} + 1)/2^d` odd,
  `α_{r'} = (3^d h − 1)/2^g`, `G_{r'} = 3^d G_r`.

**Reading, load-bearing:** a depth-`D` run does NOT pin a word-independent
constant string of lift bits; it pins the explicit coset above, whose
value also reads the truncated entry state. The pd property does not
change the formula.

## (C) THE ALL-ZERO HOP IS THEOREM U

If every lift bit from `r` through the next run's exit is zero, then
`α_r+1 = 2^d m`, `α_{r'}+1 = 2^{d'}m'` with `m, m'` odd and
`m'2^{d'+g} = 3^d m + (2^g − 1)` — THEOREM U
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1, via
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](D)) for the
truncated endpoint. This is the exact all-zero face; it is NOT an
exclusion.

## (D) CONDUCTOR-BEFORE-DEPTH FORCING — candidate proof

At any anchor `r` of depth `D`,
`3^{O_r} < 2^D ⟹ Σ_{j<D} η_{r+j} ≥ 1`; equivalently an all-zero forced
window requires `3^{O_r} ≥ 2^D`. Deterministic, exact, **H1-blind**. Any
word with arbitrarily late anchors satisfying `3^{O_r} < 2^{D_r}` has
infinitely many nonzero lift bits.

## (E) THE H1 TAIL DEMAND (consumes H1's TENDING form)

If the lift bits are eventually zero and H1 holds, then at every
sufficiently late pd anchor `3^{O_r} ≥ 2^{D_r} ≥ 2^{⌈Q_r/5⌉}` with
`Q_r → ∞` along pd anchors
([[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E), tier 0, is
the only import). The exact all-zero arithmetic condition is
`[C_r 2^{−r}]_{3^{O_r}} ≡ −1 (mod 2^{D_r})`.

## FENCES, carried

(1) This bounds nothing and proves no divergence
statement; it is exact bookkeeping plus one deterministic forcing
fragment. (2) H1 enters ONLY in the TENDING form (L577 fence 2; the
shell's do-not-weaken warning is load-bearing). (3) (E) is a DEMAND, not
a kill, and no satisfiability warrant is asserted here:
[[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s linear
ray (tier 0, read live — below dependency standing for a load-bearing
premise) INFORMS the expectation that (E) is met with
quadratic-versus-linear slack (see
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]);
that witness supports nothing until L614 clears independent
verification.
(4) The circularity trap: once the tape terminates at an integer `M`,
`α_N = T^N(M)` and (C) is THEOREM U for that orbit; any argument that only
re-substitutes into L577's recursion has restated the target.

## Machine verification

`python3 evidence/main.py` (exit 0 only on all-green printed output) runs
three legs beside it, each writing into `evidence/output/`:

- [evidence/independent_converge_check.py](evidence/independent_converge_check.py)
  — independent of the two grammar checkers below (own implementation
  from the displayed rules). On seeds 1..500 (60 letters each) plus
  2,000 letters of each explicit cell word it verifies: 34,502 `α`-bound
  and `α_N = T^N(R_N)` instances; 34,000 three-way `η` identities;
  11,214 in-run cosets; 10,971 maximal-run cosets; 10,712 gap cosets;
  10,712 anchor-hop cosets with the forward map; and (D) with zero
  violations. The same leg also carries the C6 legs (the theta identity
  with two mutation controls, and the import-parameter certificate named
  in the status above) and the C7 block-telescoping leg; these back no
  clause of (A)–(E).
- [evidence/lift_bit_grammar_check.py](evidence/lift_bit_grammar_check.py)
  and
  [evidence/independent_forced_window_audit.py](evidence/independent_forced_window_audit.py)
  — the two original checking routes, reproducing byte-for-data on
  re-run, with the wrong-parity control firing 200,121/200,121 and the
  dropped-`ω_N2^N` control firing 196,127 times; the forced-window audit
  never uses the inverse-cylinder formula to construct its residues
  (brute-force enumeration over every word of lengths 1..12).

## Provenance

[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](D)/(E) is
consumed at ledger tier 0 and
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]/THEOREM U at
ledger tier 1. The transport/digit identities on
[[research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/_index|all_low_endpoint_transport]]
(tier 0, outside this authoring subtree) and on
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (tier 0) INFORM only
and are re-derived in (A)–(B).
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] is named only as the
finite-window obstruction of record; nothing here depends on it. The
frozen
[[research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/_index|descriptive_axis_wall]]
W3 counting proof is NOT consumed (a standing verifier report names
defects in it).

## OPEN ITEM (evidence repair debt, exact shape)

An independent fresh-context adversarial pass on the evidence surface
(its verdict of record, graded accepted, is under `evidence/verify/`)
found the page's 34,502 alpha-bound instance count UNGATED: an isolated
`n_alpha += 2` mutation prints PASS with 69,004 and the aggregate stays
green — a results-that-cannot-fail defect on the evidence surface only
(no mathematical defect named). Repair shape: exact-count assertion on
the alpha-bound census with a named doubling firing control demonstrated
red (the `pd_horizon_check.py` `expected_counts` pattern).
