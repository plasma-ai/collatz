# Limit laws, the backward tree, and orbit constraints for the Collatz map

[Read the paper](main.pdf). The Collatz conjecture remains open.

Page two lists the main results by question. The introduction gives Theorems A
through O and the results on exact dates, inverse path recovery, mixtures of
clocks, cancellation of counts, translation of profiles, and entrance errors. It
summarizes twenty-eight tests for the conjecture, its two possible obstructions,
and individual starts, then suggests four routes through the proofs. Section 3
lists the shared estimates. Appendix A indexes notation. Appendix B locates
proofs, finite calculations, and formal statements.

## Contents

- Part I studies one random start. It gives first-visit laws, predecessor
  densities, a coupling to a random walk, and the distribution of the largest
  multiplicative rise. It also gives the reciprocal mass of first entries at
  each date, split by the starting residue class. Section 12 gives the limiting
  probability that independent starts eventually agree after prescribed delays.
  It also gives a test for cycle entry that works at every date for almost all
  starts. The test uses the fraction of starts at the same site and time that
  share the observed odd count. Section 13 relates the rate at four to the
  longest delays and gives equivalent tests for the mean arrival time. One uses
  only finite sums over the predecessors of four. Section 8 gives the joint law
  of the first site, the date, and the number of odd steps. It computes the
  error from uniformity on any finite quotient of the two clocks. For infinite
  target sets it gives a sharp condition on the number of targets in each
  interval $\[2^a,2^{a+1})$.
- Part II treats paths with common binary digits, including coalescence, short
  intervals and collisions between rational values of words. It gives the
  probability of never coalescing for growing shifts and the joint law of the
  two labels conditional on that event. Section 18 gives the leading constant
  for almost all shifts up to $K$ when $K$ tends to infinity more slowly than
  every positive power of the sample size. For Inselmann’s real map, almost
  every start above 3/4 has the whole interval [3/4, 9/4] as its set of limit
  points. Section 18 also estimates the meeting time for real starts whose ratio
  is a power of three. Section 19 bounds every Fourier coefficient of a
  nonconstant dyadic character after iteration. It gives a shifted binomial
  profile for the parity sign and determines the sharp range of multipliers for
  wide central windows. Section 20 estimates the time until the first pair in a
  finite family coalesces. When affine sections in a fixed finite family
  disagree, typically only two values occur, provided the mark has positive
  variance. Section 20 gives the limiting frequency of each split into two
  groups. The full family of affine sections together with one is linearly
  independent over the field of real rational functions exactly when the mark
  has positive variance. For translates and one, independence holds exactly when
  the mark is not eventually constant. Section 21 counts runs of consecutive
  starts with the same difference between even and odd counts at a first visit
  to one. Section 22 disproves both bounds in Lagarias’s Equidistribution
  Conjecture for word numerators by repeating a block at the two ends of the
  word. For a fixed integer input, the multiplicity of a word value has two
  limiting laws, according as we sample words or distinct values uniformly. The
  sets of residues alone determine odd counts. The reconstruction allows
  independent shifts of the histograms and errors in entire rows.
