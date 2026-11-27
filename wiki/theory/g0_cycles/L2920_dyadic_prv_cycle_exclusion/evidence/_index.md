---
name: theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/evidence
desc: "Complete exact continued-fraction remainder, full tile-automaton tests, small-minimum descent and signed or rational controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:19:26Z
---

# theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/evidence

[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|..]]

[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/evidence/continued_fractions.py|continued_fractions.py]]: ...

[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/evidence/grammar.py|grammar.py]]: ...

[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/evidence/main.py
```

The complete default run uses Python fractions and `gmpy2` exact integers,
both in the repository environment. It requires less than one GiB and takes
about ten seconds on a typical workstation. There is no reduced-coverage
default, floating-point logarithm, cached table or network dependency.

The grammar checks compare the three-state transfer with an independent
path parser on every binary word through length eight, and with every
cyclic tile decoration of the mechanical skeletons through n=15. They
certify all boundary constants, the short counts 29,56,104, the n>=30
Legendre bridge, and the unimodular period map.

The finite certificate recomputes log2 and log3 at 1048576 binary digits by
the proved binary-split integer formula. It fixes 191335 common
continued-fraction digits, including the successor digit of the last convergent
below K<=(5/2)2^327680. It checks 208 relevant small upper convergents
by their exact logarithmic defect and ordinary context spacing; the least
certified integer defect ratio is 71. The largest partial quotient is
698813, less than 2^32. That bound and the written elementary convergent
inequality exclude all 95456 larger upper candidates. The driver fails if
the logarithm intervals do not fix any required digit or if coverage ends
before the declared denominator cap.

For n<30 it enumerates every admissible integer pair (n,c), obtaining the
ordinary minimum cap 1192, and checks strict descent for every odd input
3 through 1191. The longest first descent uses 51 odd steps. It also
reconstructs the two retained rational P/R/V controls using L2914's public
evidence helpers, and the four ordinary 3x-1 and 5x+1 control cycles.

The optimization-safe complete run passes 580484 checks. The written proof
connects this finite coverage to the infinite tail from L2919 and L2916.
The calculation is author evidence and supplies no independent whole-proof
verification tier or whole-target coverage theorem.
