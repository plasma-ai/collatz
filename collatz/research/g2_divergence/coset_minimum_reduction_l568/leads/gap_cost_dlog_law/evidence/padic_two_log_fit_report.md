---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/gap_cost_dlog_law/evidence/padic_two_log_fit_report
title: Certified p-adic two-log fit
desc: |
  The fit driver run report: certified Bugeaud-Laurent caps at the
  64-bit million-depth maximum and the deep witness, from exact
  rational log enclosures only.
tags: []
sources: []
created: 2026-07-30T05:25:41Z
updated: 2026-07-30T05:25:41Z
---
# Certified p-adic two-log fit

***

## Result

The integer-exact rerun agrees with the tracked 64-bit census through
`d=1000000` (global maximum and every dyadic-bin
maximum) and with the tracked deep witness at `d=5`.

For a zero run from bits `j` through `j+r-1`, let `m` be the low `j`-bit
prefix of `3^(-d)` in `Z_2`.  Then

    v_2(3^d m - 1) = j+r.

If `m` is not a power of 3, Bugeaud--Laurent (1996), Theorem 3 applies
to `alpha_1=3`, `alpha_2=1/m`, `b_1=d`, `b_2=1`.  At `p=2` over `Q`,
`D=f=g=1`, and with `A_1=3`, `A_2=m` its explicit bound is

    v_2(3^d m-1) <= 48/(log 2)^4 *
      max(log b' + log log 2 + 0.4, 10 log 2, 10)^2 *
      log 3 * log m,
    b' = d/log m + 1/log 3.

Every logarithm used below was enclosed by exact rational atanh-series
bounds; the printed caps are floors of rational upper enclosures.
Power-of-3 prefixes are handled separately by exact LTE.

## Named events

* 64-bit global maximum: `d=308414`, zero bits
  `[9, 34]`, run `26`, exact total
  valuation `35`.  Published cap:
  `152935`; hence its run cap at this
  offset is `152926`.
* Deep coefficient-2 counterexample: `d=5`, zero bits
  `[74, 80]`, run `7`, prefix
  `m=9950006745799417075771`, exact total valuation
  `81`.  Published cap:
  `1157122`; first total valuation excluded
  by the fitted theorem is
  `1157123`.

## Verdict

The published theorem is valid here but quantitatively inert at the
recorded scales.  More importantly, its right side contains `log m`,
which is of order the offset `j`; after subtracting `j` it permits a run
linear in `j`.  It therefore supplies an explicit per-prefix cap, not an
offset-uniform polylogarithmic cap in `d`.  A useful bridge needs extra
arithmetic controlling the moving prefix height; merely importing the
two-log theorem does not sharpen the lead's failed coefficient-2 law.

The sign-site is the `-1` in `3^d m-1`, equivalently the `-1` of the
anchor hop's `2^g-1` carry.  The theorem itself is sign-blind; the
Collatz orientation enters only when this congruence is identified with
the positive carry.