- Part III counts paths backwards from a fixed target. It locates the most
  likely residues, ranks inverse paths and recovers the first-visit law with
  reciprocal weights. Section 29 compares weighted first visits with a random
  walk on pairs of odd and even departure counts. For any set of pairs, let $M$
  be the supremum of its expected number of visits over starting points. As
  finite $M$ grows, shifting the walk by the counts for the least visitor makes
  the error divided by $M$ tend to zero uniformly over odd targets and starting
  points. On finite sets the same conclusion holds without the shift exactly
  when no positive orbit escapes. In Section 30, Subbarao's comparison of two
  windows of odd returns separates the limiting mass on cycles from the mass
  that escapes. For adjacent windows of length $\\lfloor\\sqrt n\\rfloor$, a
  Gaussian transition determines how far to sum over starting values to
  approximate both vectors of average increments. Section 30 also counts sites
  above a mass threshold at consecutive odd returns. The change in these counts
  recovers the escaping component densities even after the site labels are
  erased. Group the sampled starts by equal endpoints at one date. The limiting
  fractions in groups of each fixed size together recover the same densities. At
  the central arrival date a single parity gives a test for every start to reach
  one. The mean for two consecutive dates, each with its own cutoff, bounds the
  density of misses. For a word of parities followed by a residue, Section 30
  gives the error of the sampling law at arbitrary precision. This part
  expresses the product in N as a maximum over sets of forward orbits and
  approximates it by finite graphs. Section 26 counts prescribed blocks at each
  target, finds the typical local parities of a random predecessor and
  identifies the one-third threshold for prescribed probabilities. It gives the
  sharp bound on losses from pruning and counts Grundy words. It gives inverse
  paths of length linear in the requested ternary precision with every exponent
  at most 35. It characterizes the gap bounds that preserve the exponential rate
  in each residue class in the worst case. It asks which classes every aperiodic
  inverse walk must visit. The roots admitting a walk of this kind that avoids 4
  modulo 13 have lower density greater than one third among all positive
  integers. Section 26 also gives weighted growth rates, the optimal inverse
  certificate threshold and lower bounds for slow first visits in every residue
  class, with common dates for the shortcut and ordinary maps. For moduli
  growing more slowly than every positive power of the cutoff, the largest
  first-visit times in one class at each scale determine the limit superior of
  the time to one divided by the logarithm of the start over all visitors. The
  tests for time and height on one progression at each scale allow moduli up to
  a fixed power of the sample size, with prime factors in a fixed finite set. At
  a given ordinary delay it orders the starts by strength and bounds the
  strength of the least start in each class. It determines the entropy of the
  offset at a fixed duration, including precisions beyond the number of gaps.
  Let $c$ be the critical parameter of Theorem 26.58. Every ternary unit admits
  an infinite inverse walk on which the fraction of odd moves tends to $c$. At
  almost every root, every infinite legal walk has infinitely many prefixes of
  length $j$ on which the number of odd moves falls short of $cj$ by at least a
  positive constant times $j^{1/3}$. For each positive $p$ below $c$ we give the
  Hausdorff dimension at every ternary unit root of the walks with $pj+O(1)$ odd
  moves in the first $j$ steps. For independent geometric gaps, the infinite
  offset has a density below $c$ and a singular law at or above it. Theorem
  26.62 determines the finite moments through order two. At almost every ternary
  unit root the normalized total number of predecessors converges faster than
  any inverse power of the depth. The derivative of the offset density with
  respect to the gap parameter determines the first correction to the
  distribution of the odd count. At bias one quarter both estimates hold
  uniformly over all roots prime to three. The joint law of the first forward
  parities and the residue of the leaf then holds on shorter intervals at every
  such root, even for a fixed central count. We give the error in total
  variation for block counts observed together with bits on scattered intervals.
  The unconditioned mean shift comes from bits near the root. Fixing the count
  spreads a compensating shift over the word. The shortcut tree has equal
  weights. In ordinary time the weight is $(4/3)^j$ for $j$ odd moves. At almost
  every unit root, choose a path uniformly among those with exactly $j$ odd
  moves in $H$ shortcut steps, where $j/H$ tends to a positive limit below $c$.
  We give the leading term of the number of bits left unknown after observing
  the parities on a bounded number of intervals. Theorem 26.63 describes the
  offset law given the exact count of ones in each block. For fair bits the
  conditional law is singular through block length 14 and has a square
  integrable density from 15 on. Suppose instead that independent labels with a
  common finite law specify the allowed words. A label of count $r$ permits
  uniform choice among exactly $3^r$ words with $r$ ones. If positive counts
  occur with positive probability, a finite test at roots of unity decides
  whether the conditional law is almost surely singular or almost surely has a
  bounded density. At the boundary for the second moment we describe two paths
  whose offsets agree to $n$ ternary digits, including the law of the two
  durations. For a uniform start, observe the endpoint and parities in a bounded
  number of intervals. A maximum over prefixes of the word gives the number of
  bits still unknown to first order in probability. At the arrival scale, the
  odd count can improve the best guess of the leading input bits. At a first
  crossing of a prescribed log width, all but one of the parity bits can leave
  two possible sites. The best probability of choosing the right one has
  distinct subsequential limits.
