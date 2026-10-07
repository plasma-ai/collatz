---
name: theory/wall/wallb/d2_d3/L559_chain_ledger_repair
desc: |
  L559 (quantifier-honest successor to L246): horizon-window
  validity telescopes along composable shortcut-map hop chains.
  Under the explicit hypothesis alpha = 0, the drop is bounded by
  endpoint 2-adic reads and osc(gamma), and both-ends-shallow
  chains leave only the oriented gamma budget. The seven committed
  finite exhibits are priced at their exact validity-point
  thresholds; they make no all-threshold or unbounded-chain claim.
  Map: T, q = 3.
tags: []
sources: []
id: L559
statement: |
  SETTING AND INVENTORY. Fix q = 3 and the Terras shortcut map
      T(x) = (3x+1)/2  if x is odd,
             x/2       if x is even.
  Put U_PRIMARY = {x, x+1, x-1, x+3, 3x+1}. For
  m in {0, 2, 4}, real alpha and real coefficients beta_u, and a
  real table gamma on Z/2^m Z, let
      R(x) = alpha log2(x) + sum_{u in U_PRIMARY} beta_u nu2(u(x))
             + gamma_{x mod 2^m}
  on the positive-integer read domain D = {2, 3, ...}; nu2(0) is
  not assigned a finite value. Write B0 = beta_x,
  [a]+ = max(a,0), and
      osc(gamma) = max(gamma) - min(gamma).
  Define k(x) = bitlen(x)-1 and
      hop(x) = T^{k(x)}(x).
  A horizon certificate is (R, delta, n0), where delta > 0 and
  n0 >= 2, whose validity inequality
      R(hop(x)) - R(x) <= -delta
  holds for every x >= n0 for which hop(x) lies in D. Betas have
  arbitrary signs, gamma is arbitrary, and all statements below
  quantify over every delta > 0 and every integer n0 >= 2 for
  which this certificate condition holds.

  TELESCOPE, WITH THE MINIMAL THRESHOLD HYPOTHESIS. Let r >= 1 and
  let x_1,...,x_{r+1} be a hop chain:
      x_{i+1} = hop(x_i)  (1 <= i <= r).
  If x_i >= n0 for 1 <= i <= r and every displayed R-value is
  defined, then
      r delta <= R(x_1) - R(x_{r+1}).
  The endpoint x_{r+1} is read but need not be at least n0. This
  clause uses only composability and holds for every alpha.

  CHAIN LEDGER UNDER AN EXPLICIT HYPOTHESIS. If alpha = 0, then
  every such chain satisfies
      r delta
      <= sum_u [beta_u]+ nu2(u(x_1))
         + sum_u [-beta_u]+ nu2(u(x_{r+1}))
         + osc(gamma).                                      (L)
  Here alpha = 0 is a hypothesis. This claim asserts no theorem
  deriving alpha = 0.

  SHALLOW-BOUNDARY FORM. If x == 2 (mod 4), the U_PRIMARY read
  vector, in the order (x,x+1,x-1,x+3,3x+1), is exactly
  (1,0,0,0,0), and hence
      R(x) = B0 + gamma_{x mod 2^m}
  when alpha = 0. Therefore a chain with both endpoints congruent
  to 2 modulo 4 obeys, in the law's sign orientation,
      r delta
      <= gamma_{x_1 mod 2^m} - gamma_{x_{r+1} mod 2^m}
      <= osc(gamma).                                        (S)
  The beta terms cancel without any sign hypothesis.

  CONDITIONAL HOP-FUNNEL BUDGET. Suppose alpha = 0 and a horizon
  certificate exists. Let h_0 be the start of an n0-high T-orbit
  (every ordinary T-iterate is at least n0), and put
      h_{i+1} = hop(h_i),
      C(h_0) = sum_u [beta_u]+ nu2(u(h_0)) + osc(gamma),
      S = sum_u [-beta_u]+.
  Then for every i >= 1,
      i delta <= C(h_0)
                 + S max_{u: beta_u<0} nu2(u(h_i))            (F)
  whenever S > 0. Thus the displayed maximum has the budget lower
  bound (i delta-C(h_0))/S. If S = 0, every length-r hop chain
  whose validity points are at least n0 and whose start is
  congruent to 2 modulo 4 instead has the finite budget
      r delta <= [B0]+ + osc(gamma).                          (N)
  No existence of long chains is asserted in this clause.

  COMMITTED FINITE EXHIBITS AT THEIR ACTUAL THRESHOLDS. The
  deterministic constructor reproduced by evidence/main.py, whose
  internal search floor is N0 = 2^60, yields shortcut-map hop
  chains with both endpoints congruent to 2 modulo 4 for
      r in {1,2,3,5,8,12,16}.
  Their respective start bit lengths are
      85, 131, 199, 445, 1372, 6193, 28836.
  Every chain has terminal point and whole-chain minimum
      z = 1351079888211148762.
  The actual certificate threshold for an exhibit is the minimum
  M'_r of its r validity points x_1,...,x_r, not the minimum of
  all r+1 reads. Exactly,
      M'_1 = 19346080282258185306036310,
      M'_r = 9673040141129092653018155
              for r in {2,3,5,8,12,16}.
  Consequently every alpha = 0 horizon candidate with n0 <= M'_r
  has the finite-exhibit budget
      delta <= osc(gamma)/r.
  In particular,
      delta <= osc(gamma)/16
  whenever n0 <= 9673040141129092653018155. If S = 0, the
  start-shallow form also gives
      delta <= ([B0]+ + osc(gamma))/r
  at the same per-exhibit thresholds.

  UNTOUCHED REGION. This exhibit inventory is finite, and every
  M'_r is strictly below 2^85. None of these committed exhibits
  has all of its validity points at or above any n0 > 2^85; in
  particular none applies at n0 = 2^100. This claim asserts
  nothing about candidates in that untouched threshold region.
  An all-n0 conclusion would require a proved supply of suitable
  chains above each threshold and at arbitrarily large demanded
  lengths; this claim neither contains nor consumes such a
  construction.

  FENCES. Every map-sensitive formula and every committed chain
  above uses T, not the charter map C; the displayed chain links
  fail when T in hop is replaced by C while the same k(x) is
  retained. The shallow budget is always oriented gamma_start -
  gamma_end, never the reverse. The page fixes q = 3 and makes no
  general-q assertion. Alpha = 0 is assumed, not derived. Finite
  exhibits are asserted only at the
  exact thresholds M'_r and furnish budgets, not an all-threshold
  refutation.
