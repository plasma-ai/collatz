---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence
title: "Exact finite transport evidence"
desc: "Exact paid banks, full-depth audits, original-paid capture refutations and the finite certificate for an unbounded leakage family; no cofinal transport supplier is inferred."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-12-07T09:15:13Z
---

# Exact finite transport evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/main.py|main.py]]: ...

***

From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/main.py
~~~

The default run is the full declared finite check; there is no quick mode.
It uses no downloaded files, floating-point decisions or external
services. `main.py` is the only entry point; `util/` holds exact arithmetic,
parity lifting, guarded slides, zero-buffer enumeration, deletion
searches, fixed-gauge renewal checks and expanding return certificates.
Expected named witnesses are checked directly in `main.py`,
`util/renewal.py` and `util/expansion.py`. The full check
normally takes less than a minute and uses only Python integer and
rational arithmetic with the repository's `tools` package.
All generated detail goes to ignored `output/finite_witnesses.json`, or
to the directory passed with `--outdir`. Cached output is not evidence.

The shared `Checker` records failures and the process exits nonzero on any
failed check or internal invariant. Internal invariants use explicit
exceptions, not bare assertions; optimization does not disable them.

## Coverage and limits

The [finite-test page](../finite_tests.md) specifies the exact ranges,
caps, witnesses and meaning of each result. In particular:

- Complete original-output banks are finite ordinary sets, with parity
  precision exceeding the original source's bit length. No sequence of
  unpaid higher digits is admitted as a paid output.
- Infinite successes in the zero matcher are certified from repeated
  ordinary **values** and the full period of zero displacement. Finite
  slide survival is labelled prefix-only.
- The full-buffer search is compared with direct cycle analysis for all
  $2\le n<80$, all $m<n$ and $0\le R\le3$; longer-slide updates are
  replayed on all 4851 pairs $1\le m<n<100$ for $R=1,2,4$.
- Large-source full buffers at radii two and three, and the dominated
  large-source bank, hit explicit 500000-node caps and are incomplete.
- The pole-return search is complete only within 32 further steps and
  deletion level at most 12. Its witnesses are replayed independently.
- The formal countermodel is checked through stages 40–52. Its infinite
  estimates and failure of ordinary completion come from
  [[theory/g2_divergence/L9386_formal_bounded_level_depth_separation/_proof|the written infinite construction]],
  not extrapolation from this finite test.
- The two renewal word pairs are retained literally in `util/renewal.py`.
  Binary lifting derives each input and output cylinder independently;
  shifted word formulas check the all-cylinder return identity. The
  claimed local insertion bounds require every inserted run to end
  inside the word. An unfinished-run control is rejected.
- The original pair $(129155199,113010799)$ is replayed with the fixed
  input shift three to a repeated joint value-and-level state. This
  checks no original descent before the return, the full insertion
  bound four, convergence, and the absence of the original input in
  the output's whole preperiod and cycle. It is a finite return test,
  not evidence for infinite pole recurrence.
- The local insertion/excess-depth equivalence is tested on complete
  pair cycles for all 11026 pairs $1\le m<n<150$. The distinct finite
  first-failure clocks 50 and 51 for $(703,553)$ are kept explicitly.
- The [gauge-return page](../gauge_returns.md) specifies the complete
  excess-depth and unit-amplitude banks at sources 27, 703, 10087
  and 35655, all $m<n$, through clock 400. These are finite-prefix
  tests; they do not exhaust eventual guards after arbitrary transients.
- Three exact gauge-seven strip recurrences, the paid recurring
  gauge-five control, and the signed-map failure of the unchanged
  positive cone are replayed. The necessary infinite reset conditions
  come from
  [[theory/g2_divergence/L9388_fixed_gauge_return_reset/_proof|the cone proof]],
  not from a sampled cone grid.

The evidence does not prove L528, an ordinary divergent path, a universal
proper-source supplier, a negative drift law, or exclusion of infinite
coefficient families. The native $3x-1$ and $5x+1$ cycles remain explicit
controls. No verification tier is awarded by this computation.

## Expanding returns and ordinary-completion controls

The exact words, paid initial parameters and code are literal
certificates in `util/expansion.py`; no search output or private
scratch file is read. The expansion section checks:

- Independent binary lifting of the two source and output cylinders,
  all-cylinder return identities, coefficient traces, insertion runs
  and every two-block junction for L9390.
- The same 349-bit parameter through nineteen returns, the zero
  extension from precision 350 to 369, the original floor, both
  failed next guards, and the whole pair through its repeated state
  at comparison clock 2238. The complete insertion maximum is twelve.
- All 146 equal-window comparisons in that paid code against actual
  integer parameter differences, as finite checks of L9391's lemma.
  Five specified 128-block codes are lifted and literally replayed;
  their entire initial costs are retained in generated detail.
- Exact rational composition of the periodic code, its reduced
  negative fixed parameter, two literal periods, and its binary tail
  between minus one and zero with the nineteen-bit zero block. The
  infinite periodic-tail argument for L9392 is written in its proof;
  the multiplicative order is not computed.
