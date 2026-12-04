---
name: research/models_computation/weak_proper_interpretations/necklace_checks/evidence
desc: "Replay finite matrix semigroups, all odd moduli through exponent nineteen, optimal exponent-thirty-one witnesses, and literal carry controls."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:30:11Z
---

# research/models_computation/weak_proper_interpretations/necklace_checks/evidence

[[research/models_computation/weak_proper_interpretations/necklace_checks/_index|..]]

[[research/models_computation/weak_proper_interpretations/necklace_checks/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/necklace_checks/evidence/main.py
```

The exact driver enumerates the twelve- and twenty-one-element
semigroups, checks their full matrix algebras and spectral radii,
and tests the antidiagonal and actual-prefix controls. Four rational
damping repairs are rejected by exact characteristic polynomials
and suffix observability, from `assets/scaled_resets.json`. It recomputes
every <2,3>-orbit for odd p from 3 through 19 and its minimum
maximum discrepancy over cyclic blocks of lengths one, two and
three. The stored score is this discrepancy multiplied by 8p.
The data in `assets/cyclic_blocks.json` retain each finite optimum
and an attaining word. At p=31 the driver instead certifies three
coset representatives attaining the universal lower bound 7/248;
it does not enumerate two billion words. It proves primality and
the subgroup order by exact arithmetic.

The companion-state rank calculation covers m<=256 at a=1/2,
s=c0=0. The negative-integer identities are checked on the bounded
3x-1 cycles beginning at 5 and 17. Thirty literal finite climbs
test the leading-prefix interval construction. Runtime is typically
tens of seconds. No asymptotic normality, general matrix classification,
or divergent native orbit is inferred from this coverage.
