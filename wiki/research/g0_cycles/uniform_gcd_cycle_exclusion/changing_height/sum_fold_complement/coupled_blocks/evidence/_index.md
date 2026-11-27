---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence
desc: "Exact arithmetic for the normal-one theorem, corrected arc bound, sum-grid family, and full-conductor surgery controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:03:18Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence/main.py|main.py]]: ...

***

This is the shared author evidence for
[[theory/g0_cycles/L2008_constant_height_normal_one_exclusion/_index|L2008's integer-seed theorem]],
[[theory/g0_cycles/L2009_unrestricted_signed_arc_bound/_index|L2009's signed counterexample]],
[[theory/g0_cycles/L2010_positive_arc_bound/_index|L2010's repaired arc bound]],
[[theory/g0_cycles/L2011_sum_grid_block_obstruction/_index|L2011's sum-grid obstruction]],
[[theory/g0_cycles/L2012_closed_twisted_loop_surgery/_index|L2012's surgery identities]]
and
[[theory/g0_cycles/L2013_nested_exchange_conductor_bound/_index|L2013's nested-coupling bound]].
The analytic proofs are on the claim pages; finite tests alone do not
establish their infinite conclusions or solve the residual target.

From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence/main.py
~~~

The default runs every section. Use the same command with Python's
-O option to confirm that no check depends on stripped assertions.
The implementation uses explicit shared-Checker obligations and exits
nonzero on any failed obligation. It uses only Python integers,
exact rational arithmetic, the repository package and the existing
source constructor at
[the parent evidence owner's exact_tools.py](../../evidence/util/exact_tools.py).
No private paths, external data or expanded huge source integers are
needed. Allow a few minutes on one CPU. It writes no output files.

An optional --section selects a named part and is reduced coverage;
only the default includes all certificates needed for every listed
claim. No cached success output is an input.

| Section | Exact inputs and coverage | Limitation |
| --- | --- | --- |
| controls | The three- and nine-letter signed collisions; every phase of the denominator-eleven exchange; seven comparison cycles | The surgery controls use nonunit forcing and are not residual witnesses |
| normal_returns | All one-prefix crossing returns for $3\le H\le256$; the forcing-59 full source; a direct seed probe through $H=18$; every single-normal-two pair for $3\le H\le128$, $3\le n<3H$, $1\le m<\min(H,n)$ | The 13 single-two returns are a finite repair test only |
| arcs | 15712 mechanical rotations and 220 examples with at least three exceptional positions; exact logarithm intervals and both gcd guards of the height-37 tuple | Does not assume signed injectivity under joint changes |
| sum_grid | 320835 repeated-block grid inequalities on the declared small-word domain; exact binomial bounds for profiles 731 and 74; primitive-period lower bound; clustered profile control | No theorem bounds profiles of all residual sources |
| surgery | 511 middle-word exchanges from the two common-fixed-point loops; 896 single-loop deletions; accepted full integral descent with middle $PPPQPQQQQP$; nesting depths one through seven | Counts are finite tests, not universal existence or distribution assertions |
| residue_returns | The explicit sum-residue cut failure and exact height-37 prime orders, including both possible nontrivial sum denominators | No proper augmented-state return is supplied |
| finite_primes | Five retained coupled exception triples at 17, 97, 113, 577 and 593; compressed mechanical products checked against every direct word of length below 30 | Finite-prime passes never replace the full conductor |

The grid test uses $4\le t\le15$, $1\le r<\min(t,5)$,
$\gcd(t,r)=1$, every choice of $r$ reversal sites, normal letters
one and reversal letters four, with two extras at the first reversal.
It checks common forward blocks of lengths one through four.
The large applications use exact counting and the stated analytic
reduction, not this small-word sample.

The accepted paired descent is checked against its complete ordinary
source, primitive period, nonrotation and both maxima. Its minimum
forcing and the actual residual sum modulus 101 are pinned explicitly.
The finite affine-group search is merely a way to recover that accepted
word; the complete inverse-phase verification is the warrant.

The clustered height-37 rational control puts all reversals first and
all 37 extras at the last reversal. It has the same totals and gcd
guards, profile exceeding $2^{300}$, and positive rational inverse
phases. Its twisted affine translation is 14 modulo 17, so it fails
the necessary difference condition. It refutes a profile bound from
positivity and parameter guards alone, not a profile bound for actual
integral residual sources.