- The paid code 111 and complete cycle for L9393, including the two
  consecutive growing counters with unchanged valuations. Seven
  CRT instances use $(v_3,\ell)=(13,0),(13,1),(13,4),(13,16),
  (25,0),(61,0),(205,0)$, keeping their different positive initial
  payments and checking all literal branches above the source floor.
- All-wait instances $r=0,1,2,3,8,16,32$, their failed next guards,
  and the failed waiting repair of the original nineteen-return seed.
  Two distinct positive CRT lifts preserve the 369-bit past and
  25 ternary digits but give different next-guard outcomes.
- For L9394, all eight three-bit continuations of each state
  $-6\le j\le6$, $E=k/3^{\max(-j,0)}$, $-100\le k\le100$,
  at $\rho=7/10$: 2613 states. The exact no-mismatch probability
  is at most $7/10$, and that bound is attained. The almost-sure
  drift theorem is proved in text, not inferred from this finite grid.
- The unit-gauge merger, the surviving ternary denominator at
  positive level, and the native cycles of $3x+1$, $3x-1$ and $5x+1$.

The complete evidence has also been run under `python -O`; every
obligation uses the shared Checker or explicit exceptions. An
exhausted ordinary-pair cap is a failure, not a convergence result.

## Paid carries and full-depth endpoints

The retained `util/carry.py` contains the exact inputs for
L9395--L9399 and the finite checks attached to the open GE_bin target
L9400. It reads no private scratch files. Its checks include:

- All 65536 pairs of eight-bit tapes followed by zeros for the
  endpoint and causal insertion comparisons, and sixteen sharp
  controls with allowance one through sixteen.
- Ten thousand eligible originals for the two-strip entry and the
  complementary phase entry; all 499 odd originals from three
  through 999 for the adjacent merger-or-reset.
- The exact fixed-offset merger cylinder on one hundred ordinary
  inputs and the order-reversing adjacent first return at source 111.
- The native carry burst family for $2\le L\le96$ and
  $s=1,3,5$: 13965 literal burst transitions, with every original
  floor and the changing original price retained.
- For $9\le L\le96$, the first 64 segment prefixes after the
  adjacent burst: 5632 exact repayment equations, divisibility
  equivalences and deposit bounds, including 145 nonzero-deposit
  integral returns at negative level.
- The unchanged pair $n=2^{29}-5,m=n-1$ through its twelve-clock
  repayment; complete eventual-cycle analysis checks both envelopes
  at clock 41 and the first original descent at clock 50. The
  $(24571,24570)$ control clears a denominator but has carry five.
- All 128 seven-bit bridge residues, one hundred bridge parameters,
  and 35 guarded macros with phase lengths
  $1,2,4,8,9,12,20$. The guard retains the factor $9^a$.
  The fixed pair with $n=2^{37}-5,m=n-2$ repays nine binary bits
  at clock 43; the separate $n=2^{29}-5,m=n-2$ pair merges
  before original descent.
- Complete ordinary envelope comparisons for the five named pairs
  in the [paid-carry table](../paid_carry.md), including every
  eventual-cycle clock. The largest original is the retained
  nineteen-return parameter, with no new finite lift selected.
- All 300021 nonmerged ledger transitions in the declared
  24-clock grids $1\le m<n\le96$ for the positive ternary,
  signed ternary and positive quinary maps; 192 changing-start
  lower-output binary-credit controls; their native cycles.
- The two post-grammar vertical returns on the nineteen-return
  paid pair, three smaller vertical continuations, the full
  26-output bank at the source-27 clock-45 checkpoint, and
  the order reversal for $(507,504)$.
- The exact GE_bin block maps, both complete 128-residue guards
  and all four adjacent block junctions. These finite checks
  prove no positive ordinary infinite exclusion.

The added carry checks take about a second in the prepared environment.
The all-parameter and infinite conclusions are the written proofs,
not extrapolations from these grids. In particular, neither
cofinal bounded amplitude nor a per-original eventual insertion
allowance is established by this evidence.

## Common windows, exact shadows and fixed-prefix prices

The modules util/windows.py and util/shadows.py retain the
named integers and literal words for L9401--L9405 and their
construction tests. They read no private inputs or discovery output.
They run in less than a second in the prepared environment. The
infinite implications are proved in the claim pages; these checks
replay the finite witnesses and failed repairs:

- The exact paid pairs $(37531,37530)$ and $(559,558)$, their new
  common windows beyond the original bit lengths, terminal cubes,
  original floors through the endpoints and complete cycle envelopes.
- The $(703,702)$ amplitude-budget exit and every clock from 54
  through 80; both unit-carry failures from the two separate
  payments at $n=2^{29}-5$.
- The normalized positive CRT lifts of $001101$ and the retained
  order-six binary word, all literal macro branches and source
  floors, finite real shadows and difference complexities.
- The same 488-bit adjacent paid source through its first descent,
  retaining compensated level 108 and all amplitude comparisons.
- The fixed 86-bit paid source from $001011010011$ through source
  descent, exact full envelopes and the absence of the tested
  depth certificates; five priced lifts at clock 123 retain both
  whole prefixes and lose their own new floor six steps later.
