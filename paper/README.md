# Limit laws, the backward tree and orbit constraints for the Collatz map

[Read the paper](main.pdf). The Collatz conjecture remains open.

Page two lists the main results by question. The introduction gives Theorems A
through O and the results on exact dates, inverse path recovery, mixtures of
clocks, cancellation of counts, translation of profiles and entrance errors. It
summarizes twenty tests for the conjecture, its two possible obstructions and
individual starts, then suggests four routes through the proofs. Section 3 lists
the shared estimates. Appendix A indexes notation. Appendix B locates proofs,
finite calculations and formal statements.

## Contents

- Part I studies one random start. It gives first-visit laws, predecessor
  densities, a coupling to a random walk and the distribution of the largest
  multiplicative rise. It also gives the reciprocal mass of first entries at
  each date, split by the starting residue class.
- Part II treats paths with common binary digits, including coalescence, short
  intervals and collisions between rational values of words. It gives the
  probability of never coalescing for growing shifts and the joint law of the
  two labels conditional on that event. Section 19 bounds every Fourier
  coefficient of a nonconstant dyadic character after iteration. It gives a
  shifted binomial profile for the parity sign and determines the sharp range of
  multipliers for wide central windows. Section 20 gives the tail of the first
  coalescence time in a family. Section 21 counts runs of consecutive starts
  with the same difference between even and odd counts at a first visit to one.
  Section 22 disproves both bounds in Lagarias’s Equidistribution Conjecture for
  word numerators by repeating a block at the two ends of the word.
- Part III counts paths backwards from a fixed target. It locates the most
  likely residues, ranks inverse paths and recovers the first-visit law with
  reciprocal weights. It expresses the product in N as a maximum over sets of
  forward orbits and approximates it by finite graphs. Section 26 counts
  prescribed blocks at each target, identifies the one-third threshold for
  one-time probabilities and counts Grundy words. It gives inverse paths of
  length linear in the requested ternary precision with every exponent at most
  35\. It characterizes the gap bounds that preserve the exponential rate in each
  residue class in the worst case. It also gives weighted growth rates, the
  optimal inverse certificate threshold and lower bounds for slow first visits
  in every residue class, with common dates for the shortcut and ordinary maps.
  At a given ordinary delay it orders the starts by strength and bounds the
  strength of the least start in each class. It determines the entropy of the
  offset at a fixed duration, including precisions beyond the number of gaps.
  For independent geometric gaps the same threshold separates laws with a
  density from singular laws.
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
  give profiles bounded away from zero. Section 46 gives a joint law at
  individual times when only one digit per block is random. It compares the odd
  count with a binomial variable even on short intervals and shows why a uniform
  relative limit can fail at fixed width.
- Part VI restricts non-repeating segments, escaping orbits and cycles. It
  bounds the number of distinct parity factors at a given length and relates the
  length of a segment to its disjoint rising blocks.
- Part VII gives a barrier for finite-state certificates and poses open
  questions.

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
enabled. Run each program separately. All use the standard library. Three also
call a compiler named `c++` in a temporary directory. It must support 128-bit
integers. The [parity](checks/parity.cpp) and [rates](checks/rates.cpp) checks
use C++17. The [survivors](checks/survivors.cpp) check uses C++20.

```sh
python3 -I -B checks/half_arc.py
python3 -I -B checks/rise_value.py
python3 -I -B checks/atoms.py
python3 -I -B checks/duration_equality.py
python3 -I -B checks/check_rates.py
python3 -I -B checks/moment.py
python3 -I -B checks/elementary_checks.py
python3 -I -B checks/parity.py
python3 -I -B checks/survivors.py
```

| Program                                          | What it checks                                                                                             |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------- |
| [half_arc](checks/half_arc.py)                   | The product below 40/27 for first visits and the reciprocal sum over large odd sites                       |
| [rise_value](checks/rise_value.py)               | The finite recurrence for the largest rise                                                                 |
| [atoms](checks/atoms.py)                         | The two leading classes and the bounds on their limiting ratio in J                                        |
| [duration_equality](checks/duration_equality.py) | The comparison of six remaining gaps in the equality cases of N                                            |
| [check_rates](checks/check_rates.py)             | The numerical inequalities in E(2) and E(3)(b)                                                             |
| [moment](checks/moment.py)                       | The array for G(1), found using floating point and verified with integers                                  |
| [parity](checks/parity.py)                       | The real and imaginary parts of the limiting parity coefficient at multiplier one                          |
| [survivors](checks/survivors.py)                 | Lower bounds for the magnitude of the profile on surviving words at multiplier five                        |
| [elementary_checks](checks/elementary_checks.py) | The first-visit example, estimates in G(1) and G(3), the entrance rate, clock mixtures and the graph bound |

## Read the formal statements

Appendix B connects the main results in the introduction to the
[claim ledger](../wiki/lemmas.md). The [Lean files](../lean/Collatz/Paper/)
define the propositions indexed in Appendix B. They use the
[shared definitions](../lean/Collatz/Paper/Common.lean) and the repository's
[Lean project](../lean/README.md). A successful build checks the types of those
definitions. The paper gives the proofs.
