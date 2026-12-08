---
name: theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/evidence
desc: |
  Verification suite for L13678 checking primitive scaling and Z[1/5] control,
  explicit b_2, b_3, C*, Lambda', L13533(4.1) across L13632, L13583, and
  L13533(d)-(e), smooth induction majorants M_9219 and M_cyc, exact rational
  exponents, L13635 thresholds, and 3x - 1 finite-cycle controls.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/evidence

[[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_index|..]]

[[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/evidence/main.py|main.py]]: Executable verification suite for `L13678`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/evidence/main.py

Exit status 0 means every check passed. Both full and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Primitive scaling and `Z[1/5]` control:** Verifies `m^(-r) <= 1` on integer tuples and exact `5^r` failure on `Z[1/5]`.
2. **Explicit `b_2 = 4*10^9`, `b_3 = 2*10^9`, `C* <= 2^(8*10^9)`, `Lambda' <= 3`:** Verifies Base-2 and Base-3 spectral remainder bounds `< 10^(-8)` across all 273 Base-2 pairs and 11 Base-3 triples.
3. **`L13533(4.1)` regularity inequality:** Verifies LHS `<= e/4` for `L13632` (`8.534e-8`), `L13583` (`8.112e-8`), and all three `L13533(d)-(e)` horizons (`5/3`, `133/100`, `181/100`).
4. **Smooth majorants `M_9219(h)` and `M_cyc(h)`:** Verifies exact Step-3 LHS `<= M_9219(h) < 1` at `h >= 150000` and `M_cyc(h) < 1/2` at `h >= 10^6`, plus exact rational exponents (`10000/9219 > 13/12`, `781/9219 > 1/12`, `609961/92190000 > 1/152`, `omega > 13/25`, `tau < 37/50`, gain over `L980` `> 0.028055`).
5. **`3x - 1` negative controls:** Confirms finite cycles `{5, 7, 10}` and `{17, ...}` obey `L13632(e)`.

**What the run cannot show.** The provisional statements-only import `L13653` has an unreleased proof and is assumed as a premise.
