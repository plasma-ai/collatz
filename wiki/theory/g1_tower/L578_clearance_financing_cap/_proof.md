---
name: theory/g1_tower/L578_clearance_financing_cap/_proof
title: Proof
desc: |
  Proof of L578: the elementary pd cap from the LOCK, the exact
  (E, O) financing form from L521(e) at the even exit with its
  integer certificate, the even-step budget and packing corrections
  from L134(iii)/L29(i) on divergent tails, and the demand side under
  H1 with the canonical next-pd witness and the score telescope.
tags: []
sources: []
created: 2026-07-29T14:30:41Z
updated: 2026-10-07T21:09:14Z
---

# Proof

***

Vocabulary and the anchor/clearance frame are
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s, cited, never
re-derived: anchors, depths, exits, the closed anchor form of `Q_r`, the
positional pd criterion, and leg (E). Windows below are windows of the orbit
from the even exit `e`; every constant is carried by an integer certificate.

**(a) The elementary cap at a pd anchor.** By L577 (E), a run point of depth
`a` in the block is pd iff `5a >= Q_r`; the anchor itself is the run point of
depth `d`, so `r` pd forces `Q_r <= 5d`. The second inequality is the LOCK
primitive of [[theory/g1_tower/L521_lock_pinch_package/_index|L521]]:
`2^d | x_r + 1` gives `2^d <= x_r + 1`, i.e. `d <= log2(x_r + 1)`. Necessity
of the pd hypothesis: the orbit of 9 has depths `1, 0, 3, 2, 1, 0, …`, so
`D3(9) = 5 ≠ 3` (9 is not pd) and its initial anchor has `d = 1` with
`Q = D3(14) = 7 > 5`.

**(b) The exact (E, O) form.** `Q_r > 0` excludes the `max(0, ·)` branch of
L577 (B), so the closed maximum is attained at a genuine later anchor (the
max is attained by `d3_isGreatest`; an even attainer would have score
`−2j <= −2e`, forcing `Q_r = 0`, and an in-run attainer is beaten by its own
anchor since in-run scores fall by exactly 5). Let `r_{j*}` be the earliest
attaining anchor, `tau = r_{j*} − e`, `D = v(x_{r_{j*}})`. Then the
accounting identity `Q_r = 3D − 2·tau` holds exactly. L521(e)'s integer form
— on EVERY window, no hypotheses —

```
2^{v(x_{s+N}) + N} · prod_{odd j}(3x_j)  <=  2 · x_s · 3^O · prod_{odd j}(3x_j + 1)
```

applies at `s = e`, `N = tau` with `v(x_e) = 0` (the exit is even), giving in
log form `D <= log2 x_e + 1 + L3·O − tau + eta~` with `O` the window's odd
steps and `eta~ = log2(A/B)` for `A = prod(3x_j + 1)`, `B = prod(3x_j)`.
Multiply by 3 and subtract `2·tau`, using `tau = O + E`:
`3L3·O − 5·tau = −c·O − 5E` with `c = 5 − 3·L3 > 0` (certificate
`3^3 = 27 < 32 = 2^5`), which is display (b). Exponentiating base 2 with
`2^{3·eta~} = (A/B)^3` and `2^{−c·O − 5E} = 3^{3O}·2^{−5·tau}` gives the
integer certificate term for term; every factor is positive, so the log and
integer forms are equivalent. `E >= g >= 1` because the window opens at the
even exit and contains the block's whole even gap. The tau-form follows from
`O <= tau` (replacing `3^{3O}` by `3^{3·tau}`), and the 20:1 charging ratio
is `20 < 5/c < 21` against `5/5 = 1` (`5/c > 20` iff `c < 1/4` iff
`L3 > 19/12`, certificate `3^12 = 531441 > 524288 = 2^19`).

