---
name: research/spine_potential/g1_tower_kill_l527/leads/undercut_clearance_dictionary
desc: |
  The undercut/clearance dictionary: at K-local Φ-anchors the last-pd
  point, depth, and repay are exact clearance arithmetic (p = e_s − h,
  h = ⌈Q_s/5⌉, k* = r_t, EARLY branch empty); exact pre/post-repay
  hop ledgers; the FLOOR-refined global wash — one finite L683 total
  replacing the per-event allowance; the internal δ_13 toll and
  its exact zero (saturated) branch; and the pd-block chain dictionary
  S(r) − S(r') = 5J + s with exact bank identity and telescope, fenced
  to positive-demand terrain.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-30T12:56:59Z
updated: 2026-10-08T01:54:19Z
---

# research/spine_potential/g1_tower_kill_l527/leads/undercut_clearance_dictionary

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/undercut_clearance_dictionary/evidence/_index|evidence/]]: Two independent exact-arithmetic checks:
independent_converge_check.py re-derives blocks (A)-(D) on a
1,523-seed battery (1,719 sources, 1,145 undercuts; three mutation
controls firing); pd_block_chain.py verifies
the pd-block chain clauses (i)-(v) — block prefixes, attainment, the
J-drop dictionary, the exact bank identity, the telescope — on its
own 1,526-orbit battery plus the staircase probe, four mutation
controls firing. main.py runs both and exits 0 iff both PASS lines
print.

***

**Status: open (tier 0, author-recorded throughout). No tier is asserted.
Blocks (A), (B), (D) are exact identities or reformulations given the
stated hypotheses; (C) consumes divergence exactly once, through L683;
the page carries a verifier-filed, ungraded refuted-as-stated record under evidence/verify/ (blocks (A)-(D) and pd-chain clauses (i)-(v) survived; the pd-chain mutation-tally repair is owed).** On 2026-10-07 clause (D)'s
SIGN TRAP paragraph withdrew its claim that `δ_13` is tight at
`x_{r_t} = 13, J_t = 1`, a tuple that record found impossible on the
`Q_t > 0` terrain; the `δ_13` bound itself is unchanged. The pd-chain check
prints its four mutation-control tallies but does not assert them, so
the firing counts quoted below are reported, not enforced.

## The statement (tier 0, author-recorded)

Setting: the shortcut map `T(x) = (3x+1)/2` at odd `x`, `x/2` at even `x`,
on a positive orbit `x_k = T^k(n)`. `a_k = v_2(x_k+1)`, `B_k = 3a_k − 2k`,
pd at `k` iff `B_k = max_{j≥k}B_j`. Run anchors `r_u` (maximal odd-run
starts) with depth `D_u = a_{r_u}`, exit `e_u = r_u + D_u`, mantissa
`m_u = (x_{r_u}+1)/2^{D_u}`, gap `g_u = r_{u+1} − e_u`, clearance
`Q_u = D3(x_{e_u})`. Φ-anchors are L332's `K`-local anchors (pd,
`Φ`-suffix-minimal), `Φ(x) = x^24 2^{5D3(x)}`, `Φ_y(x) = (x+1)^24 2^{15 a}`,
`Λ = log2 Φ_y = 39a + 24 log2 m`, `b(x) = 24 log2(1+1/x)`,
`β = 39 − 24 log2 3 > 0`, `δ_13 = 39 − 24 log2(40/13) > 0`.

**(A) THE LAST-PD DICTIONARY.** Let `p` be a `K`-local Φ-anchor with
L332's deep hypotheses `h := a_p ≥ 2`, `x_p ≥ 13`, `K ≥ p + h − 1`, lying
in the run block of `r_s`, with the L334 repay `k*` in the comparison
window. Then

```
p = e_s − h,   h = ⌈Q_s/5⌉,   x_p + 1 = 2^h 3^{D_s−h} m_s,   C_p = Q_s − 2h,
```

and if `r_t` is the FIRST later run anchor attaining the maximum in `Q_s`,
then

