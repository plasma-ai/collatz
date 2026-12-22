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
  multiplicative rise.
- Part II treats paths with common binary digits, including coalescence, short
  intervals and collisions between rational values of words.
- Part III counts paths backwards from a fixed target. It locates the most
  likely residues, ranks inverse paths and recovers the first-visit law with
  reciprocal weights. It expresses the product in N as a maximum over sets of
  forward orbits and approximates it by finite graphs.
- Part IV studies the information in the starting integer. It treats erasing
  bits, sampling polynomials, translating the input and sampling geometric
  progressions. It also recovers an inverse path from a correction and shows
  when the limiting law identifies the target, the clock and the phase.
- Part V counts long parity words and compares two encodings of an integer.
- Part VI restricts non-repeating segments, escaping orbits and cycles.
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
enabled. They use the standard library. Run each separately.

```sh
python3 -I -B checks/half_arc.py
python3 -I -B checks/rise_value.py
python3 -I -B checks/atoms.py
python3 -I -B checks/duration_equality.py
python3 -I -B checks/check_rates.py
python3 -I -B checks/moment.py
python3 -I -B checks/elementary_checks.py
```

| Program                                          | What it checks                                                                                             |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------- |
| [half_arc](checks/half_arc.py)                   | The product below 40/27 for first visits and the reciprocal sum over large odd sites                       |
| [rise_value](checks/rise_value.py)               | The finite recurrence for the largest rise                                                                 |
| [atoms](checks/atoms.py)                         | The two leading classes and the bounds on their limiting ratio in J                                        |
| [duration_equality](checks/duration_equality.py) | The comparison of six remaining gaps in the equality cases of N                                            |
| [check_rates](checks/check_rates.py)             | The numerical inequalities in E(2) and E(3)(b)                                                             |
| [moment](checks/moment.py)                       | The array for G(1), found using floating point and verified with integers                                  |
| [elementary_checks](checks/elementary_checks.py) | The first-visit example, estimates in G(1) and G(3), the entrance rate, clock mixtures and the graph bound |

## Read the formal statements

Appendix B connects the main results in the introduction to the
[claim ledger](../wiki/lemmas.md). The [Lean files](../lean/Collatz/Paper/)
define the propositions indexed in Appendix B. They use the
[shared definitions](../lean/Collatz/Paper/Common.lean) and the repository's
[Lean project](../lean/README.md). A successful build checks the types of those
definitions. The paper gives the proofs.