**(c) The even-step budget.** On a divergent orbit the values tend to
infinity and are pairwise distinct
([[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i): "it is
unbounded iff n_k -> infinity in the archimedean sense, and in that case all
n_k are pairwise distinct", stated for the charter map C; the T-orbit is a
subsequence of the C-orbit, so both properties pass to it).
Past a fixed index every odd value is `>= 6` (values below 6 are finitely
many and each is visited at most once), so each odd window factor obeys
`(3x + 1)/(3x) <= 19/18`, whence `eta~ <= O·log2(19/18)` — this is the
value-floor funding cap, the second display of
[[theory/wall/drift/L134_depth_capacity_ledger/_index|L134]](iii) (span form;
consumed, not re-derived). Substituting into (b):
`Q_r <= 3(log2 x_e + 1) − 5E − c_6·O` with
`c_6 = c − 3·log2(19/18) = 5 − 3·log2(19/6) > 0` (certificate
`19^3 = 6859 < 6912 = 32·6^3`). `Q_r > 0` gives
`5E + c_6·O < 3(log2 x_e + 1)`, and dropping `c_6·O >= 0` gives
`E < (3/5)(log2 x_e + 1)` with integer certificate `32^E < 8·x_e^3`; the
block's own gap satisfies `g <= E`. The factor-409 comparison against the
tau-form is `(3/c_6)/(3/5) = 5/c_6 > 409` (with `c_6 < 5 − 3·(3/2) = 1/2`
sharpened by the certificate to `c_6 < 0.0122`).

**(d) The packing correction.** L134(iii)'s packing display gives, on a span
with pairwise-distinct odd values,
`log P_S <= 1/2 + (1/6)·log k_S` (natural logs), i.e.
`eta~ <= 1/(2 ln 2) + (1/6)·log2 O` in base 2 — span-scoped, which is what
the witness window needs;
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]](ii) is the prefix-form
ancestor and is not cited for the window step. The `T`-window to `C`-window
conversion is exact: expanding each
shortcut odd step into `x → 3x + 1` followed by one halving leaves the odd
values, hence the product, unchanged, and only expands the step count;
distinctness transports by L29(i). With the elementary `log2 N <= N/3 + 1`
for integers `N >= 1` (base cases `N <= 4` by hand; induction needs
`log2((N+1)/N) <= 1/3` for `N >= 4`, certificate `5^3 = 125 < 128 = 2·4^3`),
the tau-form of (b) becomes
`0 < Q_r <= 3X − c·tau + 3(1/(2 ln 2) + (1/6)(tau/3 + 1))` with
`X = log2 x_e + 1`, so `kappa·tau < 3X + 3/(2 ln 2) + 1/2` with
`kappa = c − 1/6 > 1/30` (certificate `L3 < 8/5` from `3^5 = 243 < 256 =
2^8`), giving `tau < 90X + 45/ln 2 + 15` and, substituted back,
`Q_r <= 3·log2 x_e + 3 + 3/(2 ln 2) + (1/2)·log2 tau` with the displayed
bound on `tau` — the `O(log log x_e)` form with explicit constants.

**(e) The demand side.** Under H1, L577 (E) gives `Q_r → ∞` along pd anchors
(TENDING). Then eventually always at every pd anchor: `d >= Q_r/5` (from
(a)); `D = (Q_r + 2·tau)/3 > (2/3)·tau` (the accounting identity with
`Q_r > 0`); and inverting (b)'s tau-form,
`log2 x_e >= Q_r/3 − 1 − eta~ + (c/3)·tau`. *The canonical witness is the
next pd anchor.* Let `rho*` be the earliest anchor after the block attaining
the closed maximum `M`. `rho*` dominates every later anchor score, so by
L577 (B) it is pd; every anchor strictly between scores `< M` (earliest
attainer) and is beaten by `rho*`, so none is pd; no positive-depth pd time
hides inside those blocks (a positive-depth pd time forces its own anchor pd,
by the in-run pullback of L577 (E)'s argument), and no depth-zero gap time in
between is pd (every intermediate block has `Q > 0`, carried by the shift of
L577 (C)). Hence `rho*` is the next pd anchor. Successive witness windows
`[E_n, p_{n+1}]` are therefore pairwise disjoint (each opens at the previous
block's exit and closes at the next pd anchor). With
`S_n = 3·delta_n − 2·p_n` the absolute suffix-record score at the `n`-th pd
anchor, `Q_n = S_{n+1} + 2·E_n` and `E_n = p_n + delta_n` give
`S_n − S_{n+1} = 5·delta_n − Q_n`, nonnegative because `p_n` is pd
(`S_n >= S_{n+1}`), and the sum telescopes:
`sum_{n=a}^{b−1}(5·delta_n − Q_n) = S_a − S_b`.

**(f) Scope.** Nothing above bounds `x_e`; (b)–(d) price, they do not
contradict. Every eventual quantifier is read past the first anchor (L577's
initial-segment fence), and every eventual statement is the
eventually-always TENDING form — the do-not-weaken warning of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] binds each display. ∎