status: proved
tier: 0
depends_on: []
created: 2026-07-27T12:57:21Z
updated: 2026-10-07T19:50:04Z
---

# theory/wall/wallb/d2_d3/L559_chain_ledger_repair

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_proof|_proof]]: Self-contained proof of L559: composable horizon windows
telescope; alpha-zero endpoint bounds give the chain ledger;
shallow reads cancel; the funnel budget is a rearrangement; and
exact finite evidence prices every committed chain at the
minimum of its validity points.

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/_index|evidence/]]: Exact evidence for L559: shallow pinning and the plus sign-site;
seven rebuilt shortcut-map chains with every hop, endpoint, bit
length, and validity minimum checked; the ledger and oriented
budget; the finite threshold gap; a charter-map negative control;
and forward cross-validation. Quick (~0.1 s) checks r <= 5; full
(~1.1 s) checks all exhibits through r = 16. Exit 0 means every
named finite check passes.

***

**Significance.** This is the quantifier-honest successor to the
[[theory/wall/wallb/d2_d3/L246_chain_ledger/_index|L246 defect row being succeeded,
not consumed]]. It preserves the elementary chain telescope and shallow
endpoint cancellation while repairing both load-bearing overstatements:
\(\alpha=0\) is now an explicit hypothesis rather than a conclusion imported
from L301, and every consequence of the committed \(r\le16\) inventory is
gated by the exact minimum of the exhibit's validity points. The terminal read
is deliberately excluded from that minimum because validity is applied at
\(x_1,\ldots,x_r\), not at \(x_{r+1}\).

The refuted horizon-cone row
[[theory/wall/wallb/d2_d3/L301_horizon_non_closure/_index|L301 is context for why no
derivation of that hypothesis is imported]], and the backward-construction row
[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247 is context for where an
all-threshold chain supply is an open hypothesis (H_Fa)]]. Neither row is a
premise of L559; `depends_on` is empty and the proof below re-derives only the
surviving elementary algebra.

