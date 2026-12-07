---
name: theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/evidence
desc: |
  Exact Python and 133-bit flint.arb checks for L13613: certified values of
  s*, 2 s* - 1, (5/7) s*, and beta_0; strict decrease of g; exact trajectory
  height-to-one-count identity; and combinatorial checks of Step 1-2 trim,
  alignment, and margin bounds.
tags: []
sources: []
created: 2026-12-07T10:30:00Z
updated: 2026-12-07T10:30:00Z
---

# theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/evidence

[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|..]]

[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs exact integer and 133-bit `flint.arb` checks for
[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|L13613]]:

1. **Certified 133-bit `arb` constants and strict monotonicity.** Verifies
   $s^* \in (0.5768506779, 0.5768506780)$,
   $2 s^* - 1 \in (0.1537013559, 0.1537013560)$,
   $\frac{5}{7} s^* \in (0.4120361985, 0.4120361986)$,
   $g(0.32999539)/(1 + 0.32999539) > 1/2 > g(0.32999540)/(1 + 0.32999540)$,
   and strict negativity of $g'(\rho) = \log_2((p_0 - \rho)/(1 - \rho))$ across
   $[0, p_0)$.
2. **Step 0 trajectory height-to-one-count identity and horizon cover.**
   Verifies
   $|\alpha O_{W(x_u)}([s_1, s_2)) - (s_2 - s_1)| \le |\log_2 x_{u+s_2} - \log_2 x_{u+s_1}| + \frac{1 + \ln(L + 1)}{3 \ln 2}$
   across all sub-intervals of real Collatz trajectories ($n \in \{27, 31, 703, 9663\}$),
   and verifies the overlapping-segment horizon cover for $L = 2/(1 + \beta)$.
3. **Step 1–3 combinatorial trim, grid alignment, and `L13588 (a)` margins.**
   Constructs concrete multi-run binary words and verifies $k' \le K + 1$,
   $|V| \le (1 - \beta - 16 \varepsilon) L_i$, fixed non-run bit count
   $\le 40 \varepsilon B_i + 3 + K' r_i$, aligned $1^{r_i}$-block loss
   $\le 40 \varepsilon B_i + 3 + (4 K + 6) r_i$, and the exact margin
   inequalities $4 \varepsilon_h < \varepsilon / (2 K')$ and
   $4 \varepsilon_h < 2 \varepsilon$.

Both `--quick` and full modes run in under one second.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/evidence/main.py
