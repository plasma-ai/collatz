---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/evidence
title: "Exact reset-return evidence"
desc: "Replay original words, complete futures, modular completion certificates and local obstruction controls."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# Exact reset-return evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/evidence/main.py|main.py]]: ...

***

This owner checks the finite inputs and arithmetic for L4632-L4639 and the accompanying full-depth comparisons. All mathematical standing is author standing. Infinite statements use the proofs on their claim pages; the finite checks are not a substitute.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/evidence/main.py
```

The full computation takes a few minutes, depending on the machine. It has no reduced mode. It uses the repository environment, exact Python integers and `fractions.Fraction`, and the shared `Checker` and `evidence_parser`. The same check remains active under `python -O`. Optional logarithmic sizes in its output are displays only; the negative-window inequality and every claimed bound are checked exactly. A failed obligation or exhausted trajectory/cutoff ceiling exits nonzero.

## Required inputs and checked clauses

- `assets/words.json` owns the exact input/output words and two accepted ordinary source pairs. Their full values, padding, endpoint depths and complete trajectory lengths are rechecked. The asset names the source of each word.
- The retained L4620 periodic pair is used by the formal-ratio test. Its path is `wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/assets/periodic_words.json`; it is read from the ordinary clone.
- The full-depth sweep covers every $H=3,\ldots,2048$ in $2^H-5$, using a proved finite cutoff. Six fixed original pairs are replayed through their complete convergent futures, including all later bursts and the earlier orbit's continuation on its terminal cycle.
- The local reset checks use exponents $1,2,5,12,22,40,80$ and six power-of-two specializations. The bounded binary search visits every output word through length 18 and proves only its stated finite exclusion. Actual mixed intervals retain the same four nested originals.
- The canonical test covers 72 specified finite tails through length 128, both exponent parities, and direct rational replay at small lengths. The 257 reset-tax cases are finite tests of the stronger coefficient $7/32$; the universal tax is open.
- The positive charge check covers all 9003 positive-pole runs in its five named original fixtures, using exact telescoping. The run count detects incomplete coverage and is not a measure of proof strength.
- The new return check retains the entire original source equality and terminal guard, the least whole-prefix paddings 72 and 96, both complete futures, and the unchanged fixture that lacks the zero guard. It checks the signed and quinary coefficient errors.
- Symbolic input/output completions use exact modular exponent certificates. Seven common-U parameters and eight small-residual parameters check full original binary and odd-prime guards, including the acquisition denominator $2^{37}$. Powers with enormous exponents are represented by their exact formulas; no companion convergence is assumed for the parametric counterfamily.
- The all-parameter height barrier's constants and root-6 count are checked separately through $h=1024$. This finite check accompanies, and does not replace, its all-parameter proof.

The small arithmetic helpers live under `util/`. `output/` contains disposable regenerated transcripts and results. No cached output is an evidence premise, and no private path is read. The final exit status is `Checker.finish()`; all substantive checks survive optimization.