**Sign-site.** The \(+1\) enters at the shallow boundary through \(3x+1\).
When \(x\equiv2\pmod4\), it makes \(3x+1\equiv3\pmod4\) odd; simultaneously
\(x+1,x-1,x+3\) are odd and \(\nu_2(x)=1\). Thus the read vector is
\((1,0,0,0,0)\), the two \(B_0\) endpoint terms cancel, and the entire
certificate budget becomes
\(\gamma_{\rm start}-\gamma_{\rm end}\). An argument that changed the sign or
the map at this point would miss the pinch.

**Conventions.** The map is the Terras shortcut map \(T\); \(q=3\). The
potential is evaluated only where every displayed valuation is finite, so
\(\nu_2(0)\) is never silently assigned a real value. The certificate
condition is correspondingly required at starts whose hop endpoint remains in
the read domain. Coefficients and gamma-table entries are real; the executable
checks use exact rational samples for the identities and inequalities.
Quantitative conclusions are budgets conditional on the stated chains, never
coefficient-necessity statements.

**Standing and provenance.** Proved (see `_proof.md`); machine evidence green
in quick and full modes. Author-recorded (tier 0): the universal algebra rests
on `_proof.md`, the finite constructor is reproduced in the author evidence,
and the adopted verifier legs under
[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify/_index|evidence/verify/]]
check the same inventory by structurally different routes. Those legs, the
plain-file snapshot of the reviewed pages under
`evidence/assets/frozen_subject/`, and the disposition on the verify
page are custody only and warrant no tier: the reviewer's report and a grade
by a grader separate from the commissioning chain are retained neither in the
tree nor in its history, and the reviewed pin is not in this repository's
history.

**Standing addendum (verification pass).** This card describes a fresh-context
refutation review of the whole displayed statement frozen for the review of
2026-07-27. The isolated verifier was charged to refute, read committed bytes
only, and returned **refutation-failed**; the commissioning grader graded the
report contract complete. Its strongest attack rebuilt the seven chains as raw
data, rechecked every hop with a one-shot affine-fold engine, recomputed the
validity-point minima without the constructor, and separately built non-fixture
shallow chains with a verifier-owned DFS. It also attacked the
endpoint/validity-point quantifier and the sign-oriented shallow cancellation.
`depends_on` is empty, so clause (e) passes. The disposition under
`evidence/verify/` records the filing-time promotion to tier 1; that promotion
is not in force, because the verdict and grade exist only in that disposition
and in this paragraph, neither of which is a reviewer's report or a grade by a
separate grader. No standing from L246, L247, or L301 is inherited.

**Scope decisions.** The proposition includes exactly the general telescope,
the ledger conditional on \(\alpha=0\), shallow cancellation, the conditional
funnel budget, and the seven finite exhibits at their actual thresholds. It
does not import an all-\(n_0\) backward construction, assert that some beta must
be negative, kill every horizon candidate, transfer the chain data to the
charter map, or make a general-\(q\) statement. The example \(n_0=2^{100}\)
records the recomputed finite gap; it is not an input to the proof of that gap.

## Roadmap

- [x] The surviving telescope, endpoint ledger, and shallow form are
  re-derived with \(\alpha=0\) explicit.
- [x] The seven committed chains are rebuilt and filed at the exact minima of
  their validity points.
- [x] The finite untouched region and all map/sign/scope fences are explicit.
- [x] Fresh-context refutation review described in Standing: verdict
  refutation-failed at the frozen pin, report graded contract complete by the
  commissioning grader; the empty dependency set makes clause (e) clean.
  Neither the report nor a grade by a separate grader is retained.
- [x] Verifier-owned keeper legs adopted under `evidence/verify/` with the
  plain-file snapshot of the reviewed pages; adoption is custody only and
  asserts no tier.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: an independent
  fresh-context refutation review with its report (subject named by
  repository-relative paths and the UTC date of the examination, paths read,
  verdict) and a grade by a separate grader.
  Until then the verdict described in Standing is a card sentence, not a
  record, and the row reads tier 0.

**Next:**

1. The all-threshold direction belongs to a separately proved repair of the
   backward-construction lane; it must supply suitable chains above every
   \(n_0\) at arbitrarily large requested lengths before any unconditional kill
   can cite this ledger.
2. No mathematical repair is owed on this row's frozen statement; the open
   verification obligation is the retained record named in the Roadmap.

## Research

Approaches and exploratory work concerning L559 are collected in
[[research/wall/wallb/d2_d3/chain_ledger_repair_l559/_index|its research collection]].
