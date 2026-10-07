---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling
desc: |
  Closed (refuted): the reset-toll instrument on the bounded-clearance anchor
  stream and its ceiling -- the local toll is L577(C) read off the
  max, its Archimedean form is the honest hop cubed (an identity on
  the local-demand branch), and the whole instrument reduces to
  L577(C) summed plus the even-bank slack. Disposes of the former
  bank injection, names the three live injections, and states the
  exact H2 bridge through L577(E); machine-checked exact-integer.
tags: []
sources: []
research_state: closed
review_status: reviewed
created: 2026-07-29T17:20:00Z
updated: 2026-10-07T20:34:14Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/_index|evidence/]]: Machine evidence for the reset-toll instrument and ceiling: the
anchor frame and hop, L577(C)'s recursion, the local toll and
exact-identity branch, the gap window, the global clearance cone
with (x+1) transfer, the single-charge cone, the summed L577(C)
reduction, the telescope's consecutive-tail obstruction and
cofinal falsifier, and the L577(E) H2 bridge -- plus sharpness
families, the bank-sign counterinput, firing mutations,
grammar/creature controls. Exact int/Fraction; 16 legs, exit 0.

***

**Status: closed (refuted; reopens only on an injection of content L577(C) does not carry).** Where it points: the frozen CARRY face of the G2' working
decomposition — the joint slope-runaway ∧ H2 stream — as the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form
map]]'s posed sub-problem #1 poses it, in the clearance currency in which
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door states its demand. What it rests on:
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (B), (C), (D), (E) and
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i); clause (SEAM)
alone also consumes
[[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](c) — and the window
clause below shows that consumption is removable on the local-demand branch.
What would upgrade it: any one of the three live injections in **The
ceiling** below; the instrument itself is closed.

**Tier honesty, stated first.** Every clause here is author-recorded (tier 0)
and composes on L577 (tier 1) and L578 (tier 0). Nothing on this page claims a
verification tier. The reduction in **The ceiling** is what the page exists
for; the toll clauses are recorded because the reduction is a statement *about*
them.

**Verification and repair record.** Independent fresh-context adjudication of
the superseded formulation is **refuted-as-stated**. Its local tolls, retained
clause (f), exact window identity, inclusive-tie reading, H2 bridge, and
initial-segment fence survived. Its claimed cofinal-subsequence absorption
silently required a consecutive anchor tail, and its bank-slack sentence had the
wrong implication direction. The present formulation narrows the obstruction to
that consecutive-tail scope, records the cofinal countermodels, repairs the sign
sentence and the depth-zero wording, and changes none of the surviving formulas
— and it survived an independent fresh-context refutation cycle (recorded on
2026-07-30): the refutation failed, and the cycle's structurally disjoint
keeper leg is preserved at `evidence/verify/`, its printed batch label named for
the subject — autonomous anchor hops generated backwards from `(d', g, m')`, the
inclusive max-plus recursion exhausted over bounded integer boxes, block-level
anchor chains, the H2 suffix equivalence, and the prosecution identities by
suffix-score dynamic programming, exact integers and `Fraction`s with no
shortcut-T orbit enumeration. That is an independent survival record and
strengthens this page's standing; the page remains a lead, author-recorded, and
asserts no verification tier.

## The frame

Anchor coordinates are L577's, carried verbatim: an anchor `r` has
`x_r + 1 = 2^d m` (`d ≥ 1`, `m` odd), exactly `d` odd steps to its even exit
`e = r + d`, exit value `x_e + 1 = 3^d m =: A`, gap `g = v_2(A − 1) ≥ 1` to the
consecutive next anchor `r' = e + g` with `x_{r'} + 1 = 2^{d'} m'`. The honest
hop is L577(D), `2^{d'+g} m' = A + (2^g − 1) =: B`. The clearance is
`Q_r = D3(x_e) = max_{h≥0}(3 v_2(x_{e+h}+1) − 2h)`, an attained max, and
`q_r := max(0, 3d' − 2g)` is the immediate local demand.

## The toll clauses

- **(a) Local depth toll.** `q_r ≤ Q_r` and `3d' ≤ 2g + q_r ≤ 2g + Q_r`. This
  is L577(C)'s max read off its first two entries; it is not new content and
  the page states so.
- **(b) Archimedean form.** `A^3 < 2^{5g+q_r}(m')^3`, because
  `2^{d'+g}m' = B > A` (the carry `2^g − 1` is strictly positive) and
  `3(d'+g) ≤ 5g + q_r` by (a).
- **(c) The identity branch (the deflation).** With
  `θ_r := 5g + q_r − 3(d'+g) = 2g + q_r − 3d' ≥ 0`, the hop gives
  `2^{3(d'+g)}(m')^3 = B^3` **exactly**, hence
  `2^{5g+q_r}(m')^3 = 2^{θ_r} B^3`; and `θ_r = 0` **iff** `3d' ≥ 2g`. So on the
  local-demand branch, clause (b) is `A^3 < B^3` — the honest hop cubed,
  carrying no information beyond L577(D). The branch is the common one
  (36,059 of the evidence battery's 48,028 hops).
- **(d) The constant-width gap window.** On the branch `3d' ≥ 2g`,
  `5g + q_r + 3log_2 m' = 3log_2 B` **exactly**; hence for any `V, M` with
  `q_r ≤ 5V` and `m' ≤ M`,
  `(3/5)log_2 B − (3/5)log_2 M − V ≤ g ≤ (3/5)log_2 B`,
  an interval of width at most `V + (3/5)log_2 M` — a constant in the
  hypothesis data, independent of the orbit position. **No divergence
  hypothesis and no L578(c).** This is strictly sharper than the ratio reading
  `g/log_2 A → 3/5`, which needs both.
- **(e) Sparse consequence.** On a divergent orbit, along any infinite anchor
  subsequence with one fixed `V` satisfying `Q_{r_j} ≤ 5V`: if
  `g_j = o(log A_j)` then `log_2 m'_j / log_2 A_j → 1`. The upper half of that
  limit is hypothesis-free: `g = v_2(A−1)` gives `2^g ≤ A − 1 < A`
  unconditionally, hence `m' < A/2` always. Divergence is consumed only through
  L29(i).
- **(f) Global clearance-cone toll.** With `x_k + 1 = 2^a M` at any later time
  `k = e + τ`, and `O`, `E` the odd and even step counts on `[e,k)`, the exact
  `(x+1)` transfer `2^{τ+a}M = A·3^O·P_{e,k}` with
  `P_{e,k} = Π_{even t}(1 + 1/(x_t+1)) > 1`, together with the cone
  `3a ≤ 2τ + Q_r`, gives `A^3·3^{3O}·P_{e,k}^3 ≤ 2^{5τ+Q_r}·M^3` — the bank
  retained, on the **restrictive** side, so this is the one place in the
  instrument where a lower bound on `P` is usable; equivalently
  `5E + cO ≥ 3log_2(A/M) − Q_r + 3log_2 P` with `c = 5 − 3log_2 3 > 0`
  (certificate `3^3 < 2^5`). Dropping `P > 1` recovers the weaker display
  `A^3 3^{3O} < 2^{5τ+Q_r}M^3`; equivalently
  `5E + cO > 3log_2(A/M) − Q_r` with the same `c`, equivalently
  `τ > (3/2)R + (3/2)log_2(A/M) − Q_r/2` where
  `R = (log_2 3 − 1)O − E` is the segment slope excess. Consequently a bounded
  odd part cannot recur within `o(log x_e)` of a bounded-clearance exit, and on
  the slope-runaway face the record-return form charges `(3/2 − o(1))` times the
  source depth infinitely often.
- **(g) Single-charge cone.** If `Q_r ≤ 5V` then **every** later anchor `ρ_i`
  obeys `3d_i ≤ 2(G_i + D_{i−1}) + Q_r`, with `G_i` the accumulated gaps and
  `D_{i−1}` the accumulated depths — one charge for the whole tail. This is
  L577(B)'s closed anchor form read directly, and it is the asymmetry the
  ceiling turns on: the one-block recursion charges per element, the closed form
  charges once.

## The ceiling

> Every consequence of the clauses above is, up to the even-bank slack
> `0 < log_2 P`, the sum of L577(C)'s single entry `Q_r ≥ 3d' − 2g` over the
> window.

Taking `log_2` of the window form `27^{O}·m_{start}^3 < 2^{5E+ΣQ_j}·m_{end}^3`,
substituting the exact transfer
`log_2 m_{end} = d_{start} + log_2 m_{start} + ΔF + log_2 P − d_{end}` with
`ΔF = (log_2 3 − 1)O − E`, and canceling, the toll becomes exactly
`Σ_j Q_j > 3O − 2E + 3d_{end} − 3d_{start} − 3log_2 P`. Because `P > 1`,
the toll alone gives only `ΣQ > S1 − 3log_2 P`; it does **not** give
`ΣQ ≥ S1`. The latter inequality holds independently, by summing L577(C)'s
entries `Q_{r_j} ≥ 3d_{j+1} − 2g_j`. The exact counterinput
`(S1, ΣQ, P) = (1, 0, 4/3)` has
`2^{ΣQ−S1}P^3 = 32/27 > 1` while `ΣQ ≥ S1` is false. The reduction is an
identity, not merely a bound: the window toll's multiplicative slack over
`27^O m_{start}^3` **equals** `2^{ΣQ − S1}·P^3` exactly, `S1` the summed
entry — machine-checked as an exact `Fraction` equality on the evidence
battery's consecutive-anchor windows.

**The consecutive-tail obstruction, and only that obstruction.** On a
**consecutive anchor tail** on which every anchor has `Q_r ≤ 5V`, summing the
slope-excess form telescopes both the prefix excess and the mantissa ratio,
leaving
`Σ_{j≤n} d_j < (c/5)O_n + E_n + (3/5)log_2(m_{n+1}/m_1) + (1/5)Σ_{j≤n}Q_{r_j}`.
A kill through this display needs the right side forced below the left — with
that tailwise charge and a bounded endpoint bank, that requires the average
tail depth to exceed `5V/(5 − 2log_2 3)`. But the depth toll (a) summed over
the same consecutive tail, together with slope runaway
`Σg_j < (log_2 3 − 1)Σd_j`, forces the average below that same constant: the
telescope's bite is spent by L577(C) summed. At `V = 0`, tailwise `Q_r = 0`
forces `3d' ≤ 2g` at every consecutive hop, hence
`E_n ≥ (3/2)(O_n − d_1)`, contradicting slope runaway.

H2 does **not** supply such a tail. It supplies only a cofinal selected set of
pd anchors with bounded clearance, and the skipped anchors remain in `O_n`,
`E_n`, and the future maximum. Exact periodic max-plus words witness the
failure: at `V = 1`,
`d = (9,2,2,2,2)`, `g = (1,1,1,1,1)` has selected phase clearance `4` but
skipped clearances `(7,13,19,25)`; its slope excess is positive per period
(`Σg < (log₂3 − 1)Σd`, certified by `3^17 > 2^22`), yet its sampled depth `9`
exceeds the average-depth cap a cofinal reading of the obstruction would
demand: `9 > 5/(5 − 2log₂3) ⟺ 2^40 > 3^18`. At `V = 0`,
`d = (9,1,2,2,2,2)`, `g = (2,1,1,1,1,1)` has selected clearance `0`,
skipped clearances `(4,7,13,19,25)`, again positive slope excess
(`3^18 > 2^25`), and the even-step conclusion a cofinal reading of the
`V = 0` case would force — `2E ≥ 3(O − d_sel)` — fails on it:
`2·7 < 3(18−9)`. The selected phase is cofinal and pd in both words.
These are anchor-grammar countermodels, not asserted orbit realizations.
The genuine seed-63 window supplies the finite shadow: selected anchors
`(0,16)`, source depth `6`, source clearance `0`, `O=11`, `E=5`, so
`3^11 > 2^16` but `2E < 3(O−6)`. Thus the obstruction is valid exactly on
the consecutive-tail scope and does not close the H2-supplied inventory.

**Reopening condition.** This lead reopens only on an injection of content
L577(C) does not carry. Three live possibilities remain; the former bank
injection is retained below as a closed disposition. A continuation that names
none of the live three is re-deriving the ceiling:

1. **A cofinal-inventory law** — a non-pointwise bound stated on the
   H2-supplied cofinal selected anchors **and controlling the skipped blocks**:
   for example, a bound on all-anchor clearance mass between selections, a
   density/syndeticity law for the selected set, or a relation between skipped
   depth/gap mass and `ΣQ`. A budget over a consecutive tail does not apply,
   and a pointwise strengthening on the selected anchors cannot help however
   small `V` is. The exact ledger-level obstruction and its reopening
   conditions are recorded at
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/cofinal_clearance_inventory_fence/_index|cofinal_clearance_inventory_fence]].
   **Prosecuted and recorded.** The non-pointwise budget was posed and run at
   full strength. Result: on a positive-clearance chain of consecutive pd
   anchors the exact aggregate is the filed depth/position telescope —
   L527's `record_financing_map` row
   `Σ Q = 5Σ d_pd − 3d_first − 2d_last − 2Δclock` — with the Archimedean and
   `+1` terms an exact coboundary; see
   `aggregate_clearance_is_ledger_visible` on this ladder. A budget therefore
   cannot be derived from the depth/position ledger alone (the joint NT∧H2
   equality models saturate the toll — and they are a FAMILY: any `{1,2}`
   d-word with `g ≡ 1` and 1-density below `2 − 1/(L3−1)` is one), from
   ordered-field reasoning on the exact transfer identities alone (the
   positive divergent rational `c=1` lift satisfies them all with
   `ΣQ/Σ(d+g) → 4/3`), or from finite-cylinder/height-free reasoning (every
   finite member prefix has honest completions at arbitrarily high
   representatives). This item reopens only on an argument consuming global
   arithmetic, and the available inputs are three, not two: the
   cofactor lane (item 3), Diophantine finiteness (item 4), and
   **word-arithmetic rigidity** (`repetition_length_rigidity` on this ladder
   — elementary, effective, mechanism filed at L11(3)/L35), which already
   excludes the exhibited enemy grammar and every family member whose parity
   word has unbounded early squares, and whose measured density wall
   (bounded-repetition-demand members found only at 1-density ≥ ~1/3, against
   NT's < 0.29049) empirically pinches the whole equality corner — the pinch
   conjecture is posed, not proved, on that lead.
2. **~~A lower bound on the even-bank product `P`~~ — CLOSED: the bank is
   ledger-decided.** The lower side is claimed (the reset-toll floor term
   `u_j ≥ (1/2)·2^{g_j}/A_j`, elementary from `2^g − 1 ≥ 2^{g−1}`, dominates
   L379's filed lower f-bracket `u_j ≥ 1/(2x_{r_{j+1}}+1)` — tier 1, carried
   in L379's own row — with equality at `g = 1`), and it gains
   nothing here for three independent reasons. (i) **Sign:** the bank enters
   this page's ceiling as positive slack — `1 < 2^{ΣQ − S1}·P^3` with
   `ΣQ − S1 ≥ 0` termwise by L577(C) — so a lower bound weakens the toll, and
   only an *upper* bound on `P` could strengthen it. (ii) **Cap:** by
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/_index|even_bank_ledger_cap]](b),
   `Σ_j u_j ≤ (2/(x_{r_0}+1))·Σ_j 2^{−R_j}` in clause (f)'s own slope excess
   `R_j` — a pure `(d,g)` quantity — so the bank does **not** carry content
   the ledger cannot see; on any stream with linear slope excess the series
   converges geometrically and the bank is bounded, including on the
   face-freeze route's own fence-witness stream. (iii) **Equivalence:** by
   even_bank_ledger_cap(e), `P_∞ = ∞ ⟺ Σ_j 2^{−R_j} = ∞ ⟺ Σ_j 1/x_{r_j} = ∞`
   (mechanism kin at tier 1: L325(c)'s five-way dichotomy on the odd-point
   clock) — the word decides the bank in both directions. The premise this
   item rested on is withdrawn. **The one live residue is an already-named cell,
   not a new lane:** the bank is unbounded iff `Σ_j 1/x_{r_j} = ∞`, which
   under NT is L393(a)'s `kill(FD)` cell (necessary form: for every `ε > 0`,
   `R_j < (1+ε)log_2 j` infinitely often — below every supercritical
   logarithmic margin infinitely often; no `O(1)`-window or positive-density
   form is forced). That cell is
   `(d,g)`-ledger-satisfiable jointly with NT and H2 (even_bank_ledger_cap,
   The surviving corner), owns a filed reduction (L393(d), the two-band
   residual), and if `kill(FD)` lands the bank is bounded on the whole CARRY
   face and this item is dead permanently. Clause (f) with `P` retained on
   the left remains the restrictive-sign consumer for whatever growth a
   non-ledger law might force (see even_bank_ledger_cap(d)); nothing weaker
   reopens this item.