```
k* = r_t,   Q_s = 3D_t − 2(r_t − e_s),
```

`r_t` is the first pd time after `p`, and consequently **the EARLY branch
`p' < k*` of L336(UC-0)'s trichotomy is EMPTY on this terrain**: the only
possibilities are cascade `p' = k*` and undercut-past `p' > k*`. The
width-five slack of L332(ii) is exactly the clearance residue:
`s_p := 5h − Q_s ∈ {0,1,2,3,4}` and `C_p = 3h − s_p`.

**(B) THE EXACT HOP LEDGERS.** With `f_u = 1 + (2^{g_u}−1)/(3^{D_u}m_u)`,
`ε_u = log2 f_u`, and `L3 = log2 3`:

```
Λ(r_t) − Λ(p)  = 24[(L3−1)Σ_{u=s+1}^{t−1}D_u − Σ_{u=s}^{t−1}g_u
                    + Σ_{u=s}^{t−1}ε_u] + 15 D_t − β h
Λ(p') − Λ(r_t) = 24[(L3−1)Σ_{u=t+1}^{j}D_u − Σ_{u=t}^{j−1}g_u
                    + Σ_{u=t}^{j−1}ε_u] + β(h_j − D_t)
```

for a target `p' = e_j − h_j` satisfying the same deep hypotheses. Both
are EXACT identities, empty sums included.

**(C) THE FLOOR-REFINED GLOBAL WASH (divergent orbits).** At every
undercut, `Λ(p') − Λ(k*) < b(x_{p'}) − b(x_{k*})`, hence

```
Σ_{undercuts} [Λ(p') − Λ(k*)]_+  ≤  C_FLOOR := (24/ln 2) Σ_k 1/x_k  <  ∞
```

by L683 (tier 0). This replaces L336(UC-4)'s independent
three-bits-per-event allowance by ONE finite orbit-dependent total — a
globally additive fragment.

**(D) THE INTERNAL TOLL AND ITS EXACT ZERO BRANCH.** At the repay anchor
`r_t = k*` with `Q_t > 0` and `x_{r_t} ≥ 13`, put `h_t = ⌈Q_t/5⌉` and
`J_t = D_t − h_t ≥ 0`. Then `z_t = e_t − h_t = r_t + J_t` is the LAST pd
point of the repay block, `Φ_y(z_t)2^{39J_t} = Φ_y(r_t)3^{24J_t}` exactly
(i.e. `Λ(z_t) − Λ(r_t) = −βJ_t`), and

```
log2 Φ(r_t) − log2 Φ(p')  ≥  δ_13 · J_t .
```

The toll vanishes exactly on the SATURATED window
`J_t = 0 ⟺ 5D_t − 4 ≤ Q_t ≤ 5D_t`, and then the repay block contains no
later pd point, so the target is external to it.

**SIGN TRAP, recorded loud.** Replacing `δ_13` by `β` in (D) is FALSE:
`log2Φ(r_t) − log2Φ(z_t) = βJ_t − (b(x_{r_t}) − b(x_{z_t})) < βJ_t`
because `b` decreases along the climb. `δ_13` is the value of the
corrected rate at the formal extremal tuple `x_{r_t} = 13, J_t = 1`,
where the `b`-correction is exactly `24 log2(40/39)` and
`δ_13 = β − 24 log2(40/39)` identically; that tuple is not attained on
the `Q_t > 0` terrain (`x_{r_t} = 13` forces `D_t = v_2(14) = 1`, so
`J_t ≤ 0`), so the bound is not shown to be tight.

**SCOPE, STATED LOUD.** Every clause is a reformulation or an exact
identity plus one inequality; **nothing here bounds a divergent orbit's
resources and nothing closes L527.** (A), (B), (D) are unconditional
given the stated hypotheses; (C) consumes divergence exactly once,
through L683. The `h ≥ 2`, `x_p ≥ 13`, `K ≥ p+h−1` hypotheses are L332's
and are never dropped.

## The pd-block chain dictionary (candidate proof; verifier-filed ungraded record under evidence/verify/, tally repair owed)

