---
name: g1_tower/L428_shared_break_ledger/routes/pd_pair_three_log_exclusion
desc: |
  Open route (candidate proof, conditional on the unminted linear-forms
  import row): the bounded-bank consecutive-pd-pair exclusion — the
  archimedean three-log bound collides with the exponentially small
  telescope error on every low-low pd pair past an explicit depth
  δ*(M), giving under H1 the pair-max bank law
  max(log2 m_n, log2 m_{n+1}) ≥ φ(Q_n) → ∞ along pd anchors. Sibling
  of dlog_linear_forms_trichotomy (same import gate, archimedean leg,
  no gap hypothesis). Mint gated on the import row plus an independent
  re-derivation.
tags: []
sources: []
status: open
created: 2026-07-29T17:45:00Z
updated: 2026-07-29T17:43:27Z
---

# g1_tower/L428_shared_break_ledger/routes/pd_pair_three_log_exclusion

[[g1_tower/L428_shared_break_ledger/routes/_index|..]]

[[g1_tower/L428_shared_break_ledger/routes/pd_pair_three_log_exclusion/evidence/_index|evidence/]]: Exact-integer checks of every budget leg the route composes — the
canonical-witness identity, the pd cap, the depth step, the pair
ledger, the epsilon-bracket, the even-step and tau budgets, the
coefficient cap, and the on-fiber criterion — plus the door-harness
schedules, with mutation controls. The imported linear-forms bound
itself is not probed.

***

**Status: open — candidate proof awaiting independent verification,
Conditional on the archimedean linear-forms import for the `u ≠ 1` face
(the `u = 1` slice runs on [[g1_tower/L328_rhin87_effective_measure/_index|L328]],
tier read live, no import).** The route's engine is single-front-authored
and its import row is not yet a corpus row: it MINTS only after (i) the
import row exists as a source-carried claim (the same gate the sibling
route `dlog_linear_forms_trichotomy` names; the row's consumer spec rides
both) and (ii) an independent seat re-derives the budget chain. Until
then this page is the statement of record at lead strength.

## The statement (mint-ready, verbatim)