3. **A constraint tying `m_{end}` to the window's `(d,g)` data** — the cofactor
   lane, `gcd(m, m') | 2^g − 1` on
   [[theory/g1_tower/L428_shared_break_ledger/_index|L428]]'s ladder.
4. **Diophantine finiteness on the unrolled hop equation** — the g1 front's
   S-unit bridge candidate (unrolling the hop over `W` blocks into a
   `2W+2`-term S-unit equation, no vanishing proper subsum from the strict
   `v_2` ladder, Evertse-type finiteness): for fixed endpoint-mantissa and
   hop-count bounds, only finitely many anchor pairs — which would give
   bounded-bank returns hop distance tending to infinity, subsuming the
   record-return clause's non-consecutiveness conclusion. Carried here at its
   honest rung: an author-side candidate on the g1 front's chain, **not**
   independently verified, its external input (Evertse 1984) not yet checked
   for hypothesis fit — a live candidate, never a held link.

## The H2 bridge, stated exactly

The hypothesis `Q_r ≤ 5V` is exactly what the top-density horn's negation
supplies, through **L577(E)**. H2 gives cofinally many pd **times** of depth
`≤ V`; pd times are generally interior to odd runs, but each positive-depth
pd time forces its own block's **anchor** pd — the score `B_t = 3v_2(x_t+1) − 2t`
falls by exactly 5 per step through a run, so a block's maximal score sits at
its anchor — with `Q_r ≤ 5a ≤ 5V` by (E)'s iff (`a run point of depth a is pd
iff 5a ≥ Q_r`); a depth-0 pd time forces the *previous* anchor pd with
`Q_r = 0`. Conversely, if `0 < Q_r ≤ 5V`, a pd anchor contains a pd odd-run
point of depth `ceil(Q_r/5) ≤ V`; at the boundary `Q_r = V = 0`, use the
block's pd **even exit**, whose depth is zero (not an odd-run point). So

> H2 ⟺ some `V` has cofinally many **pd anchors** with `Q_r ≤ 5V`,

which is the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]]
route's §(4), here confirmed at the level of L577(E)'s clauses and
machine-checked (evidence leg O). The coefficient `5` is (E)'s min-pd-depth
factor. The toll clauses consume only `Q_r ≤ 5V` — pd-ness of the anchor is
never used — so they apply verbatim on the H2-supplied anchor subsequence.

## Fences

- **No `(d,g)`-ledger-only content.** Clauses (a)–(e) are `(d,g)`-visible in
  substance: their content is the depth toll `3d' ≤ 2g + q_r`, which the
  grammar witness stream (`g_j = 1`, `d_j = 2` except `d_j = 1` at `j = 2^t`)
  **satisfies** at `V = 1`, so the toll layer alone excludes nothing there;
  clause (b) is inapplicable to the stream only because a `(d,g)` word supplies
  neither `A` nor `m'`. Clauses (f)–(g) pass in substance, consuming
  `log_2(A/M)`, the even-bank product, and the mantissa telescope. Both readings
  are machine-checked.
- **Not wall-blind.** The engine is the `c = 1` `(x+1)` clock: for
  `T_c(x) = (3x+c)/2` the odd-step law is `2y' = 3y + (c−1)`, so the transfer
  identity in (f) fails at every odd step unless `c = 1`. Checked against the
  affine creature's exact 27-cycle (17 odd steps).
- **Freshness is not claimed.** L378's zero law covers consecutive deep points
  only (witnesses `3 → 1`, `23 → 5`); nothing here reads it as a freshness law
  on the anchor stream.
- **Scope, stated loud.** No clause here proves L527, L528, L529, that the
  joint slope-runaway-and-top-density face is empty, or the conjecture. The
  window clause (d) is a statement about the gap at a single hop; the sparse
  clause (e) constrains one asymptotic corner of one subsequence; the global
  clauses (f) bound excursions and exclude nothing. Every eventual statement is
  read past the first anchor (L577's initial-segment fence).
