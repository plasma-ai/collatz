---
name: research/g0_cycles/w92_window_l229/doors/zero_bin_automaton
desc: |
  Door (dormant): (M92) as 0-bin avoidance. Bulk statistics cannot
  decide the corner (the word-sum distribution mod Delta is
  Poisson-perfect in bulk) and the analytic route self-kills by
  explicit budget; what survives is that for each prime p dividing
  Delta the words with S == 0 mod p are automaton-recognizable, so
  (M92) becomes emptiness of a product automaton at the corner cell.
  The sharp unasked question: is the residual word-class regular at
  block granularity? Never pursued; nothing wrong.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T20:35:49Z
---

# research/g0_cycles/w92_window_l229/doors/zero_bin_automaton

[[research/g0_cycles/w92_window_l229/doors/_index|..]]

***

**Status: dormant.**

**The reformulation.** Write S(w) for the affine sum of a corner word w
(the numerator N(word) of the forced solution
a_1 = N(word)/(2^A - 3^K)). (M92) -- the residue target on the
[[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|m92_residue]]
door -- is the statement that no admissible corner word has
S(w) == 0 mod Delta with the forced solution's minimum in the window.
Two measured facts frame what an attack on the 0-bin can and cannot
use:

- **Bulk statistics decide nothing.** The distribution of S(w) mod
  Delta is Poisson-perfect in bulk (bin-occupancy matching e^{-W/Delta}
  to about three digits, verified exhaustively at small block counts).
  No bulk statistic distinguishes the 0-bin from any other bin.
- **The analytic route self-kills by budget.** Deciding a single bin
  needs error below 1; square-root cancellation on the relevant
  exponential sums leaves an error on the order of sqrt(N) = 2^5640,
  N the number of corner words (the figure the obstruction map pins;
  corrected 2026-10-07 from 2^5500). This is the
  same counting no-go recorded on the
  [[theory/g0_cycles/L229_w92_window/obstruction_map|obstruction map]]
  (the equidistribution channel), seen from the character side.

**What survives.** Divisibility by Delta factors over the primes
p | Delta, and for each such p the language of words with
S == 0 mod p IS automaton-recognizable: a finite-state machine whose
state tracks the accumulated class c mod ord_p(2), the partial sum
S mod p, and the position mod ord_p(3) recognizes it exactly. The
block-level constraints the corpus has proved at the corner -- the
both-signs duty ([[theory/g0_cycles/L231_corner_both_signs_duty/_index|L231]])
foremost -- are themselves finite-state-shaped at block granularity.
So (M92) is equivalent to the emptiness, at the corner cell, of the
product automaton: the intersection of the per-prime 0-bin automata
with the block-constraint automata. The door's question, sharp and
never asked: **is the residual word-class regular at block
granularity?** If yes, (M92) reduces to a (large but finite) emptiness
check; if no, the obstruction to regularity is itself new structure.

**The twin gate, executable.** The reformulation inherits the twin duty
mechanically and testably: at the twin cells of the 3n-1 map the same
product automaton must stay NONEMPTY, and must accept exactly the
realized twin words (the cycles {1}, {5, 7}, and the 17-cycle). A
construction that empties the twin automata is refuted by witness
before it says anything about m = 92.

**A concrete first test.** Build the single-prime automaton at
p = 17218217 -- a prime divisor of Delta; both facts are one-line
modular-exponentiation checks -- on the 92-block
form; intersect with the both-signs block constraint on synthetic
corner-like cells small enough to enumerate; run the twin gate; decide
the regularity question at that prime. Everything needed is
finite-state construction plus the corpus's exact word arithmetic -- no
new theory is required to ASK the question.

**Why dormant.** Nothing is wrong with the idea; it has simply never
been pushed: it was set aside at a time when the automaton and census
layers it assumes had not been built. The obstruction-map channels it
composes with
(the local extraction at places 2 and 3, the per-word void) are proved
spent, which is precisely why a reformulation that consumes the wild
primes p >= 5 -- the one channel with no known handle -- is the
residual direction. Prior art is the classical Poisson heuristic for
3x+1 word sums; the measurement, the self-kill audit, and the
automaton composition are the door's own content.
