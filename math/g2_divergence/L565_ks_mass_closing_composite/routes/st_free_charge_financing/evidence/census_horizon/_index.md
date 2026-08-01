---
name: g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/census_horizon
desc: |
  Runnable evidence for the graved-leg section: main.py checks
  the census-horizon findings (the financing horizon below the
  class threshold at seven levels for both count shapes, census
  growth at the first two steps above the threshold plus one
  2*Theta endpoint, the (DECAY) tail margin at L341(v)'s exponent
  via a truncated tail estimate, and exit-cap saturation at four
  levels) with 46 checks, 0 failures, three red controls rejected,
  exit 0 — the fourteen per-level (A) self-validation checks
  compare with floating point, the rest are exact
  integers/Fraction; exit_side_survival.py measures
  the confined-excursion survival rate (sampled, deterministic
  seeds, prints its own scope note).
tags: []
sources: []
created: 2026-07-31T15:45:00Z
updated: 2026-07-31T15:47:06Z
---

# g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/census_horizon

[[g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/_index|..]]

[[g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/census_horizon/exit_side_survival.py|exit_side_survival.py]]: ...

[[g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/census_horizon/main.py|main.py]]: ...

***

Tier 0, author-recorded. Filed rows are cited at their live standing and
never re-proved: L341(i) PIN, L341(ii) WORD RIGIDITY, L341(iii) THEOREM
T3, L341(iv) E-CONFINEMENT, L341(v) the Chernoff branch, L341(vi)
`Theta_eps(j) -> j/1.50658` and `G_eps(j) ~ 12.76(2+eps) log2 j`,
L341's capacity-crossing errata, and L535's D3 weld (non-dipping implies
cheap, which licenses summing only the three cheap `E` values — so every
bound here is the tightest honest form and each negative verdict is a
fortiori).

Re-run: `python3 main.py` (stdlib only; exit 0 iff every check passes —
46 checks, three red controls rejected), and
`python3 exit_side_survival.py` for the rate measurement.

`main.py`: the verdict-bearing aggregate for the census-horizon findings on
L565's non-dipping beyond-threshold class. Standard library only; exit 0 iff
every check passes. **46 checks, 0 failures, three red controls rejected.**
Arithmetic label, corrected: the fourteen per-level (A) self-validation
checks (low edge vs `38.3 floor(log2 j)`, capacity/`j` vs the errata
crossing) decide with floating-point comparisons; the remaining 32 checks
are exact integers and `Fraction`.

Filed rows are cited, never re-proved: L341(i) PIN, L341(ii) WORD RIGIDITY,
L341(iii) THEOREM T3, L341(iv) E-CONFINEMENT, L341(v) the Chernoff branch,
L341(vi) `Theta_eps(j) -> j/1.50658` and `G_eps(j) ~ 12.76(2+eps) log2 j`,
L341's capacity-crossing errata, and L535's D3 weld (non-dipping ⇒ cheap, which
licenses summing only the three cheap `E` values — so every bound here is the
tightest honest form and each negative verdict is a fortiori).

What it certifies, by leg:

- **(A)** For `j` in `{500, 1000, 2000, 5000, 10000, 20000, 40000}`, the exact
  interval `{g : B(g,j) j^p <= 2^j}` has its high edge strictly **below** the
  class's own lower threshold `Theta_eps(j)`, for both `p = 3` (the target
  shape) and `p = 4` (the shape clause (2)(ii) demands of the LOW count). Each
  level also self-validates the instrument against two independently filed
  facts: the interval's low edge against L341(vi)'s `G_eps(j)`, compared as
  `38.3 floor(log2 j)` within 25% (a float comparison, and the floor of the
  logarithm, not the logarithm itself),
  and `capacity(j)/j` against L341's errata crossing `~0.6642` (also a float
  comparison).
- **(B)** `B(.,j)` is strictly increasing at the first two steps above
  `Theta_eps(j)` (measured per-step ratios `4.284 / 4.293 / 4.294` at
  `j = 1000 / 5000 / 20000`), and `B(2 Theta_eps(j)) > B(Theta_eps(j))` at
  the one distant endpoint checked. That is the whole machine coverage:
  strict increase throughout `[Theta_eps, 2 Theta_eps]` is not certified.
- **(C)** With `c = 0.07839` — L341(v)'s own decay exponent — the computed
  tail estimate `T(c,j)` for `sum_{g>Theta} g 2^{-cg}` satisfies
  `T(c,j) j^3 <= 1` at
  `j = 1000, 5000, 20000, 100000` (`T ~ 2^{-38} … 2^{-5183}`). `T_upper` is a
  4000-term floor-exponent sum plus a four-term tail pad with no derived
  remainder bound — a computational estimate, not a certified upper bound.
- **(D)** `E0(Theta_eps(j)) >= j` at `j = 100, 1000, 10000, 100000`, so
  L341(ii)'s exit cap `2^{max(j-E,0)}+1` equals exactly `2` on the whole class;
  the margin is the fixed ratio `log2 3 / 1.50658 = 1.0520...`, checked via
  the rational proxy `79248/75329` (that is, `1.58496/1.50658` — the proxy
  substitutes `1.58496` for `log2 3`; the two are not equal).
- **Red controls** (each must be rejected): the `j^-3` horizon reaching
  `Theta_eps`; `B` nonincreasing at the threshold; `c = 0` (no decay) closing
  the sum.

`E0(g) = floor(g log2 3)` is computed exactly as `(3**g).bit_length() - 1`;
apart from the fourteen (A) self-validation checks noted above, no floating
point decides any verdict. The `g`-interval edges are found by
bisection around the interior minimiser `g ~ j/log2 3`, which is legitimate
because `log2 B(.,j)` is decreasing while `E0(g) < j` and increasing after, so
the financed set is a single interval.

`exit_side_survival.py`: the exit-side rate measurement that prices the route's
replacement leg. Deterministic 64-bit LCG with fixed seeds (no dependence on
`random`'s version); samples odd exits of `B_j` and fits the geometric survival
rate of the confined excursion on the tail of the accessible range, with the
initial transient dropped. Measured per-step cost `0.0532 / 0.0650 / 0.0651`
bits at `j = 60 / 100 / 200`, against L341(v)'s certified `0.07839`. It prints
its own scope note: a **sampled rate measurement**, not an asymptotic and not a
proof; the extrapolation line is a display.

Scope: (A)-(D) are obstructions to *instruments*, not orbit claims. Nothing here
proves clause (iii) false, and nothing here proves L528.