THE BOUNDED-BANK CONSECUTIVE-PD-PAIR EXCLUSION (three-log route;
conditional). Setting: L577's anchor-clearance vocabulary verbatim;
divergent positive shortcut-T orbit past the initial segment; consecutive
pd anchors p_n, depths δ_n, mantissas m_n, exits x_{e_n} = 3^{δ_n}m_n − 1,
canonical witness lengths τ_n = O_n + E_n, clearance Q_n; pair-window
coordinates (L381): O^w_n = δ_n + O_n, ν_n = τ_n + δ_{n+1},
u_n = m_{n+1}/m_n = b/a lowest terms, H_n hops, X_n least anchor value in
(p_n, p_{n+1}]. IMPORT (gated; the same source-carried row the
dlog_linear_forms_trichotomy route names; archimedean leg: Matveev n = 3,
D = 1): |b_1 ln3 − b_2 ln2 − ln(b/a)| >
exp(−C·ln3·ln2·max(ln max(a,b), 0.16)·ln(e·max(b_1, b_2))) when nonzero,
C absolute and explicit. Write C_M := C·ln3·ln2·max(ln M, 0.16).
(0) [the per-anchor witness identity, unconditional] At every
positive-clearance pd anchor the attaining witness is the next pd anchor,
so Q_n = 3δ_{n+1} − 2τ_n and L578(c)/(d) price the pair window; L578(a)
gives Q_n ≤ 5δ_n, hence 3δ_{n+1} ≤ 5δ_n + 2τ_n.
(1) COEFFICIENT CAPS: B_n := max(O^w_n, ν_n) ≤ (5/3)(δ_n + τ_n) <
240·δ_n + 150·log2 M + 284 when m_n ≤ M (via L578(d) and
t_n := log2 x_{e_n} + 1 < 1.585·δ_n + log2 M + 1). (2) THE FORM IS THE
TELESCOPE ERROR (L381 LEMMA LOCK's pair ledger + THEOREM U's hop
product): O^w_n·ln3 − ν_n·ln2 − ln u_n = −ε_n·ln2 ≠ 0 with
ε_n = log2 Φ_n, Φ_n = 2^{ν_n}m_{n+1}/(3^{O^w_n}m_n) > 1. (3) THE ERROR IS
EXPONENTIALLY SMALL IN DEPTH (L579(vi)'s f-bracket + L578(c) +
tail-halving): ε_n < (1/ln2)·H_n/X_n < 1.74·t_n·2^{−0.4·t_n},
t_n ≥ δ_n·L3 > (19/12)·δ_n (certificate 2^19 < 3^12). (4) THE PAIRWISE
ENGINE (divergence only, NO H1): for every M ≥ 1 there is an explicit
δ*(M) — the least δ ≥ 1 beyond which, for ALL δ' ≥ δ,
(19/30)·δ' ≥
log2(1.74·(1.585δ' + log2 M + 1)) + C_M·log2(e·(240δ' + 150·log2 M + 284))
(it exists, and the two sides cross exactly once: the right side's slope
is below (19/30) at the crossing and decreasing, since C_M > 10 forces
the crossing past δ ≈ C_M where the slope has fallen under
1/(ln C_M · ln 2); shape δ*(M) = Θ(C·ln M·ln(C ln M))) — such that NO
positive-clearance pd anchor past the value-floor index with
δ_n ≥ δ*(M) has both m_n ≤ M and m_{n+1} ≤ M. (For u_n = 1 the import is
not consumed: L328's measure gives ε_n > 1/(360·(O^w_n)^{13.3}) — tier
read live.) (5) THE H1 COROLLARY (TENDING consumed at L577(E) exactly):
under H1, eventually always along pd anchors,
max(log2 m_n, log2 m_{n+1}) ≥ φ(Q_n) → ∞ with explicit
φ(Q) = c''·(Q/5)/(C·log2(Q/5)) — equivalently, for every M the low-bank
pd anchors eventually have no two consecutive members; the sub-stream
{n : m_n > M} has gaps ≤ 2. (6) SCOPE, LOUD: pair-max at density 1/2,
never per-anchor; bank LEVEL, never increments; no bar clause of
break_ledger_rate cleared; the pairwise engine survives deleting H1
(shared/L528-side credit, like every fragment); the corollary breaks at
merely-unbounded Q (the mechanical H2 check, run — the eventually-always
proof breaks exactly at L577(E)'s TENDING consumption); single-sided low
returns (m_n ≤ M, m_{n+1} > M) fully open; onset δ*(M) astronomically
large (the import's C) — truth is eventual, effectivity explicit but not
small. Sign-sites consumed: c'_n > 0 odd (accumulated Mersenne carries),
the f-bracket's +1, LOCK's 2^δ | x+1.

## Derivation (each step's carrying row; the full chain)

1. **[witness identity]** At any positive-clearance pd anchor the
   earliest attaining witness of the clearance's closed maximum is the
   next pd anchor — four lines from L577(B)'s positional criterion (the
   earliest attainer is pd by maximality; an earlier pd anchor would
   attain earlier by the criterion run backwards; no anchor lies inside
   the odd run). Recorded as a scope note on
   [[g1_tower/L578_clearance_financing_cap/_index|L578]]'s card. Hence
   Q_n = 3δ_{n+1} − 2τ_n (L578(b)'s accounting identity) and the
   L578(c)/(d) budgets price the consecutive-pd window.
2. **[L578(a)]** Q_n ≤ 5δ_n at pd anchors; with 1: 3δ_{n+1} ≤ 5δ_n + 2τ_n.
3. **[L578(d)]** τ_n < 90·t_n + 80 on divergent orbits past the floor.
4. **[bounded bank]** t_n < δ_n·L3 + log2 M + 1 and t_n ≥ δ_n·L3
   (x_{e_n} = 3^{δ_n}m_n − 1, 3^δ − 1 ≥ 3^δ/2).
5. **[caps]** B_n ≤ (5/3)(δ_n + τ_n) < 240·δ_n + 150·log2 M + 284.
6. **[the fiber-condition identity — L381 LEMMA LOCK + the hop product;
   the lead on L381's ladder]** Λ_n := O^w_n·ln3 − ν_n·ln2 − ln u_n =
   −ε_n·ln2 with ε_n = log2 Φ_n > 0 (c'_n odd > 0), so Λ_n ≠ 0.
7. **[L579(vi) + L379's f-bracket]** ε_n < (1/ln2)·H_n/X_n.
8. **[L578(c) + tail-halving]** H_n ≤ E_n < (3/5)·t_n and
   X_n > 2^{0.4·t_n − 1}, so ε_n < 1.74·t_n·2^{−0.4·t_n}.
9. **[the import; or L328 at u = 1]** ε_n > (e·B_n)^{−C_M}.
10. **[collision]** 2^{0.4·t_n} < 1.74·t_n·(e·B_n)^{C_M} is impossible
    once δ_n ≥ δ*(M) (linear beats logarithmic; single crossing per the
    statement's remark). ∎

The H1 corollary: Q_n → ∞ along pd anchors (L577(E)) makes every late pd
anchor positive-clearance and δ_n ≥ Q_n/5 → ∞ (L578(a)); apply the engine
at every late n and invert the monotone δ*(M).

## Relation to the sibling route (adopt-or-challenge run)

Same instrument family and the SAME import gate as
`dlog_linear_forms_trichotomy` (the 2-adic leg: Yu / Bugeaud–Laurent caps
on per-hop demanded valuations, g-bounded tails, per-block ratchet;
residual = the burst gap). This route works ARCHIMEDEAN-ly on the
consecutive-pd pair with the fiber-condition identity, needs no gap
hypothesis, and lands the bounded-bank pd-pair kill outright — the exact
corner L580's leg (a) leaves open on the pd substream. The conclusion
shape (bank ≥ c·δ/polylog(δ)) matches the sibling's third horn —
independent convergence on the same missing object, which strengthens the
case for minting the IMPORT ROW first: one source-carried row gates both
routes plus the bounded-type hop ceiling. This route does NOT close the
burst gap: the pair-max/density-1/2 gap between its corollary and the
rank-1 door's bar clause 1 is a localization question of the same
species.

## What stands between this route and the bar (named exactly)

(i) The import row's mint (the only conditionality of the `u ≠ 1` face);
(ii) single-sided low pd returns (m_n ≤ M, m_{n+1} > M — untouched by
every standing instrument); (iii) localization from pair-max/density-1/2
to per-window eventually-always (the burst gap's species); (iv) bank
levels → increments in the bar's currency.

## Sanity witnesses (bar clause 5)

Evaluated in `evidence/main.py`: the `g ≡ 1` escape schedule (72 exact
blocks, d_n = n + 2) — pair ledger exact, structural clearance
Q = 3d + 1, bank growth 2,765 → 4,119 bits visible, as the corollary
demands; the two record-margin separation schedules are silent below
δ*(M) by construction — they discriminate the budget chain (which the
probe checks at every scale), not the import constant. Honest note
carried verbatim from the derivation record: nothing on convergent orbits
reaches δ*(M); the import is consumed as published, exactly as L580
consumes Evertse.

## External novelty: UNCHECKED, and blocking

Linear forms in logarithms applied to 3x+1 structures are classical on
the cycle side (Steiner; Simons–de Weger). No published application to
the divergent-side pd/witness structure is known to this corpus, but the
primary-source pass has not run — it rides the scout's docket beside the
import row's transcription task. No novelty language until it lands.
