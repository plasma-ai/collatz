---
name: research/g0_cycles/hercher_ladder_stall_l119/leads/unconditional_corner_m_floor
desc: |
  Open lead: candidate derivation of the corner-cell m-floor m >= 92
  from only L2's cycle equation, the +1 run law, and Theta at the cell
  -- no verification floor, no Hercher Thm 21/21', no printed SdW 3(d),
  no X* (circular). The instrument saturates at m = 92: it cannot
  output m >= 93 at any admissible floor. Not independently verified;
  the conclusion is published (Hercher) and in-tree (L119, L4) -- the
  contribution is the hypothesis list at the one cell the corner map
  needs. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T03:21:17Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/hercher_ladder_stall_l119/leads/unconditional_corner_m_floor

[[research/g0_cycles/hercher_ladder_stall_l119/leads/_index|..]]

[[research/g0_cycles/hercher_ladder_stall_l119/leads/unconditional_corner_m_floor/evidence/_index|evidence/]]: Deterministic stdlib checker for the unconditional corner m-floor lead -- verifies ingredient (R2) on seeded orbit segments and both product identities exactly in rationals, recomputes the cell constants and the (R0) floor chain, runs the scan at Y = 2^84 - 1 by closed form and exact DP in required agreement, and prints the m = 92 saturation table.

***

**Status: open.** A **lead**, not a claim: the statement is a candidate
proof, not independently verified. **Tier: 0.**

## Statement — candidate proof, not independently verified

Map convention: the shortcut map \(T(x) = x/2\) (x even), \((3x+1)/2\)
(x odd). Corner cell \(K = 205632218873398596256\),
\(A = 325919355854421968365\) (the pair \((q_{43}, p_{43})\) of
continued-fraction convergents of \(\log_2 3\)), \(\Delta = 2^A - 3^K > 0\),
\(\Theta = 3^K/\Delta\), \(t_0 = \lfloor\Theta\rfloor\). For a T-cycle, a
*local minimum* (equivalently a block start) is an odd element whose cyclic
predecessor is even; \(m\) is their number.

> **Candidate.** Every T-cycle at the corner cell has \(m \ge 92\).

The point of the statement is not the number —
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]] and
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4]] already carry
\(m \ge 92\) at tier 0 — but its hypothesis list. This derivation consumes
**only** [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]'s cycle
equation (tier 1), the \(+1\) run law, and \(\Theta\) computed at the cell.
It does not consume:

- the verification floor \(X_0 = 2^{71} - 1\) (C2);
- Hercher's printed Theorem 21, whose proof
  [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]] records as gapped,
  repaired only as Theorem 21' under a weakening flag with per-consumer
  machine-checked coverage;
