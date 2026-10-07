---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/s1_size_lemma
title: (S1) proved — the explicit Archimedean window for the depth continuant
desc: |
  Candidate Lemmas S1/S2 and Corollary D: the explicit two-sided
  Archimedean window for L618's depth continuant K_{r,j} (all constants
  explicit, two-line induction on the recurrence), the classical
  conductor size, and the proved lower bound on the feasibility window
  Delta — the size leg the selector theorem's (Gaps)/(D) chain
  consumes. Checker: evidence/depth_free/s1_size_lemma_check.py.
tags: []
sources: []
created: 2026-07-30T09:16:32Z
updated: 2026-10-07T21:24:50Z
---

# (S1) proved — the explicit Archimedean window for the depth continuant

***

**Standing: author-recorded, tier 0, audit open.** Candidate proof awaiting
adversarial audit. This is the size lemma the bar-item-4 reduction note
([[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_reduction|selector_reduction]])
names as its single open brick
— here it is proved with explicit constants, by a two-line induction on
L618's own recurrence, with every leg verified exactly by
`s1_size_lemma_check.py` (EXIT=0, `ALL SECTIONS PASSED`). It composes
L337(N1)'s continuant coefficients and L618's depth continuant at their live
ledger standing (tier 0 candidates) plus classical continued-fraction theory;
it promotes no row and mints nothing.

**What this does and does not discharge.** It discharges (S1) — the named
open obligation of the reduction note — and therefore turns the note's
criterion (\*) into a *proved* lower bound on the feasibility window `Delta`.
It does NOT discharge bar item 4 by itself: the glue items are named at the
end with where each landed, and the universal quantifier's dependence on the
partial quotients of `log_2 3` is stated as a finding, not hidden.

<!-- BEGIN PRECISE STATEMENT -->

**Setting (L337(N1) / L618, verbatim objects).** Let `p_n/q_n` be the
convergents of `alpha = log_2 3` with partial quotients `a_n`
(`p_n = a_n p_{n-1} + p_{n-2}`, `q_n = a_n q_{n-1} + q_{n-2}`, seeds
`(p_{-1},q_{-1}) = (1,0)`, `(p_0,q_0) = (1,1)`), `theta_n = q_n alpha - p_n`,
`D_n = 2^{p_n} - 3^{q_n}`, and

    H_n = sum_{t=0}^{a_n - 1} 3^{(a_n-1-t) q_{n-1}} 2^{t p_{n-1}},
    A_n = 3^{q_{n-2}} H_n,      B_n = 2^{a_n p_{n-1}},
    K_{r,r} = 0,  K_{r,r+1} = 1,  K_{r,n} = A_n K_{r,n-1} + B_n K_{r,n-2}.

**Candidate Lemma S1 (explicit Archimedean window for the depth
continuant).** For all `0 <= r <= j - 2`, with `m = j - r`,
`P = prod_{n=r+2}^{j} a_n`, and `eps_r = 4/q_{r+1} + 4/q_{r+2}`:

    (S1-exact)   prod_{n=r+2}^{j} A_n  <=  K_{r,j}
                 <=  prod_{n=r+2}^{j} A_n * prod_{n=r+3}^{j} (1 + x_n),
                 where x_n = B_n / (A_{n-1} A_n) <= 8/(a_{n-1} a_n),
    (S1-ratio)   P <= q_j / q_{r+1} <= 2^{m-1} P,
    (S1-window)  p_j - p_{r+1} + log2(q_j/q_{r+1}) - (m-1) - eps_r
                   <=  log2 K_{r,j}  <=
                 p_j - p_{r+1} + log2(q_j/q_{r+1}) + log2(9)(m-2)_+ + eps_r,

with `(m-2)_+ = max(0, m-2)` (so at `m = 2` the upper product is empty and
`K_{j-2,j} = A_j` exactly — the W2S anchor object). In particular
`log2 K_{r,j} = p_j - p_{r+1} + log2(q_j/q_{r+1}) + O(m)` with every constant
explicit — the (S1) of the bar-item-4 reduction note, proved.

**Candidate Lemma S2 (explicit conductor size; classical).** For all
`j >= 2`:

    p_j - log2(q_j + q_{j+1}) - 1.03  <  log2 |D_j|  <  p_j - log2 q_{j+1} - 0.03.

**Candidate Corollary D (the feasibility window, proved lower bound).** For
all `0 <= r <= j - 2`, with `b = p_{r+1} + p_r - 2`:

    Delta(r,j) := log2|D_j| - log2 K_{r,j} - b/2
      >=  (p_{r+1} - p_r)/2  -  log2( q_j (q_j + q_{j+1}) / q_{r+1} )
          -  log2(9)(m-2)_+  -  eps_r  -  0.03,