Extended vocabulary (L577's, carried verbatim): positive
shortcut-`T` orbit; `a_k = v2(x_k+1)`; `B_k = 3a_k − 2k`; pd at `k` iff
`B_k = max_{j≥k} B_j` (attained; kernel-held `d3_isGreatest`); blocks =
maximal odd runs `r..r+D−1`, exit `e = r+D`; clearance
`Q_r = max(0, max_{anchors ρ>e}[3a_ρ − 2(ρ−e)])` (L577(B)); a run point
of depth `a` is pd iff `5a ≥ Q_r` (L577(E)); `y = x+1 = 2^a·m`,
`H = log2 m`. For a pd-anchor block `u` with `Q_u > 0`: the z-point
`z_u = e_u − ⌈Q_u/5⌉` (the block's LAST pd time), over-depth
`J_u = D_u − ⌈Q_u/5⌉ ≥ 0`, ceiling slack `s_u = 5⌈Q_u/5⌉ − Q_u ∈ [0,4]`,
absolute score `S(r) = 3a_r − 2r` (L578(e)'s `S_n`).

**Terrain fence (Q > 0), load-bearing — stated first because the
dictionary is FALSE without it.** On convergent orbits the tail's future
demand decays to 0, admitting even-time pd points (depth 0) and `Q = 0`
blocks whose whole run is trivially pd; the fence's necessity is
machine-witnessed at seed 27, time 41 (an even pd time in weak-future
terrain), and the repair is the scope fence, not a code patch. Every
clause below quantifies over positive-demand terrain: consecutive pd
anchors with `Q > 0` and no even-time pd in between. On a divergent
H1-TENDING orbit this is eventually-always terrain (late demand `Q → ∞`
along pd anchors, L577(E); pd anchors recur unconditionally, L577(F));
on batteries it is the pre-tail. This fence is the same eventual
discipline every L577/L578 display already carries.

**The fence is FREE under the kill's hypotheses.** On a divergent
H1-TENDING orbit, both fence conditions are literally the horn's own
content, eventually-always: (a) no late even-time pd — even-time pd
points have depth 0, and the TENDING horn (L577(E)'s form: for every
`V`, eventually EVERY pd time is deeper than `V`) excludes depth-0 pd
times past the `V = 1` threshold; (b) `Q > 0` at late pd anchors —
`Q → ∞` along pd anchors IS the horn's L577(E) restatement. So the fence
costs the kill program nothing; it is essential only on convergent
batteries, where the tail's demand decays (the seed-27 witness). Every
statement of the dictionary carries the fence and the eventually-always
quantifier verbatim: the claims are about positive-demand terrain, and
the horn supplies that terrain eventually-always.

Let `r < r'` be CONSECUTIVE pd anchors on positive-demand terrain (entry
depths `D, D'`; exits `e, e'`; gap `τ = r' − e` with `O` odd and `E` even
steps, `τ = O + E ≥ 1`; banks `m, m'`; `J, s` at `r`). Then:

**(i) (pd terrain is block prefixes.)** The pd times of the block of `r`
are exactly `r, …, z = e − ⌈Q/5⌉`; there is NO pd time in `(z, r')`.
[Proof: L577(E) inside the block — re-derived from the run law; between
blocks: a pd run point of depth `a` in a block forces its anchor pd
(`5·D_blk ≥ 5a ≥ Q_blk`), so pd-free anchors ⟹ pd-free blocks; even
times: pd at even `q` needs future demand `≤ 0`, excluded on
positive-demand terrain. Machine: C1, 3,389 blocks, zero violations;
mutation (d) `⌊Q/5⌋` misclassifies 546 times.]

**(ii) (Attainment.)** `Q_r = 3D' − 2τ` EXACTLY — the closed maximum is
attained first at the very next pd anchor. [This is L578(b)'s accounting
identity with L578(e)'s canonical witness, re-derived here from
L577(A)(B)(C): at a pd anchor every later anchor's rebased score is
dominated (positional pd criterion), and every non-pd anchor's score is
strictly dominated by a later one, so the first attainer is the first pd
anchor. Machine: C2, 2,377 pairs exact; mutation (a) — the second-next
pd anchor — fails 1,496 times.]

**(iii) (The J-drop dictionary — new bookkeeping.)** Between consecutive
pd anchors the absolute-score drop is EXACTLY the over-depth spend:

```
S(r) − S(r') = 5J + s .
```

[One line from (ii): `S(r) − S(r') = 3D − 3D' + 2(r' − r)
= 5D + 2τ − 3D' = 5D − Q_r = 5J + s`. Machine: C3 from raw scores,
independent of (ii)'s route: 2,377 exact; mutation (b) `4J + s` fails at
all 1,468 `J > 0` pairs.]

**(iv) (The exact bank identity.)** With `f = Π_{gap evens}(1 + 1/y_k)`:

```
m'^3 · 2^{5(D+τ)}  =  m^3 · 3^{3(D+O)} · 2^{5J+s} · f^3 ,
```

equivalently `3H' = 3H − c(D+O) − 5E + 5J + s + 3κ` with
`c = 5 − 3·log2 3` and `κ = log2 f ≥ 0`. [Derivation: `y` multiplies by
exactly `3/2` per odd step and `(1/2)(1+1/y)` per even step (DL-2 /
THEOREM U's sign-site), so `y_{r'} = y_r (3/2)^{D+O} 2^{−E} f`;
substitute `y = 2^a m` at both ends and eliminate `D'` by (ii). Machine:
C4, 2,377 exact Fraction equalities; mutation (c) — dropping the
`2^{5J+s}` refund — fails at every `J > 0` pair (1,468/1,468).]

**(v) (The telescope.)** Over any stretch of the pd chain on
positive-demand terrain (`N` pairs):

```
5 Σ J_j + Σ s_j  =  c·Σ(D_j + O_j) + 5·Σ E_j + 3(H_N − H_0) − 3Σ κ_j ,
```

exact; with `H_N ≥ 0`, `s_j ≤ 4`, `Σκ_j ≤ (1/ln 2)·Σ_orbit 1/x < ∞` on a
divergent orbit (L683):

```
Σ J_j  ≥  (c/5)·Σ(D_j + O_j) + Σ E_j − (4/5)N − (3/5)·H_0 − (3/5)·Σκ_j .
```

[Machine: C5 in exponentiated exact form, 694 orbits; numerics:
`ΣJ = 3,276` against demand floor `≈ 2,260` on the battery.]

**Hypothesis trace.** Every element of the statement is traced to the
proof line or the live row that carries it; the fence's necessity
carries an executed witness. Any statement of the dictionary must carry
the fence and the eventually-always quantifier verbatim.

| element of the statement | carried by |
|---|---|
| consecutive pd anchors, `Q > 0`, no even-pd between | the terrain fence above (its necessity is machine-witnessed: seed 27, time 41) |
| `⌈Q/5⌉` = z-depth | L577(E) minimum-pd-depth clause, `Q > 0` |
| attainment `Q = 3D' − 2τ` | (ii)'s proof: L577(A)(B)(C) + positional pd; `Q > 0` keeps the max unclipped |
| `τ ≥ 1` | exit is even, next anchor strictly later |
| exact `3/2` and `(1/2)(1+1/y)` step laws | DL-2 (L334, tier 0) / THEOREM U's sign-site `y = x+1` |
| `s ∈ [0,4]`, `J ≥ 0` | ceiling arithmetic + pd at `r` (`5D ≥ Q`) |
| `Σκ < ∞` on divergent orbits | L683 (tier 0) via `κ ≤ (1/ln2)Σ1/y ≤ (1/ln2)Σ1/x`, gaps disjoint |
| eventually-always reading | L577's initial-segment fence + TENDING quantifier discipline (L577 fence 2) |

## Dependencies and exposure honesty

- L332 (tier 0): (i) climb pd-free, (ii) tight-future window, (AW-2) the
  `x ≥ 13` climb certificate `(3x+1)/x ≤ 40/13`, `C_p`, `K`-local
  anchors.
- L334 (tier 0): (DL-0) `L ≥ d+1`, (DL-1) escalation, (DL-2) the exact
  step laws, (DL-4) headroom contraction, (DL-6) the infinite undercut
  forcing.
- L379 (tier 1): THEOREM U's per-hop identity `m_{u+1}2^{D_{u+1}+g_u} =
  3^{D_u}m_u + (2^{g_u}−1)` and the run law `v_2(T(x)+1) = v_2(x+1) − 1`.
- L683 (tier 0): full actual-orbit reciprocal-sum convergence on
  divergent orbits. Used only in (C) and in the telescope (v)'s
  `Σκ < ∞`.
- L577 (tier 1): clauses (A), (B), (C), (E), (F). The row survived an
  independent verification pass, and each used clause is additionally
  re-derived from the run law inside the proof, so the dependence is
  nominal.
- L578 (tier 0; as of 2026-09-18T00:26:09Z it read tier 1), L579 (tier
  1; as of 2026-09-18T05:42:56Z it read tier 0): their cards' earlier
  independent verification pass returned refuted-as-stated on
  evidence/card-surface defects, with the underlying mathematics
  surviving its route; no report or grade of a review of the repaired
  L578 statement is retained anywhere in the tree, while the repaired
  L579 card carries a graded review of 2026-09-18T03:50:30Z under its
  `evidence/verify/`. **This lead carries no load-bearing L578/L579
  dependency, and none may be re-introduced:** the one-hop bank identity
  used in (B) is DERIVED here from L379, not cited from L579(vi), and
  the attainment identity (ii) is re-derived from L577(A)(B)(C), with
  L578(b)/(e) cited as confirmation only.
- L336 (tier 0, outside this subtree): its window convention and
  UC-0/UC-4 are the objects (A) and (C) sharpen. Informs only; not
  load-bearing; every use re-derived.

## Runnable check

[evidence/main.py](evidence/main.py) runs both checks with the running
interpreter and exits 0 only if both print their PASS first lines.

- [evidence/independent_converge_check.py](evidence/independent_converge_check.py)
  (standard library only; exact integers/`Fraction`, rational `atanh`
  bracket for `log2 3`) verifies, on a 1,523-seed battery including the
  `2^N−1/−3/−5` skeletons at `N = 20…200`: (A) all five displays at
  every one of 1,719 qualifying sources, with `k*` recomputed three
  independent ways, `early = 0` everywhere; (B) both identities in
  exponentiated exact rational form — 1,719 pre-repay, 1,145 complete
  post-repay, empty-sum boundaries included; (C) `Φ(p') < Φ(k*)` as an
  exact integer comparison and the wash bound as an exact rational
  strict inequality, at all 1,145 undercuts; (D) `z_t` as the block's
  last pd point, the `y`-ledger toll as an integer identity at 1,238
  positive-`J` repays, the `δ_13` toll as the integer power comparison
  `Φ(r_t)·40^{24J} ≥ Φ(p')·(13^{24}2^{39})^J`, and the saturation window
  at every zero-`J` repay. Mutation controls (all three fire): `⌊Q/5⌋`
  for `⌈Q/5⌉`; dropping the `2h` exit rebasing; reversing THEOREM U's
  carry sign. Printed first line: `INDEPENDENT CONVERGE CHECK PASS`.
- [evidence/pd_block_chain.py](evidence/pd_block_chain.py) (from
  scratch, no code shared with the other check; exact
  integers/`Fraction`) verifies clauses (i)–(v) on its own 1,526-orbit
  battery — the block-prefix law, attainment, the J-drop dictionary
  from raw scores independent of attainment's route, the exact bank
  identity, and the per-orbit telescope in exponentiated exact form —
  plus the staircase probe, with four mutation controls whose tallies
  are printed but not asserted (the owed repair: a control that stops
  firing does not fail the check). Printed first line:
  `PD-BLOCK CHAIN CHECK PASS`.