- printed Simons–de Weger Theorem 3(d);
- the closing price \(X^*\)
  ([[theory/g0_cycles/L230_w92_closing_price/_index|L230]],
  [[theory/g2_divergence/cyc/L240_one_bit_window_form/_index|L240]]). This last
  exclusion is not fastidiousness: \(X^* = \lceil 1/(\Lambda -
  \mathrm{wsum}(q'))\rceil\) is computed from the Hercher window *under the
  m = 92 hypothesis*, so any \(m \ge 92\) argument that consumes \(X^*\) is
  circular.

## Objects

Index the block starts cyclically from the cycle minimum: \(y_1 = x\), and
for each \(j\)

- \(v_j = y_j + 1\), \(k_j = v_2(v_j)\), \(z_j = v_j/2^{k_j}\) (odd),
- \(e_j\) = the length of the even run following block \(j\),
- \(W_j = \log_2 v_j\).

## Ingredients

**(R0) The minimum is a block start, and it sits above \(\Theta\).** If the
cyclic predecessor of the minimum \(x\) were odd, it would be
\((2x-1)/3 < x\); hence \(x\) is a block start and every block start
satisfies \(y_j \ge x\). The floor: L2(c)+(d) give
\(x = \rho/\Delta \ge (3^K - 2^K)/\Delta = F\) for the minimum rotation.
At the cell, \(\Theta - F = 2^K/\Delta = 2^{-1.2029\times10^{20}}\) while
\(\Theta\)'s fractional part is \(0.4389\), so \(F\) is a non-integer with
\(\lfloor F\rfloor = t_0\), and the integer \(x\) satisfies

> \(x \ge \lceil F\rceil = t_0 + 1 > \Theta > 2^{73}\)

— unconditional, carried by L2 alone plus the cell's computed constants.
(In-tree the floor is also delivered with extra strength by
[[theory/g0_cycles/L371_t_equals_f/_index|L371]](iv)'s unconditional strip kill,
\(x > \Theta + H^*\); the L2-only chain is used here because it keeps the
hypothesis list minimal.)

**(R1) \(k_j \le W_j\).** \(2^{k_j} \mid v_j\) and \(v_j > 0\), so
\(2^{k_j} \le v_j\).

**(R2) The block recursion.** For odd \(u\), \(T(u) + 1 = 3(u+1)/2\), so a
run of \(r\) odd steps from \(u\) satisfies \(T^r(u) + 1 = 3^r(u+1)/2^r\)
and the run length is exactly \(v_2(u+1)\) (the \(+1\) run law). Applying
it at block \(j\) and then \(e_j\) halvings,

> \(3^{k_j} z_j + 2^{e_j} - 1 = 2^{e_j + k_{j+1}} z_{j+1}\),

equivalently \(v_{j+1} = 3^{k_j} v_j / 2^{k_j + e_j} + 1 - 2^{-e_j}\).
Since \(3^{k_j} v_j / 2^{k_j+e_j} = v_{j+1} - 1 + 2^{-e_j} > y_{j+1} \ge
x > 2^{73}\) by (R0), the additive term costs at most
\(\log_2(1 + 2^{-73}) < 2^{-72}\) bits (from \(\ln(1+u) < u\) and
\(1/\ln 2 < 2\); the doubled constant is forced — \(\log_2(1+u) > u\)
for \(u > 0\), so \(2^{-73}\) itself is not a valid budget), and with
(R1),

> \(W_{j+1} \le \delta\,W_j - e_j + 2^{-72}\), \(\quad\delta = \log_2 3\).

(The evidence engine budgets the slack at \(2^{-70}\) per step —
conservative fourfold headroom; accumulated over a 92-block cycle the
inflation is \(6.24\times10^{-3}\) bits against a 5.26 % margin.)

**(R3) \(\Sigma_j k_j = K\)** — the odd steps partition into the \(m\) runs.

**(R4) The product identity, regrouped by block.** This is
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]](i) (tier 0, kernel-checked),
\(2^n/3^k = \Pi_{\text{odd } x_j}(1 + 1/(3x_j))\), with each block's
\(k_j\) odd-element factors collapsed into one — equivalently, multiply
(R2) around the cycle and divide by \(3^K \Pi_j z_j\):

> \(\Pi_{j=1}^m (1 + \varepsilon_j) = 2^A / 3^K = 1 + 1/\Theta\),
> \(\quad\varepsilon_j = (2^{e_j} - 1)/(3^{k_j} z_j)
> = (2^{e_j} - 1)/(2^{e_j} y_{j+1} + 1)\).

All \(\varepsilon_j > 0\), and \(\varepsilon_j < 1/y_{j+1}\). Since
\(\ln(1+t) < t\),

> \(\Sigma_{j} 1/y_j > \ln(1 + 1/\Theta)\), the sum over all \(m\) block
> starts.

**The regrouping is the one genuinely load-bearing move.** L3(ii) bounds
the minimum from the same identity but with \(K\) factors, giving
\(x < K\Theta/3 \approx 6.9\times10^{19}\cdot\Theta\); the block form has
only \(m\) factors and gives \(x < m/\ln(1+1/\Theta) \approx m\Theta\),
tighter by \(K/(3m) \approx 7.4\times10^{17}\). Everything downstream runs
on that cap. (In-tree the best *conditional* cap is far sharper —
\(X^* \approx 1.534\,\Theta\) — but it is unavailable here for the
circularity reason above.)

## Proof

Fix a threshold \(Y\) and call a block start *small* if \(y_j \le Y\); let
\(\nu\) be the number of small ones. Take \(Y \ge m/\ln(1+1/\Theta)\),
which by (R4) with \(\varepsilon_j < 1/x\) for every \(j\) exceeds the
cycle minimum, so \(\nu \ge 1\) and in particular block 1 is small.

*The cap on the minimum.* Splitting the (R4) sum at \(Y\),
\(\nu/x + (m-\nu)/Y > \ln(1+1/\Theta)\), hence

> \(x < \nu \,/\, ( \ln(1+1/\Theta) - (m-\nu)/Y )\) whenever the
> denominator is positive.

*The climb.* Iterating (R2) from a start \(w\) gives, for a run of \(n\)
consecutive blocks with no small block after the first and per-step
slack budget \(\varepsilon\) (any \(\varepsilon \ge 2^{-72}\) is valid
per (R2)),

> \(\Sigma\) of the run's \(W\)'s \(\le \mathrm{cap}_\varepsilon(w, n)
> := w\,G_n - (1-\varepsilon)(G_n - n)/(\delta-1)\),
> \(\quad G_n = (\delta^n - 1)/(\delta-1)\)

— the slack is not absorbable: already at \(n = 2\) the slack-free
display undercounts the stated recursion's yield by exactly
\(\varepsilon\). The evidence runs \(\varepsilon = 2^{-70}\).
The \(\nu\) small blocks cut the cycle into exactly \(\nu\) such runs; the
run containing the minimum starts at \(W_1 = \log_2(x+1)\), the others at
\(\le \log_2(Y+1)\). By (R1) and (R3),
\(K \le \Sigma_j W_j \le \Sigma_{\text{runs}} \mathrm{cap}_\varepsilon(start_r,
len_r)\).

*Evaluation.* At \(m = 91\) and \(Y = 2^{84} - 1\) every
\(\nu \in [1, 91]\) violates the last display: \(\nu = 1 \to 0.9474\,K\),
\(\nu = 2 \to 0.6868\,K\), \(\nu = 3 \to 0.4333\,K\), and decreasing
thereafter. The same threshold excludes every \(m \le 91\). At \(m = 92\),
\(\nu \in \{1, 2\}\) survive (at \(1.5016\,K\) and \(1.0886\,K\)), so 92
is exactly where the argument stops. \(\square\)

\(G_n\) is precisely the \(S(n) = (\delta^n - 1)/(\delta - 1)\) of
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]]/Hercher. **This is the
published counting machinery, localized to one cell — not a new
instrument.** The contribution is the hypothesis list and the cell-local
evaluation.