and symmetrically `Delta(r,j) <= (p_{r+1}-p_r)/2 - log2(q_j q_{j+1}/q_{r+1})
+ (m-1) + eps_r + 0.97`. Under the bar-item-4 reduction note's criterion
(tier 0, cited not re-proved: feasible thresholds `A < C` for the F_0/F_3
base inequalities exist iff `Delta > O(1)`, window width
`C - A = 2 Delta/alpha + O(1)` absolute), this lower bound makes the
window's existence and width a *theorem of the ladder data*: the left side
grows geometrically in `r` (`p_{r+1} - p_r >= p_{r-1}`), the right side
logarithmically in `q_j q_{j+1}` and linearly in `m`.

**Exact instances (verified by the checker, exact integers).** At the five
proved-threshold pairs the bound and the exact `Delta` are

    (6,8):   bound 185.34,  exact 186.01,  window ~ 235 seams
    (8,10):  bound 11818.68, exact 11819.43, window ~ 14914 seams
    (8,11):  bound 11813.41, exact 11817.12, window ~ 14912 seams
    (8,12):  bound 11809.09, exact 11816.61, window ~ 14911 seams
    (8,13):  bound 11799.99, exact 11810.03, window ~ 14903 seams

matching the exactly derived thresholds of the horizon proof (`C - A` =
229 / 14,909 / 14,906 / 14,906 / 14,898) within the reduction note's stated
`O(1)` (~5 seams).

