---
name: theory/g0_cycles/L10318_three_ascent_residue_cost
desc: Open lower bound on the least positive source cofactor for three ascent runs separated by single descents.
tags: []
sources: []
id: L10318
statement: |
  For all positive integers a,b,c and integers e,f>=2 with b+c>2a,
  set M=2^(b+c+e+f) and
  C=3^(b+1)*(2^(e-1)-1)+(2^(f-1)-1)*2^(b+e).
  Let v0 be the least positive residue of -C*3^(-(a+b+2)) modulo M.
  Then v0^2 >= (3/2)^(b+c-2a).
status: open
depends_on: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10318_three_ascent_residue_cost

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open, with no verification tier. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/source_cost|exact source-cost derivation]]
proves that $2^{a+1}v_0-1$ is the least ordinary source of the word
$1^a,e,1^b,f,1^c$. The asserted residue lower bound would give final
gain below $n^2$ for that whole family. The derivation does not prove
the asserted bound.

The case $b+c\le2a$ is already bounded directly. Every tested instance
with $1\le a,b,c\le64$, $2\le e,f\le6$ satisfies the statement where
its hypotheses hold. No inference to untested parameters is made.
This is not graded as a keystone or asserted equivalent to the cycle target.

[[theory/g0_cycles/L10320_three_ascent_occupancy_region/_index|L10320 proves an explicit occupancy region]];
[[theory/g0_cycles/L10321_abc_three_ascent_cost/_index|L10321 gives only a cofinite implication under abc]].
The full claim stays open. Neither statement supplies a reverse reduction
or proves that unconditional approaches require abc.

The [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|residue-energy reduction]]
is equivalent to testing one terminal valuation on the canonical base
source: put $B=2^{b+e+f}$, $P=3^{a+b+2}$,
$r=[-C/P]_B$, $W=(Pr+C)/B$, and $\ell=\nu_2(W)$.
The remaining assertion is
$3^{b+\ell-2a}\le2^{b+\ell-2a}r^2$ whenever
$\ell\ge1$ and $b+\ell>2a$. A possible failure may be restricted
to $r<B/16$ and $3\nmid r$.

The [[theory/g0_cycles/L10329_three_ascent_counterexample_cone/_index|necessary counterexample cone]]
and its [[theory/g0_cycles/L10330_three_ascent_first_run_slice/_index|complete check for $a\le32$]]
settle that first-run slice for all later lengths and descent exponents.
The unbounded first-run parameter remains open. The stronger
[[theory/g0_cycles/L10335_initial_three_ascent_energy/_index|initial-energy estimate]]
is sufficient but is not needed by the equivalent valuation formulation.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/_index|finite evidence]]
checks all 6,553,600 cylinders in that box, with explicit maxima and
selected direct trajectory replays. From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|residue-energy evidence]]
recomputes the complete cone slice, the canonical valuation tests and
the exact failed repairs, with their separate finite scopes.

## Roadmap

Prove or refute the equivalent small-residue valuation bound. Even a proof would leave
multiple descent steps between ascents and unbounded ascent-run counts
outside its scope. The original-source and cycle-only suppliers remain
open in the [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|whole sketch]].
