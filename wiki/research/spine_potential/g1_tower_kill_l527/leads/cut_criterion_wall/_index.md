---
name: research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall
desc: |
  Type-(19) two-completion cut criteria are unsatisfiable on
  positive orbits: the quantity the criterion needs to vanish equals
  the orbit's archimedean deficit times its funding mass (an exact
  identity from L521's IDENTITY leg / L63(i)), and the +1 forbids
  the funding product from returning to 1. The criterion's whole
  reach is the density-deficient regime L63(iii) already excludes;
  its residue is irrationality over Q and an exact block-margin
  identity.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T15:12:00Z
updated: 2026-10-19T01:45:17Z
---

# research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Status: open.**

**The lead.** A two-completion attack on the tower horn with an obvious
shape: take the parity word H1 forces, form its unique 2-adic inverse-parity
source `z = −Σ_{j>=0} 2^{t_j}/3^{j+1}` (`t_j` the odd times), and prove `z`
irrational by the classical simultaneous real/2-adic integrality collision.
Written out, the criterion needs two decay hypotheses at cuts `J_n → ∞`:

```
(i)  3^{J_n}/2^{t_{J_n}} -> 0,
(ii) (3^{J_n}/2^{t_{J_n}}) · Σ_{j<J_n} 2^{t_j}/3^{j+1} -> 0.
```

**The lane is walled, and the wall is one identity.** On every positive
`T`-orbit (no hypotheses), the affine expansion
`2^{t_J}·x_{t_J} = 3^J·x_0 + Σ_{j<J} 3^{J−1−j}·2^{t_j}` and the window
identity `x_{t_J} = x_0·3^J·P_J/2^{t_J}` —
[[theory/g1_tower/L521_lock_pinch_package/_index|L521]]'s IDENTITY leg, equivalently
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]](i)'s exact floor, with
`P_J = Π_{j<J}(1 + 1/(3·x_{t_j}))` — give

```
(3^J/2^{t_J}) · Σ_{j<J} 2^{t_j}/3^{j+1}
  = x_{t_J} − x_0·3^J/2^{t_J}
  = x_0·(3^J/2^{t_J})·(P_J − 1).
```

The quantity (ii) asks to vanish is not a 2-adic quantity at all: it is
`x_0·2^{−H_J}·(P_J − 1)` with `H_J = t_J − L3·J` the orbit's own archimedean
deficit, times its own `+1` funding mass. Since `x_{t_J} >= 1` forces
`x_0·2^{−H_J}·P_J >= 1`, hypothesis (ii) forces `P_{J_n} → 1` — impossible:
`P_J` is nondecreasing and `P_J >= 1 + 1/(3·x_{t_0}) > 1` once one odd step
has occurred.

**Reading.** The criterion's hypotheses hold only for words no positive
integer realizes — its conclusion, transported through the floor identity.
Hypothesis (i) IS the archimedean density deficit `2^{H_n} > x_0·P_n`;
"derive a cut criterion from the pd record history" is the density-edge
route (L63(iii); L521(a)–(c)) with extra notation, and the corpus already
records that the horn's surviving face evades exactly that route — L521(c):
the surviving face is DEEP-TOP, where `H_n` is capped logarithmically by the
packing bound (`log2 P_n <= 1/(2 ln 2) + (1/6)·log2 J_n`,
[[theory/wall/drift/L134_depth_capacity_ledger/_index|L134]](iii) span form).

**Corollary (why a nearby positive result does not help).** Any block word
`1^{d_0}0^{g_0}1^{d_1}0^{g_1}…` with block margins
`h_k = g_k − (L3 − 1)·d_k` eventually positive and `h_{n−1} − log2 n → ∞`
has irrational source, by the criterion — including the family `d_n = n+2`,
`g_n = ⌈α·d_n⌉`, `L3 − 1 < α < 3/2`, whose members are all-pd with clearance
tending to infinity. But `h_k > 0` is exactly sub-edge block density
`d_k/(d_k+g_k) < 1/L3`, so every word in the criterion's reach is already
excluded from divergent positive orbits by L63(iii): linear `H_n` beats the
logarithmic cap at an explicit cut. The genuinely new content of such a
result is irrationality over all of `Q` — strictly stronger than
positive-integer exclusion, and not what the horn needs.

**Scope fence (so the wall is not over-read).** This walls type-(19)
criteria: one omitted term, one linear form `P_n = b·3^{J_n}(z + S_n)`. It
does not wall two-form Padé/Siegel-type 2-adic constructions; those meet
their own fence, primary-source-corrected
([[research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|the
window correction]]): the previously recorded `B/A < 3/2` ceiling
transcribes only the β = 0 (Szász 1915) slice of the q-difference
measure — the construction's own optimized window is golden (`ω < φ`;
Tschakaloff 1919, Bundschuh 1974, re-proved in Zudilin math/0506086),
and its 2-adic transposition puts (3, 2) INSIDE the window
(`L3 < 144/89 < φ`, certificate `3^89 < 2^144`), so the window
arithmetic does NOT shut this lane. What shuts it, and keeps it shut:
ladder-exactness (every transcribed theorem concerns values of fixed
q-difference solutions on exact q-power ladders, and an exactly-linear
Collatz exponent stream is an eventually periodic word — no divergent
orbit) and the absent `+1` site (the machinery's arithmetic sites are
the q-factorial carries `3^i − 2^i`, 2-adic UNITS — never `v_2(x+1)`,
`2^g − 1`, or a `(3x_j + 1)` window factor; nothing in it distinguishes
genuine T from the L34 ghost). Both foreign-field lanes are fenced, by
different arguments. Reopening events R1/R2/R3 and the primary debts
(the AMV primary D2 retired negative, and D3, Matala-aho 2002, giving
no Tschakaloff window) are recorded on the correction lead.

**What would unwall it.** A criterion that survives `H_n` BOUNDED — one
whose archimedean side does not need `3^{J_n}/2^{t_{J_n}} → 0`. Every
argument of the displayed shape needs it, because the omitted-term valuation
`t_{J_n}` is compared against `3^{J_n}·(size)`. That is a question in
Diophantine approximation, not Collatz combinatorics.

**Reusable residue.** The exact block-margin identity, whatever happens to
the lane:

```
(3^{J_n}/2^{r_n}) · Σ_{j<J_n} 2^{t_j}/3^{j+1}
  = Σ_{k<n} 2^{−(H_n − H_k)}·(1 − (2/3)^{d_k}),    H_n = r_n − L3·J_n,
```

converting an inverse-parity partial sum into archimedean block margins in
closed form.

**Runnable check.** The walling computations run inside
[L578's evidence](../../../../../theory/g1_tower/L578_clearance_financing_cap/evidence/main.py)
(sections S5, S6, S8 and its mutation battery): both identities in exact
arithmetic at every cut `J < 40` on every seed in `[1, 400)` (S6) and in
integer form at every cut `J < 30` on every seed in `[1, 500)` (S8), cuts
reached before the orbit's last odd step; the printed minimum over real
orbits of quantity (ii) plus the omitted term `x_0·3^J/2^{t_J}` — that sum
is the orbit value `x_{t_J}`, so the minimum is exactly 1, and quantity (ii)
itself is `>= 1 − o(1)` wherever (i) holds, not o(1); the block-margin
identity and the family's linear `H_n` against the logarithmic cap in exact
rationals; and the mutation control (the eventually periodic word `(10)^∞`
leaves the second quantity bounded away from zero, so the criterion does
not fire on realizable words).