**Statement fences.** This is a pure size lemma about ladder objects: it
makes NO divisibility exclusion, no cell claim, no census claim, no descent
claim, and supplies no substitute for the UC_mS valuation witness — by
itself it answers none of L5/L118/L167 and is fenced from being presented as
if it did. Every object is built from the ladder alone, so the lemma is
c-covariant by construction (`3n+c` never enters). It claims no universal
gcd fact (Theorem CG's `(j,m) = (11,7)` resonance stands untouched) and no
bound at any pair beyond the displayed inequalities. The identity+gcd
obituary is untouched: this bound is the SIZE leg the obituary demands, not
a shortcut around it. No Bajpai–Bennett input. The exact base boundary
`j = 3,4,5,6` of the door is untouched by this lemma (it claims sizes, not
certifications; the adaptive row below shows `m = 2` infeasible at
`j = 4, 5` — consistent with the base residuals living exactly there).

<!-- END PRECISE STATEMENT -->

## Proof

Everything is elementary given two classical continued-fraction facts,
which the corpus's own instruments already consume and whose finite
consequences the checker verifies exactly at every index it touches:

    (F1)  1/(q_n + q_{n+1}) < |theta_n| < 1/q_{n+1},  sign theta_n = (-1)^n
    (F2)  theta_n = a_n theta_{n-1} + theta_{n-2}   (the shared recurrence).

(The checker certifies the pinned digit list `[1,1,1,2,2,3,1,5,2,23,2,2,
1,1,55,1]` by exact alternation + mediant-crossing comparisons of
`3^q` against `2^p` — the digits are certified, never trusted from memory.)

**Step 1 (normal form of `A_n`).** Writing `3^{q_{n-1}} = 2^{p_{n-1} +
theta_{n-1}}`, every term of `H_n` is `2^{(a_n-1)p_{n-1} + i·theta_{n-1}}`
for `i = a_n-1-t`, so

    A_n = 2^{(p_n - p_{n-1}) + theta_{n-2}} · G_n,
    G_n = sum_{i=0}^{a_n-1} 2^{i·theta_{n-1}},

using `p_{n-2} + (a_n - 1) p_{n-1} = p_n - p_{n-1}`. Since
`(a_n - 1)|theta_{n-1}| < a_n/q_n <= 1` (by (F1) and `q_n >= a_n q_{n-1}`),

    a_n · 2^{-(a_n-1)|theta_{n-1}|}  <=  G_n  <=  a_n · 2^{(a_n-1)|theta_{n-1}|}.

**Step 2 (the product).** Multiplying the normal form over
`n = r+2, …, j` telescopes the 2-exponent to `p_j - p_{r+1} + Sigma`,
`Sigma = sum_{k=r}^{j-2} theta_k`. By (F1) and `q_{k+2} >= 2 q_k`,
`|Sigma| <= sum_{k>=r} 1/q_{k+1} <= 2/q_{r+1} + 2/q_{r+2}`; likewise
`sum_{n=r+2}^{j} (a_n-1)|theta_{n-1}| <= sum_{k=r+1}^{j-1} 1/q_k <=
2/q_{r+1} + 2/q_{r+2}`. Hence

    | log2 prod A_n  -  (p_j - p_{r+1})  -  log2 P |  <=  eps_r.

(Remark, not needed below: the theta-part of the pure-power piece
telescopes exactly — `theta_{n-2} + (a_n - 1) theta_{n-1} = theta_n -
theta_{n-1}` by (F2) — so `prod 3^{q_{n-2} + (a_n-1)q_{n-1}}` alone already
carries `2^{p_j - p_{r+1} + theta_j - theta_{r+1}}`.)

**Step 3 (ratio).** `a_n q_{n-1} <= q_n <= (a_n + 1) q_{n-1} <= 2 a_n
q_{n-1}` gives `P <= q_j/q_{r+1} <= 2^{m-1} P` over the `m - 1` indices.

**Step 4 (the K window; induction on the recurrence).** Lower:
`K_{r,r+1} = 1`, `K_{r,r+2} = A_{r+2}`, and inductively
`K_{r,n} = A_n K_{r,n-1} + B_n K_{r,n-2} >= A_n prod_{r+2}^{n-1} A_i`
since `B_n K_{r,n-2} >= 0`. Upper: set
`U_n = prod_{i=r+2}^{n} A_i · prod_{i=r+3}^{n} (1 + x_i)`. Then
`U_n = A_n U_{n-1} + B_n · U_{n-1}/A_{n-1}` and
`U_{n-1}/A_{n-1} = (1 + x_{n-1}) U_{n-2} >= U_{n-2}`, so
`K_{r,n} <= A_n U_{n-1} + B_n U_{n-2} <= U_n` inductively from
`K_{r,r+1} = U_{r+1}`, `K_{r,r+2} = U_{r+2}`. (This is L618(ii)'s
matching-sum dominance — the all-unmatched matching `prod A_n` dominates —
run through the recurrence so that no matching enumeration is needed.)

**Step 5 (the x bound).** By Step 1,
`x_n = 2^{-(theta_{n-3} + theta_{n-2})} / (G_{n-1} G_n)`, and with the
G lower bounds and (F1),

    x_n <= 2^{ e_n } / (a_{n-1} a_n),
    e_n = |theta_{n-3}| + a_{n-1}|theta_{n-2}| + (a_n - 1)|theta_{n-1}|
        <  2/q_{n-2} + 1/q_{n-1}  <=  3,

so `x_n <= 8/(a_{n-1} a_n)` and `log2 prod (1 + x_n) <= log2(9) · (m-2)_+`.

**Step 6 (assembly).** `log2 K_{r,j} = log2 prod A_n + log2(K/prod A_n)`
with Step 4's window `[0, log2(9)(m-2)_+]` for the second summand and
Steps 2–3 for the first. That is (S1-window).

**Step 7 (S2).** `|D_j| = 2^{p_j} |2^{theta_j} - 1|`, and for
`0 < |t| <= 1/2`, `|t| ln 2 · 2^{-|t|} < |2^t - 1| < |t| ln 2 · 2^{|t|}`
(from `x e^{-x} < 1 - e^{-x} < x` and `x < e^x - 1 < x e^x`). With (F1),
`log2 ln 2 = -0.5288…`, and — for `j >= 2` — `|theta_j| < 1/q_{j+1} <=
1/q_3 = 1/5`, both edges follow with room
(`-0.5288 + 0.2 < -0.03` and `-0.5288 - 0.2 > -1.03`).

**Step 8 (Corollary D).** Substitute (S1-window)'s upper edge and (S2)'s
lower edge into `Delta = log2|D_j| - log2 K_{r,j} - (p_{r+1}+p_r-2)/2`;
the `p_j` cancels and `p_{r+1} - (p_{r+1}+p_r)/2 = (p_{r+1}-p_r)/2`. The
upper form uses the opposite edges. ∎

## What the checker verifies (exact, `EXIT=0` required)

Section 1: ladder anchors, digit certification (alternation + mediant, all
exact big-integer comparisons through `n = 15`, i.e. through
`3^{q_14+q_15}` at ~34 Mbit). Section 0: the j = 8 dossier spot-checks
(`v_3(K_{6,8}) = 53`, the tie-slice identity and `v_2 = 84`, the m = 2
anchor at every `j <= 13`). Section 2: (S1-exact) legs (a)/(b)/(c)/(d) as
pure integer comparisons at all 78 pairs `0 <= r <= j-2 <= 11`. Section 3:
(S1-window) at float granularity (the exact legs are the proof's leaves;
the float check is a consistency net) — true residual max **0.7769 bits**
at `(r,j) = (11,13)`. Section 3b: the standard-word height discrepancy
window at every level `j <= 13` plus the prefix property (glue item 1's
exact horizon form). Section 4: (S2) at `j = 2..14` against exact
`|D_j|` (through the 16.8 Mbit `D_14`, beside the giant partial quotient
`a_14 = 55`). Section 5: Corollary D against exact `Delta` at all 78
pairs, the five proved-threshold pairs, and the adaptive `m = 2` row.
Section 6: the twin and c-freeness controls.

Run, from the door's `evidence/depth_free/` directory:

```sh
python3 s1_size_lemma_check.py
# EXIT=0, "ALL SECTIONS PASSED"
```

The report is written to `output/s1_size_lemma_output.json`. Expected runtime
is under a minute (the digit certification's ~34 Mbit comparisons dominate).

**Calibration note (recorded so nobody misreads the two measurements).**
The reduction note measured the (S1) residual as `<= 0.5` bits over its 45
pairs; this checker's full 78-pair sweep finds **0.78** bits at
`(r,j) = (11,13)`. Both are right: the larger residual lives exactly where
consecutive partial quotients equal 1 (`a_12 = a_13 = 1`), where
`x_n = 2^{-(theta_{n-3}+theta_{n-2})}` is ~1 and the matching sum
genuinely gains a near-full bit per such edge. This is why (S1)'s O(m)
term cannot be removed wholesale — it is not slack, it is the Fibonacci
region of the continued fraction pushing back.

## The glue items for bar item 4 (named, with where each landed)

With (S1) proved, the reduction note's criterion is a proved lower bound on
`Delta`. Bar item 4 (the symbolic selector) additionally needed the four glue
items below. Items 1–3 are discharged inside
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_theorem|selector_theorem]]
(the height law (H)/(HD), the eleven-family endpoint table driven by the two
derived ratios, and the finite tie datum, once hypothesis (H4) and now proved
level-free on
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/h4_level_free|h4_level_free]]);
item 4 is that theorem's
stated limitation, sharpened on
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/depth_reach|depth_reach]].
They are kept here in their original form because they document why the
selector has the shape it has:

1. **The threshold-existence glue.** The criterion consumes
   `E_s = alpha·s + O(1)` (the standard word's height discrepancy) to turn
   a `Delta` window into integer thresholds `A < B < C` for E-values. The
   checker now pins this EXACTLY at every level the bar's horizon touches:
   `E_s - alpha·s ∈ (alpha-2, alpha-1) = (-0.4150, 0.5850)` at every
   interior seam, every `j = 2..13` (checker section 3b, built on the
   committed instrument's own word construction, with the prefix property
   `s_{j-1} = s_j[:q_{j-1}]` verified alongside). For the
   all-levels statement the classical mechanical-word bound needs its
   cited form; for the horizon it is now exact.
2. **Symbolic defect-family domination.** At the five proved pairs the
   tightest family is always the base; the reduction to base-families-only
   needs the (provable, sketched in the resolution record) `~log2 q_j`-bit
   gap between defect and base families stated and proved uniformly.
3. **The tie-slice finite input.** Lemma V's F_0 slice needs its at-most-two
   `u = b` height solutions and two block valuations per DEPTH (not per
   level; they are level-free below `q_{j-1}` by the prefix property) —
   finite, but an input the selector's hypotheses must carry.
4. **The universal quantifier is q_{j+1}-loaded — the mu finding.** The
   `- log2(q_j + q_{j+1})` term in Corollary D is real: a level whose NEXT
   partial quotient is astronomically large (`log2 a_{j+1}` comparable to
   `(p_{r+1}-p_r)/2` for every admissible `r <= j-2`, i.e. to `~0.4·p_{j-1}`)
   would sink every depth's window at that level. Bounding this for ALL
   levels is exactly an irrationality-measure statement for `log_2 3` —
   the corpus's existing "framed mu >= x" convention (the full_window
   door's repaired census route) is the shape the universal selector must
   take, or the per-level inequality stays a checkable hypothesis. This is
   a finding about the problem, not a defect of the method: the conductor
   window (the L118 coupling) reappears at the selector level as the
   irrationality measure of `log_2 3`.

Per-level feasibility is NOT conditional: at every `8 <= j <= 13` the
checker proves `Delta > 2` outright (adaptive row: `m = 2` is feasible at
`j = 6` and every `8 <= j <= 13`; infeasible by this bound at the base
levels `j = 4, 5` — exactly where the door's residuals live — and at
`j = 7`, which Cond_3 covers without any depth).