## Saturation — the same instrument cannot reach m ≥ 93

Standing: candidate proof (the floor leg) plus measurement. The family's
inequality is \(K \le \mathrm{cap}_\varepsilon(W_1, m)\), and by (R0)
every admissible \(W_1 \ge \log_2(t_0+1) = 73.2504\); but already the
slack-free \(\mathrm{cap}_0\) — a lower bound on every
\(\mathrm{cap}_\varepsilon\), so evaluating it here is conservative —
gives \(\mathrm{cap}_0(92, 73.2504)/K = 1.49997 > 1\), so \(m = 92\) is
never excluded, whatever cap on the minimum is supplied — excluding it
would need \(W_1 \le 49.4044\) bits (\(x \le 7.45\times10^{14}\)), 23.85
bits below the forced floor (24.46 bits below the window top
\(\log_2(X^*+1) = 73.8676\)). Conversely \(\mathrm{cap}_0(91, 73.2504)/K =
0.9464 < 1\) — a best-case capacity comparison at the floor (the cap is
increasing in \(W_1\), so this row alone excludes nothing; the \(m \le 91\)
exclusion is the full \(\nu\)-split scan above): the family's output is
pinned at exactly \(m \ge 92\). The
consequences for the corner door are recorded on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|the
corner_window door]].

## Sign-site and twin

The \(+1\) enters at \(k_j = v_2(y_j+1)\) (the run law) and at
\(\Delta > 0\) (which makes \(\Theta\), the floor, and the (R4) product
\(> 1\)). The \((3n-1)\) twin at \((A,K) = (11,7)\),
\(\Delta = 2^{11} - 3^7 = -139 < 0\), carrying 17's realized seven-cycle,
satisfies the **mirrored** identities instead: run law \(v_2(x-1)\),
recursion \(3^{k_j} z_j - 2^{e_j} + 1 = 2^{e_j+k_{j+1}} z_{j+1}\), and
product \(\Pi_j(1 - \varepsilon_j) = 2^A/3^K < 1\) — verified exactly in
rationals (\(= 2048/2187\) on the 17-cycle). Verbatim sign-blind transport
of the climb count is therefore pre-killed: with \(\Delta < 0\) the
product sits below 1 and no lower bound on \(\Sigma 1/y_j\) of the (R4)
shape exists.

## Fence check against L118

[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]'s joint local system
\(J(w)\) contains (R1) and (R2) verbatim (the run conditions and the gap
coordinates with descent exactness) and proves them jointly blind — but
explicitly **"with no cyclic closure"**. (R4) is a whole-cycle statement,
and it is used here together with the size window, so the argument is
precisely of the shape L118(C) permits: "any profile constraint must
consume the closure congruence together with the size window." The fence
is passed, not evaded.

## Evidence

```sh
python3 evidence/main.py
```

Prints `RESULT PASS`, exit 0. Deterministic, stdlib only. What it checks:

- (R2) exactly on 3,000 seeded random orbit segments; the mirrored twin
  recursion and both product identities exactly in rationals (trivial
  cycle \(4/3\), twin \(2048/2187\));
- the cell constants: \((K,A) = (q_{43},p_{43})\) by continued-fraction
  expansion, \(t_0 = \lfloor\Theta\rfloor = 11235001691093021257301\),
  \(\log_2(\Theta - F) < -10^{19}\) (the (R0) floor chain), fractional
  part of \(\Theta\);
- the scan at \(Y = 2^{84}-1\) with per-step slack \(2^{-70}\): every
  \(m \in [1, 91]\) excluded, \(m = 92\) and \(93\) not excluded, by
  **two independent allocation computations** — the closed-form
  one-long-run bound and an exact dynamic program over all compositions
  of \(m\) into \(\nu\) run lengths — required to agree and to yield the
  same verdicts (the DP validates the convexity shortcut wholesale);
- the saturation table: \(\mathrm{cap}(92, \log_2(t_0+1))/K = 1.499970\),
  \(\mathrm{cap}(91, \cdot)/K = 0.946375\), the \(m \ge 93\) threshold
  \(49.4044\) bits, and robustness of both verdicts down to the weaker
  self-contained floor \((\Theta-1)/2\).

## Honesty

The conclusion is **already published** (Hercher 2023, \(m \le 91\);
Simons–de Weger 2005 for smaller \(m\)) and already in-tree at
L119/L4, tier 0 — L4's row states \(m \ge 92\) outright, "unconditional at
the published floor". Nothing here beats the frontier. What it does is
drop the published floor and the two literature legs at the one cell the
corner map needs, and it is offered on exactly that ground.