- Part IV studies the information in the starting integer. It treats erasing
  bits, sampling polynomials, translating the input and sampling geometric
  progressions. It also recovers an inverse path from a correction and shows
  when the limiting law identifies the target, the clock and the phase. Section
  37 gives the limiting laws of the zeros of Collatz polynomials. It
  distinguishes uniform sampling by starting value from uniform sampling at
  fixed degree. Section 39 gives power bounds for cube averages at a prescribed
  time.
- Part V counts long parity words and compares two encodings of an integer.
  Section 42 gives the binary residues of three integers formed from geometric
  gaps between odd sites. It proves Rees's first conjecture and the assertion of
  her Conjecture 4.1 on compact intervals of means in $(1,\\infty)$. Section 43
  converts first-descent times between the two clocks. It gives the limiting
  distribution of the scaled counts and finds dense jumps in the Fourier profile
  of the final parity among the surviving starts. Two offsets at multiplier five
  give profiles bounded away from zero. Section 44 counts starts whose orbits
  have yet to meet the orbit of a smaller integer. The smaller start has
  unlimited time. The two deadlines for first contact count all steps and odd
  visits. For starts that never descend, a longer deadline gives an upper bound
  with exponent below 0.92491132 in every interval. Section 46 gives a joint law
  at individual times when only one digit per block is random. It compares the
  odd count with a binomial variable even on short intervals and shows why a
  uniform relative limit can fail at fixed width. With a fixed odd start and
  random increments, the choices 1 and 3 suffice to reach every positive odd
  integer. For probabilities close to 1/2, the first visit to each target after
  time zero has a finite exponential moment. A single random step followed by
  the ordinary map gives a variance formula for marks. Section 46 proves that
  every sufficiently large integer prime to three is a Wooley integer, a product
  of odd step ratios. Each such integer admits products of every length in a
  specified interval. Almost every integer prime to three and almost every prime
  attain the upper bound on the number of ratios. Section 46 also counts
  irreducible Wooley integers and describes the typical number of factorizations
  into them, up to order.
- Part VI restricts non-repeating segments, escaping orbits and cycles. Section
  48 recovers the density of starts that reach one from a sum over decreasing
  strings of exponents. Grouping the duration sums by the cycle containing the
  endpoint recovers the density of each cyclic basin. The same section bounds
  the tail of the least site visited and the largest first visit sums in any
  interval. It gives a lower bound on the excess probability of an odd site at
  the arrival date in terms of the density of misses. If an orbit escapes, one
  fixed distribution on starts that reach one approximates that orbit in the
  mean with square-summable relative errors. No such distribution of finite mean
  makes the relative errors absolutely summable. This part also bounds the
  number of distinct parity factors at a given length and relates the length of
  a segment to its disjoint rising blocks. Section 52 studies Subbarao's
  prediction problem. For every fixed finite-state predictor along an escaping
  orbit, the number of errors in the first $n$ parities divided by $\\ln n$
  tends to infinity. The same holds for the digits of any infinite positive
  rational-base path. Section 53 gives Subbarao's exclusion of integer cycles
  built from lower Christoffel words with at least two distinct slopes, all
  below $\\log_3 2$ or all above it. The exclusion holds for products of upper
  words as well. In both cases we give a lower bound for the reduced denominator
  of the rational return in terms of the longest block length. On a positive
  rational cycle whose least period and odd count have a common factor greater
  than one, the greatest odd site exceeds twice the least. Section 53 gives
  sharp limiting bounds for the excess. Under a zero theorem for finite-order
  Hecke functions, it gives a quantitative answer to Lagarias's Conjecture P on
  numerators of rational cycles.