- Ten exact integer filters, including annihilation, rescaling
  and wraparound, with complete interval unions for the geometric
  binary tail. The theorem for every filter is the written L9403 proof.
- The vertical controls for $4\le L\le40$, nineteen literal adjacent
  merger cylinders, signed and quinary native controls, and twenty
  steps of the positive $3/2$ ceiling control.

The broad exploratory source scans are not required evidence and
their counts are not used as theorem inputs. The named successful
and failed witnesses replace replay of those discovery searches.

## Direct audits and paid capture returns

The module `util/returns.py` retains inputs for L9406--L9408 and
the [paid-return analysis](../paid_returns.md). It checks:

- The same 86-bit original at clock 87, its offset-50 direct audit,
  complete envelopes, zero common precision, and original floor through
  clock 137. The clock-84 audit ends at 141 after descent 140.
- The negative capture, upward adjacent return, and positive exit of
  $(31743,31742)$, the two literal 27-bit words and every prefix
  multiplier inequality. Five lifts retain both words and original floors.
- The local integer trap for $a=3,5$, $1\le x,y<40$,
  $-4\le k\le0$ whenever the initial shifted ratio is at most one.
  The universal assertion is the written proof, not this grid.
- The local counterexample $(31,287,k=-2)$ through its first descent,
  and eight named original adjacent pairs through their own first
  descents. Those eight finite pairs satisfy the ceiling; they do not
  establish the universally quantified L9408, which is refuted.
- The $(703,702)$ direct-audit success and loss of amplitude before
  descent; the prefix difference $159+720z$ for $(27,26)$ at seven;
  native cycles and the signed-trap and quinary-audit failures.

The entire entry point also runs under `python -O`. Full envelope values
come from complete ordinary cycles; the direct certificate independently
bounds its unseen tail. No count from an exploratory census is required.

## Original-paid capture refutations and an unbounded family

The module `util/captures.py` checks
[[theory/g2_divergence/L9408_paid_capture_amplitude_bound/_index|the exact paid refutation]]
and the finite certificate underlying
[[theory/g2_divergence/L9409_unbounded_paid_capture_leakage/_index|the unbounded original-paid family]].
Its constants are retained directly with the checker, independently of
any search output. Its coverage is:

- All states and odd counts from $(32927743,32927742)$ and
  $(59362239,59362238)$ through their first original descents at
  119 and 183. It checks first capture, first escape, every intervening
  original floor and the exact maxima in the post-capture intervals.
- The separate fixed payments $(3062779,3062777)$ and $(27,23)$,
  their first captures and escapes, and literal source descents.
- The level-independent amplitude identity at every replayed step,
  full-word lift multipliers and six literal eligible lifts. Those
  lifted counterexample words suppress the base amplitude escape.
- The fixed length-57, weight-37 zero-preimage word, its rational
  adjacent source, first capture at 23, and negative cycle entered at
  55. Every homogeneous multiplier and rational floor inequality
  through 66 is checked exactly.
- The two displayed modular identities for the integer exponent
  progression, including the exact exponent residue and period,
  proper original congruences and the inequalities
  $3^{77}>2^{122}$ and $2^{111}>3^{70}$.
- The ordinary pair $(335741867784553263103,335741867784553263102)$
  through 66 as a literal finite-prefix control, distinct from the
  enormous progression members. The latter's complete finite paths
  are proved by the written parity and floor inductions, not simulated.
- The restricted E3 repeated-block controls through 100 blocks and
  literal finite lifts at block lengths 3, 10 and 30. They show the
  failure of bounded coefficient levels; they supply no ordinary
  infinite block source or exclusion.

All arithmetic is exact, and explicit exceptions retain every obligation
under Python optimization. The universal lower bound and full output
envelope are the deductions in the written L9409 proof, not a count of
passing finite tests. No source in that family is certified divergent
or H2 by the evidence.

## Standalone C census utilities for `ge_bin_cut_tests.md`

Three standalone C programs in `util/` reproduce the extended exact
disjoint-cut and meet-in-the-middle censuses recorded on
[the cut-tests page](../ge_bin_cut_tests.md):

- [`util/ge_bin_census.c`](util/ge_bin_census.c): exact zero-RAM DFS
  disjoint-cut verification for `L9960` (`16 <= j <= 30`) and `GE_bin`
  (`14 <= j <= 28`, 256-bit arithmetic).
- [`util/ge_bin_mitm.c`](util/ge_bin_mitm.c): exact 256-bit
  radix-bucketed meet-in-the-middle census for Test 2 (`|V_j|`, `E(V_j)`)
  on `GE_bin` (`j = 6, 8..20`) and `L9960` (`j = 24..26`).
- [`util/ge_bin_fj_mitm.c`](util/ge_bin_fj_mitm.c): exact 320-bit
  radix-bucketed meet-in-the-middle census with Euclidean
  continued-fraction verification for Test 1 (`F_j`) on `L9960`
  (`j = 16..24`) and `GE_bin` (`j = 16..23`).

They are standalone C sources (`cc -O3 -Wall -Wextra`) and are not
invoked by `main.py`.
