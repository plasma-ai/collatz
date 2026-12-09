---
name: theory/g1_tower/L577_anchor_clearance_reduction/_proof
title: Proof
desc: |
  Proof of L577: the run law as the sign-site, pd as an anchor-only
  record, the closed anchor form and one-block carry/reset recursion
  of the clearance, THEOREM U in anchor coordinates with hop
  autonomy, the exact H1 iff on the clearance along pd anchors
  with the initial-segment fence and quantifier discipline, and the
  unconditional pd-anchor recurrence clause.
tags: []
sources: []
created: 2026-07-29T14:30:41Z
updated: 2026-12-08T22:53:40Z
---

# Proof

***

Fix a positive shortcut-`T` orbit `x_k = T^k(n)`, `n >= 1`, and write
`a_k = v2(x_k + 1)` (L527's checkpoint depth) and `B_k = 3a_k − 2k`. L527's
Lean modules supply, kernel-proved, that `D3` is an attained max
(`d3_isGreatest`, in the statement module) and that pd times recur beyond
every index (`exists_isPd_iterate_ge`, in the auxiliary proof file); those two
facts are cited here, never re-derived.
Since `D3(x_k) = max_{j>=k} B_j + 2k` and `3a_k = B_k + 2k`, a time is pd
exactly when `B_k = max_{j>=k} B_j`.

**The run law (the sign-site).** For odd `x`, `T(x) + 1 = 3(x+1)/2`, so
`v2(T(x)+1) = v2(x+1) − 1`; and `a_k >= 1` iff `x_k` is odd. The depth
therefore decrements by **exactly** one through an odd run. Call `r` an
**anchor** when `a_r >= 1` and (`r = 0` or `a_{r−1} = 0`): the anchors are the
maximal-odd-run starts, an anchor of depth `d = a_r` occupies times
`r, …, r+d−1` with depths `d, …, 1`, and `e(r) := r+d` is even. Anchors are
infinite (a positive integer cannot be halved forever) and their intervals
tile the times from the first anchor onward. Every exactness below descends
from this identity: erase the `+1` and there is no run law, no anchor
structure, and no reduction. A drift or word-count statement that never reads
`v2(x+1)` has not engaged this site.

**(A) pd is an anchor-only record.** For every time `k`, `pd(k)` holds iff
`B_k >= B_rho` for every anchor `rho > k`. *Argument.* One direction is
immediate. For the other it suffices that `B_k >= B_j` for all `j > k`, and
the `j` split into three exhaustive cases: inside `k`'s own run the run law
gives `B_j = B_k − 5(j−k)`; at an even `j` we have `B_j = −2j <= −2k <= B_k`;
and an odd `j` in a later run has `B_j = B_rho − 5(j−rho) <= B_rho` for its
own anchor `rho > k`. Hence
`D3(x_k) = max(3a_k, max_{anchors rho>k}[3a_rho − 2(rho−k)])`: no non-anchor
time carries any information about `D3`, `pd`, `H1` or `H2`.

**(B) The clearance in closed anchor form.** For an anchor `r` with `d = a_r`
and `e = e(r)`, put `Q_r = D3(x_e)`. Then
`Q_r = max(0, max_{anchors rho>e}[3a_rho − 2(rho − e)])`, because `a_e = 0`
and there is no anchor in `(r, e]`. Restricted to anchors, (A) reads: `rho_i`
is pd iff `3a_{rho_j} − 3a_{rho_i} <= 2(rho_j − rho_i)` for every later anchor
`rho_j` — the pd predicate is **positional**.

**(C) The one-block recursion and the carry/reset dichotomy.** For consecutive
anchors `r < r'` with `d' = a_{r'}` and even-gap length `g = r' − e(r) >= 1`,

```
Q_r = max( 0 , 3d' - 2g , Q_{r'} - 2(d' + g) )
```

so the clearance **resets** to the next block's own demand
`max(0, 3d' − 2g)`, forgetting the far future, or is **carried**, with
`Q_{r'} = Q_r + 2(d' + g)` exactly — two units per elapsed time step, no
approximation; the two branches are NOT exclusive (seed 27, anchor `r = 18`
attains both: `d = 4, g = 1, d' = 1, Q_r = 1, Q_{r'} = 5`,
reset = carry = 1), so any argument splitting on cases gives reset tie
priority. *Argument.* Split the anchors `rho > r`
in (B) into `rho = r'`, contributing `3d' − 2g`, and `rho > r'`, whose terms
shift by `−h` with `h = 2(d'+g) > 0` when re-based at `e(r')`. Writing
`A = max_{anchors rho>r'}[3a_rho − 2(rho − e(r'))]` so `Q_{r'} = (A)_+`, the
positive-part identity `(A − h)_+ = ((A)_+ − h)_+` for `h >= 0` gives
`Q_r = max(0, 3d' − 2g, Q_{r'} − 2(d' + g))`.

**(D) The stream is THEOREM U's stream.** Write `x_r + 1 = 2^{a_r} m_r` with
`m_r` odd — L428's anchor coordinates. Iterating the run law over the run
gives `x_{e(r)} + 1 = 3^{d} m_r`, hence `x_{e(r)} = 3^{d} m_r − 1`,
`g = v2(3^d m_r − 1)`, `x_{r'} = (3^d m_r − 1)/2^{g}`, and

```
m_{r'} * 2^{d' + g} = 3^{d} m_r + (2^{g} - 1),
```

which is THEOREM U ([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]])
with `v = g`. Two things this adds to the cited row, without re-deriving it:
the hop is **autonomous** (the pair `(d, m)` fixes `g`, `d'` and `m'`), and
`d' >= 1` always, since `3^d m_r − 1 = 2^{g}u` with `u` odd forces
`3^d m_r + 2^g − 1 = 2^{g}(u+1)` with `u+1` even.