- Part VII gives a barrier for finite-state certificates. For a start chosen
  uniformly from 1 through X, the best prediction of a visit to 5 from a
  deterministic reader's final state has the same limiting accuracy as the best
  constant answer. The base and the numbers of states and passes over the digits
  are fixed as X grows. Section 54 rules out nontrivial automatic invariant sets
  for Kohl’s three permutations for the Collatz map. A different triple
  disproves the transitivity test in Problem 19.45 of the Kourovka Notebook. The
  paper ends with open questions.

## Build the paper

Use a TeX installation with pdfLaTeX, BibTeX and latexmk. From this folder run
the following command, keeping intermediate files outside the repository.

```sh
latexmk -pdf -halt-on-error -outdir=/tmp/collatz-paper main.tex
```

The entry point is [main.tex](main.tex). The [preamble](preamble.tex) sets the
layout and theorem environments. Shared notation lives in
[macros.tex](macros.tex). The [contents file](parts/contents.tex) gives the
reading order, one file per section. [refs.bib](refs.bib) holds the
bibliography. The compiled PDF is tracked with Git LFS.

## Check the finite estimates

Run these programs from this folder with Python 3.9 or later and assertions
enabled. Run each program separately. All use the standard library. Four also
call a compiler named `c++` in a temporary directory. It must support 128-bit
integers. The [parity](checks/parity.cpp), [rates](checks/rates.cpp) and
[entry](checks/entry.cpp) checks use C++17. The
[survivors](checks/survivors.cpp) check uses C++20. The real-map check (entry)
needs a little-endian machine. Allow about 15 minutes with six workers and 1 GiB
of memory.

```sh
python3 -I -B checks/half_arc.py
python3 -I -B checks/rise_value.py
python3 -I -B checks/atoms.py
python3 -I -B checks/avoidance.py
python3 -I -B checks/duration_equality.py
python3 -I -B checks/check_rates.py
python3 -I -B checks/increments.py
python3 -I -B checks/moment.py
python3 -I -B checks/elementary_checks.py
python3 -I -B checks/parity.py
python3 -I -B checks/survivors.py
python3 -I -B checks/entry.py
```

| Program                                          | What it checks                                                                                                                                       |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| [half_arc](checks/half_arc.py)                   | The product below 40/27 for first visits and the reciprocal sum over large odd sites                                                                 |
| [rise_value](checks/rise_value.py)               | The finite recurrence for the largest rise                                                                                                           |
| [atoms](checks/atoms.py)                         | The two leading classes and the bounds on their limiting ratio in J                                                                                  |
| [avoidance](checks/avoidance.py)                 | A set of residue classes admitting backward walks that avoid 4 modulo 13                                                                             |
| [duration_equality](checks/duration_equality.py) | The comparison of six remaining gaps in the equality cases of N                                                                                      |
| [check_rates](checks/check_rates.py)             | The numerical inequalities in E(2) and E(3)(b)                                                                                                       |
| [increments](checks/increments.py)               | Separation of paths for increments 1 and 3 and the two inequalities for return times                                                                 |
| [moment](checks/moment.py)                       | The array for G(1), found using floating point and verified with integers                                                                            |
| [parity](checks/parity.py)                       | The real and imaginary parts of the limiting parity coefficient at multiplier one                                                                    |
| [survivors](checks/survivors.py)                 | Lower bounds for the magnitude of the profile on surviving words at multiplier five                                                                  |
| [entry](checks/entry.py)                         | Crossing and covering bounds for the real map                                                                                                        |
| [elementary_checks](checks/elementary_checks.py) | First visits, pruning, fair blocks, one missing bit, shifts of ones, G(1), G(3), entrance rate, clock mixtures, graph bound and class transpositions |

## Read the formal statements

Appendix B connects the main results in the introduction to the
[claim ledger](../wiki/lemmas.md). The [Lean files](../lean/Collatz/Paper/)
define the propositions indexed in Appendix B. They use the
[shared definitions](../lean/Collatz/Paper/Common.lean) and the repository's
[Lean project](../lean/README.md). A successful build checks the types of those
definitions. The paper gives the proofs.
