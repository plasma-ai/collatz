---
name: research/models_computation/guarded_mod8_termination/evidence
desc: "Exact arithmetic, labelled block data, calibration witnesses and cyclic controls."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-11-25T19:20:25Z
---

# research/models_computation/guarded_mod8_termination/evidence

[[research/models_computation/guarded_mod8_termination/_index|..]]

[[research/models_computation/guarded_mod8_termination/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py` from the
repository root. The default check runs all finite obligations, using exact
integer and rational arithmetic. It needs the repository Python environment
and no solver or Lean build. Expected runtime is under 30 seconds.

The check replays seven calibration systems both unlabelled and modulo 16,
including their terminating remainders; exhausts 1,296 arithmetic gate
assignments; checks the cyclic controls and exact two-rule exit rank;
checks guarded inverse and 110 arithmetic; rebuilds all 64 label rows and
50 expanding pairs; and checks rational bands and window bounds. It also checks the natural-value
diagnostics: the exact zero-run formula on 2,047 words, a matched positive
integer segment, the mod-3 conditioned-law example, and all 96 carry-forcing
patterns. A separate direct-product comparison tests the marker/detour
partition on 15 middle words for each of two fixtures with killed,
transient, group and reset components. It writes
only to ignored `output/`. `--quick` has the same finite coverage because
all checks are small. Failures remain active under optimized Python.

`assets/calibration.json` holds explicit arctic and natural matrix
witnesses for the calibration variants in YAH Theorems 4.9 and 4.10 and
the specified Conjecture 4.14 variants. `assets/live_labels.json` holds
the complete labelled construction table. These are inputs, not cached
success records; the entry point recomputes and checks their properties.

The matrix witnesses originated in finite certificate searches and are
verified directly without replaying discovery. This evidence makes no
SAT/UNSAT claim about T7. In particular it contains no substitute for a
DRAT certificate. It also does not independently verify the asymptotic
arctic, natural-growth or natural-comparison proofs; their mathematical arguments are retained
with their claims.

## Lexicographic and heavy-window inputs

`assets/lexicographic_models.json` holds four explicit five-coefficient
triangular affine assignments. Two weakly orient the full labelled T7
with selected forced-hit D copies strict. Two weakly orient its B-free
remainder with every live D copy strict. The records specify the exact
system, direction and strict indices; the checker reconstructs the
rules, validates every symbol and coefficient, and checks all rule
maps using unbounded integer arithmetic. These satisfiable witnesses
were obtained by finite search; neither an UNSAT result nor an earlier
stage deleting B is inferred from them.

`assets/heavy_windows.json` retains two positive endpoint pairs, two
periodic U/W block words with prescribed digits, and the seed and domain
of the finite sample diagnostic. The pairs test a lookahead upper-value
drop and its repair by a longer common suffix. Every parity, mask,
upper inequality, forced interior window and displayed value is replayed.
The periodic examples are checked directly from their block words and
rational carry states, without repeating discovery. The carry bound is
also exhausted for j=2,...,8, q=1,...,4, odd A<128 and four signed offsets.
The six finite sample sizes are diagnostics of exact arithmetic, not
probability estimates or evidence for universal assertions.

The same entry point checks the 13-vertex residue graph modulo 768,
incidence of every live D rule, the weighted-zero-run example, the
two-block valuation identities, and the elementary polynomial and
rational-detour diagnostics. The new infinite conclusions are supported
by the written proofs of L1208, L1209 and L1210 at author standing.

## Accepted support and carry-chain inputs

`assets/two_segment_chain.json` contains all integers and window parameters
of a two-segment W^4 witness. Its verifier reconstructs the affine maps,
replays all 88 shortcut steps and E4 guards, checks the common suffix and
both windows, and evaluates the full six-state natural matrices. It also
compares the exact six-state formula on every positive numeral below 8192.
Discovery is not needed to replay this witness.

`assets/support_chain_inputs.json` retains finite carry-loop construction
parameters, repetition counts, steering bases and coefficients, and exact
rational preimages. The six-state and nine-state chains use L=1,2,3,4;
the modulo-three span tests use L=1,2,3,4,8,12,20. The five rational
preimages have target words 0, 1, 010, 0011 and 0010011, exponent a=8,
and killing word 01001101. Their denominators are 6561, 6561, 45927,
32805 and 833247. These are mathematical witnesses and construction
inputs, not independent verification records.

The entry point freshly rebuilds the construction, checks its obligations,
and compares the resulting exact parameters with these inputs. It replays
every guard, unit condition and required endpoint zero residue. It uses
full natural matrices for the chains with L<=3 and the derived exact run
formula for L=4. The cyclic span calculation checks full rank explicitly;
no universal bound on the largest steering input is inferred from the
finite data. The periodic checks reconstruct the rational digits and
the simultaneous carry loop, including the all-one boundary case.

`util/support_check.py` computes every principal two-sided ideal of two
small Boolean support monoids and their flagged extensions, their SCCs,
and the accepted-heavy corner table. It distinguishes the five-state
example with an unbounded surviving SCC from the six-state example with
bounded survivors and a killed middle SCC. The sizes are respectively
(10,4,196,4,2) and (6,2,168,32,2) for the ordinary monoid, its minimal
ideal, the flagged monoid, its minimal ideal and the local group.

The support and carry helpers use optimization-safe checks through `tools.Checker`;
generated products stay in ignored `output/`. The shared entry point
passes with ordinary and optimized Python. The infinite conclusions in
L1211--L1213 are supported by their written author proofs, not by
extrapolation from these finite examples. The general eventual-support
condition for noncommuting automata remains open.


## Arithmetic support and polynomial configurations

The full `main.py` also runs the following optimization-safe legs. They
use Python integers, rational arithmetic, exact modular powers and
deterministic source generators; all products are written to ignored
`output/`. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
The complete suite is expected to take under three minutes and under
1 GiB resident memory; `--quick` has the same finite coverage.

- `support_fibers.py` checks the nine-state value-modulo-3 matrices for
  n<20000, the literal and unit-relevant counterexamples, the exact carry
  interval, the two adjacent fixed carries, and all unit centers modulo
  3,9,27.
- `top_zero_suffix.py` reads `assets/rational_wall_input.json`: the exact
  source and block indices for six strict leading-zero increases with
  J=13. It verifies each selected full block and the affine identity for
  all intervening blocks. No floating-point search is needed for replay.
- `balanced_digit_counts.py` rebuilds the 545746-step carry cycle, its
  balance and two-bit counts, and three eight-segment positive chains.
- `s3_free_chains.py` reconstructs twenty-four finite heavy examples at
  L=8,10,12. `s3_heavy_chains.py` checks nine fixed-carry examples at
  L=4,6,8 and the actual upper-buffer fibers. Both compare their exact
  source to `assets/s3_chain_inputs.json`, retained from the deterministic
  carry construction, and replay every individual shortcut step.
- `subsequence_chains.py` checks all 2047 binary words of length at most
  10 against every subsequence of length at most 4, and three actual
  eight-segment chains at R=20000,F=42RL. Byte counting is compared with
  direct word counting. The parameter choice R=6000,F=224RL fails the
  stronger all-segments sample requirement, as recorded in L1215; the
  asymptotic theorem specifies sufficiently large R, not that value.
- `rational_tail_certificates.py` checks exact representation identities,
  complete trial-division primality and multiplicative-order certificates
  at K=6,10,11, the adverse length-16 pattern, both positive control
  cycles and the actual unit-mask phase shift. It proves the finite
  order statements without enumerating billion-digit periods. The
  all-pattern length bounds use a proved frequency enclosure, not an
  enumeration of every pattern of length at most 31.
- `s3_block_configurations.py` rebuilds the complete joint period and
  its twelve letter frequencies, compares full 9-by-9 matrix products
  on all 511 words through length 8, and checks the one-crossing chain
  at L=2,R=272873,F=42RL. The large finite source is specified exactly
  by these integer parameters and Python's fixed seed 0 generator in
  the retained code. Its actual endpoints and counts are rebuilt and
  tested; no saved success output is an input.

These checks cover finite arithmetic identities and witnesses. The
universal chain existence, Fourier estimate, configuration comparison
and finite-upper obstructions are author proofs on the linked claim
pages. No independent review, Lean result, SAT search or UNSAT
certificate is supplied by this entry point.

## Wall denominators and their orders

`util/wall_orders.py`, run by `main.py` and runnable alone from the
repository root with `uv run --no-sync python` and its path, recomputes the
table that
[[research/models_computation/guarded_mod8_termination/configuration_frontier|the
configuration frontier's wall-supply paragraph]] quotes. It takes a few
seconds, under 1 GiB of memory, and needs numpy.

`assets/wall_orders.json` lists, for each expanding word (110)^A 10,
(110)^A 1010 and (110)^A 0 with A<=34, the reduced denominator q of its
rational center, the factorization of q and the order P of 2 modulo q. It
also holds the factorization of p-1 for every prime p dividing some q, and a
Pocklington certificate for every prime of the witness above 10^10: a base a
and a fully factored part F of n-1 with F^2>n. The factorizations and
certificates were found with sympy's factorint when the table was made; they
are witnesses, and the leg factors nothing.

The leg recomputes each q from its word in two ways and checks that the word
is cyclically 111-free. It proves all 285 primes of the witness, 225 by trial
division below 10^10 and 60 by their certificates, whose own primes are
proved the same way, so every factorization is complete. It then certifies
each of the 91 orders: P divides the Carmichael exponent of q, 2^P=1 modulo
q, and 2^(P/l) is not 1 for each prime l of P. Below 10^7 the orders are also
found by repeated doubling. It prints k, m, the growth allowance
k log2(3)/m, q, P, log P / log q and L1235's ratio P/[sqrt(q)A(q)(1+log q)]
for each row, and pins the counts the page quotes: 91 walls, 76 distinct q,
12 of them prime and 64 composite, 69 above 10^6.

At each composite q it counts the characters modulo q that are trivial on
<2> by conductor, by Moebius inversion of phi(f)/ord_f(2) over the divisors f
of q, and prints the conductor bound 2+2 max 2^omega(q/f) sqrt(f) log f over
the conductors f>1. At the five composite q below 10^7 it recomputes every
conductor from its definition, with exact discrete logarithms. At the nine q
below 10^7 it computes the exact largest discrepancy of a coset of <2> over
all runs of consecutive integers in [0,q), with integer arithmetic, and checks
it against the conductor bound and L1235's bound. Named rows are pinned (the
K=5, K=6 and K=7 walls, (110)^7 1010 and (110)^25 0), with the conductors at
q=5960299 and its conductor bound below 506, the count of 12 composite q with
no such character of conductor q, and three exact discrepancies.

Logarithms, square roots, the ratios and the comparisons with the two bounds
are floating point; the primality, order, conductor and discrepancy
statements are exact. The conductor bound is the research page's own
observation, not independently reviewed. The table covers three families and
finitely many walls; it is no evidence for an unbounded supply.