**(E) The exact H1 demand, in hop coordinates.** The clearance controls the
horn: a run point of depth `a ∈ {1,…,d}` at time `e−a` is pd iff `5a >= Q_r`
(its score is `5a − 2e` and everything at or past `e` has maximum `Q_r − 2e`),
so the minimum pd depth in a pd-anchor block is `ceil(Q_r/5)` when `Q_r > 0`
and `0` when `Q_r = 0`, and therefore `H1` holds iff `Q_r -> infinity` along
pd anchors. *Argument for the "therefore", which makes the equivalence
complete in place.* A positive-depth pd time pulls back through its run to the
run's anchor: in-run scores decrease by exactly 5 per step, no anchor lies
strictly inside a run, so (A) transfers the record property to the anchor,
which is therefore pd of at least the checkpoint's depth — every
positive-depth pd time lies in a pd-anchor block, with depth at least that
block's minimum. A depth-zero pd time at or past the first anchor sits in some
block's even gap; were that block's `Q_r > 0`, the index attaining the future
maximum would lie at or past the next anchor and strictly beat every gap score
(gap scores `−2j` fall below `B_e = −2e < Q_r − 2e`), so no gap time could be
pd — hence its block has `Q_r = 0`, which conversely makes the first even exit
pd at depth 0 and the anchor pd (`0 <= 5d`). Blocks with anchor below any
fixed bound cover finitely many times, and pd anchors recur beyond every index
(`exists_isPd_iterate_ge` plus the pullback), so `H1`'s eventual quantifier
reads blockwise in both directions: for every `V`, "eventually every pd time
is deeper than `V`" holds exactly when "eventually every pd anchor has
`Q_r > 5V`" does — with both quantifiers read past the first anchor per the
statement's initial-segment fence. With (B) this is a statement about the
stream alone:

> `H1` holds iff for every `V` there is `R` such that every pd anchor `r >= R`
> admits a later anchor `rho` with `3a_rho − 2(rho − e(r)) > V`.

Read plainly: from the first even exit of every late pd anchor block, the
orbit must reach a later anchor whose depth beats two-thirds of its own
arrival delay by an unbounded and growing margin. **Quantifier discipline:**
this is the eventually-always form, matching the repaired tending horn the
shell pins — the shell's do-not-weaken warning is load-bearing here, and a
rate law stated against merely-unbounded depths would overlap
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|H2]] and register
false progress. ∎

**(F) pd anchors recur beyond every index.** For every index `k` there is a
pd anchor `rho >= k`; no hypothesis on the orbit beyond positivity is
consumed — neither H1 nor divergence. *Argument.* Anchors are infinite (the
run-law paragraph above), so `{B_rho : rho >= k, rho an anchor}` is a
nonempty set of integers; every element satisfies
`B_rho <= max_{j>=k} B_j = D3(x_k) − 2k`, finite because the defining max is
ATTAINED (`d3_isGreatest`, cited). A nonempty integer set bounded above
attains its supremum `M`; let `rho*` be the least anchor `>= k` with
`B_{rho*} = M`. Every anchor `rho > rho*` has `B_rho <= M = B_{rho*}`, and
(A) — stated for arbitrary times `k`, so applicable at the anchor `rho*` —
gives `pd(rho*)`. ∎

*Remark (a strictly weaker second route, recorded for completeness).*
Inside a run starting at anchor `r` with depth `d`, the run law gives
`B_{r+i} = B_r − 5i` for `0 <= i < d`, so a pd time of positive depth forces
its own anchor to be pd (`max_{j>=r} B_j = max(B_r, B_k) = B_r`). Under H1
all sufficiently late pd times have positive depth, so pd-TIME recurrence
(`exists_isPd_iterate_ge`) transfers to pd anchors — but only under H1; the
unconditional argument above is the one the clause asserts.

*Why the clause is stated.* Every consumer of (E) that selects "the next pd
anchor" needs recurrence of pd ANCHORS, and the kernel fact
`exists_isPd_iterate_ge` covers pd TIMES only — a pd time need not be an
anchor. The clause closes that gap in the reduction's consumer interface;
it bounds nothing and leaves L527 exactly as open as it found it.
