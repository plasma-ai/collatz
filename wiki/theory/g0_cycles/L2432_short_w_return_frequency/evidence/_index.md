---
name: theory/g0_cycles/L2432_short_w_return_frequency/evidence
desc: "Exact weighted renewal and cyclic-window checks, four period reductions, a short continued fraction, and all remaining periods."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:33:08Z
---

# theory/g0_cycles/L2432_short_w_return_frequency/evidence

[[theory/g0_cycles/L2432_short_w_return_frequency/_index|..]]

[[theory/g0_cycles/L2432_short_w_return_frequency/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2432_short_w_return_frequency/evidence/main.py
```

The full computation uses exact integers and fractions and the shared
Checker. It checks the renewal identity against direct binary-word counts,
the cyclic incidence count including windows longer than their period,
the pressure and boundary constants, and the base and propagation
inequalities in each infinite range. It certifies the short continued
fraction through denominator 53715833 and checks every 2048<=K<32768,
including unreduced exponent totals. It retains the sign, multiplier,
nesting and alias controls.

The written proof supplies the universal induction, the selected-window
argument and ordinary spacing. The K<2048 case consumes L2431. The
large certificate of L2920 and the minimum bound of L2921 are held
premises, not computations rerun by this entry point. Passing the
evidence does not constitute independent verification.
