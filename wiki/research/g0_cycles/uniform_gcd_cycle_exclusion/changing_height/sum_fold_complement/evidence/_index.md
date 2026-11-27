---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence
desc: "Exact source, height, phase-bound and graph checks, with a separate bounded-arithmetic census and explicit limits on each computational conclusion."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:35:09Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/census/_index|census/]]: Manual complete census with bounded 128-bit graph arithmetic and an arbitrary-precision height-31 cycle check.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/main.py|main.py]]: ...

***

This evidence supports
[[theory/g0_cycles/L2005_constant_height_normalized_return_ring/_index|L2005's normalization]],
[[theory/g0_cycles/L2006_constant_height_fiber_order/_index|L2006's literal height criterion]],
[[theory/g0_cycles/L2003_constant_height_phase_bounds/_index|L2003's exact run sharing]],
[[theory/g0_cycles/L2004_constant_height_seventeen_reversal_exclusion/_index|L2004's exact finite exhaustion]],
[[theory/g0_cycles/L2000_constant_height_single_reversal_exclusion/_index|L2000's finite single-reversal cases]],
[[theory/g0_cycles/L2007_reduced_twisted_graph_height_exclusion/_index|L2007's complete reduced graphs]],
and the scoped failures in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/controls|rational and general-forcing controls]].
The separate census supports
[[theory/g0_cycles/L2001_constant_height_residual_census/_index|L2001's finite-height exclusion]]
and [[theory/g0_cycles/L2002_height_31_walk_classification/_index|L2002's height-31 classification]].
All are author checks, not independent verification or formal proofs.

## Commands and arithmetic

Run the following from the repository root in the configured Python
environment. The first command takes a few minutes and stays below 4 GiB;
the census requires a C compiler with signed `__int128`, takes several
minutes, and uses less than 2 GiB. Both commands run sequentially internally.

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/main.py
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/census/main.py
```

The ordinary entry point uses Python integers and `fractions.Fraction`.
There are no floating-point decision filters. Every former assertion is
an explicit failure branch, so optimized Python retains all obligations.
The `Checker` verdict propagates to the process exit. Exceptions also exit
nonzero. No cached success, data hash, private path, downloaded file, or
precompiled binary is an input.

The census is marked `manual` because of its compiler and machine-time
requirements. It compiles `util/checked_graph.c` into a temporary directory
under ignored `output/`, removes the binary on exit, and validates every
reported edge against the expected mathematical predicates. Its bounded
arithmetic proof is on L2001's proof page. Resource exhaustion is an error.
The final `census/h31_cycle.py` leg uses unbounded Python integers and
checks the complete normal-cycle period and exponent total.

The ordinary `--quick` omits the all-period finite scan, long profile
controls, large compressed word and three larger reduced graphs, and says
so. The census's `--quick` checks only heights 21 and 22 and the elementary
height-31 modular arithmetic, omitting the normal-cycle replay. Neither
quick mode proves the omitted clauses. The ordinary entry point also accepts
`--section normalization`, `height`, `bounds`, `graphs`, or `controls`;
the default is every section in full.

## Checked clauses

| Helper | Exact domain and obligation | Logical scope |
| --- | --- | --- |
| `exact_tools.py` | 500 deterministic source words; swap equations, positivity, dyadic depths and denominator constraints | Finite consistency checks of L2005's algebra |
| `return_ring.py` | 3,999 deterministic words, 854 with $G>1$; both ring and inverse identities; forcing-59 control | Finite checks, not the general equivalence proof |
| `height_fiber.py` | 600 denominator-cleared sources; every $0\le h\le H$; exact integrality, inverse phases, primitive periods and maxima | Tests the literal map; these examples have explicit general forcing |
| `certificates.py` | Two rejected small parameter cells; single-reversal cutoff and seven triples; required map controls | Exact bounded arithmetic and explicit controls |
| `single_reversal_words.py` | All 27 words from the seven triples | Exhaustive final finite step of L2000 |
| `certified_r17.py` | All $1\le t<2^{21}$; interval-certified ceilings; two coarse survivors; analytic-tail constants | Completes L2004 with its separately proved tail and L328 premise |
| `bucket_certificates.py`, `reduced_graph.py` | All prime factors and four complete seed-reachable graphs at heights 35, 39, 43 | L2007's uniform-in-period finite-height certificate |
| `tail_parameter.py` | Fixed height-37 arithmetic tuple; exact log and gcd conditions | Refutes parameter-only emptiness, not integer-source exclusion |
| `first_tests.py` | One deletion control; three complete balanced words | Tests general-forcing deletion and profile multiplicity |
| `full_phase_control.py` | Fixed succinct height-37 word; all small mechanical words of length at most 80; five factor tests at 64 exceptional positions | All-phase rational control, explicitly rejected by $M$-integrality |
| `census/main.py` | All seeds and reversal paths at heights 21--34 and 36; exact height-31 arithmetic | L2001 and L2002; no period cutoff |

The ordinary full run has sixteen aggregate checks. Its finite-reversal
scan reports two coarse pairs, $(14936,23673)$ and $(15601,24727)$, and
zero survivors after the exact fine test. The reduced graph counts are
3469, 110242, 4059113 and 1881234, with no reversal edge in any graph.
Expected output is a useful description, not a substitute for rerunning
the checks.

The huge word's $p,q$ and the small scalar tuple are literal exact inputs
in their helpers. They specify mathematical constructions, not source
snapshots or computed-result digests. Every inverse phase of the huge
word is defined by its word formula; materializing its impossible-length
list is neither attempted nor required. The proof of its compressed
word-product identities is given on the controls page.

## Remaining limits

The entry points do not prove the general algebraic reductions, L328's
published source premise, or the unbounded-reversal target. Passing the
phase controls means exactly the stated rational inequalities; the large
word fails $M$-divisibility. No residual noncoprime $M$-integral witness at
an unexcluded height is supplied. Independent scrutiny of any claimed
cycle-exclusion solution would still be required.
