---
name: research/models_computation/small_residue_machines
title: Counting residues in a universal arithmetic machine
desc: |
  Ten classes suffice for undecidable reachability of 1 and
  divergence on one map. Powers of 2 and powers of 5 each suffice
  as inputs. At 12 the corresponding bases are 2 and 3.
tags: []
sources: []
created: 2026-12-15T22:58:41Z
updated: 2026-12-17T20:40:35Z
---

# Counting residues in a universal arithmetic machine

***

How few residue classes suffice when one table is fixed and only the
input changes? Ten suffice for a reset. Fifteen also allow
a halt signal with infinitely many cycles.

## Three operations at 10

The working note *One modulus-10 map for reaching 1 and for divergence*
places the [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|two switches and programmable jumps]] of a
base-five register on one cyclic word. A digit 1 also increments
a counter. The [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/_index|placement]] prescribes how many such
increments occur between labels and on the route that repairs a
failed test.

*A three-operation compiler at modulus 10* gives the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|shared multiplication]]. The note *The same modulus-10
map on powers of 2 and powers of 5* uses one translation for
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/powers|two different starting positions]]. The two families
also force both primes in the modulus of any realization of the
full decision sets.

## A single digit at 12

The note *A rotating program selected by two bits* reuses the grid
at 14. A carry in the [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/word|base-four word]] lets one digit select
the action. In *One modulus-12 map for reaching 1 and for divergence*
the [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|A helper]] handles both entry and return. A congruence
modulo 16 distinguishes these two visits.

*Starting at exact powers* gives two [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/powers|exponent searches]]
for the same translation. Powers of 2 enter A directly. Powers of
3 enter the final turn of the division loop. A different translation
handles a prescribed finite list of bases coprime to at least one
of 2 and 3, allowing a longer cycle through 1.

## A rotating program at 14

The working note *A rotating program with two floors and a
three-bit selector* encodes a counter machine in
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|a marked binary word]]. Its two active operations use
integer quotients. A failed B leaves a surplus that disappears
after two passive steps. A special block corrects the register.

The companion *A single modulus-14 map for reaching 1 and divergence*
implements the program with [[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|fourteen affine rules]].
One transfer loop serves both quotients and halving. A terminal
A subtraction lands exactly at zero and selects the reset class.
All other steps increase the input. The fixed point 1 is the only
cycle. The proof adds a decoder that reads the input from a prime
valuation before the reset.

The note *A necessary prime in the selector* proves a
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/separation|separation theorem]] for progressions. At 14
one family of starting values forces 7 and a family at the first
halving exit forces 2. This determines the minimum modulus for
these full sets of inputs even allowing a fixed residue-affine
change of input and errors of density zero.

## A reset at 15

The note *Reaching 1 and divergence for the same map modulo 15*
matches the decrements of two transfer loops. Each uses the
other rule once on exit. The same affine center and the same
data scale then serve both paths. The resulting spare cell sends
its inputs to 1. A change of coordinate makes all other steps
strictly increasing.

The [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|scalar proof]]
includes the companion calculations on rates and markers.
The notes *One starting value suffices* and *A fixed marker and a
one-parameter family of starting values* explain how to choose
the higher digits of the marker. Repeat the same computation
enough times for its accumulated multiplier to cancel. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|unary version]]
fixes the marker for a whole sequence of inputs. The density of
the indices that reach 1 can be noncomputable.

The source credits the Greenfeld–Tao word rule for the idea of
exposing a later digit when an affine expression vanishes modulo
a prime. The calculation uses elementary congruences. The counter
simulation is given directly.

## A pair of inverse rules at 15

The working note *Undecidable divergence at modulus 15* and its
companion *Parameters for the inverse stop cycle* use a block size
of 243100. A failed request still performs the other action. At a
halt the address lookup gives a fifth remainder, distinct from the
two successful and two failed requests. This leaves a correction
in the transfer through E. The low digits of its multiplier at 5
steer the ordinary exits. Higher digits make that correction land
where two ordinary rules become inverses after division by 15.

The [[theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair|derivation at 15]]
uses the guarded interpreter of L14001. It also identifies an
arithmetic progression of stops, reads the register on first entry
and chooses the free constants so that precisely the powers of 15
reach 1. Residue 1 on the cycle can hold a much larger integer.

## A reset at 18

The note *Reaching 1 and divergence for the same fixed map modulo 18*
uses the [[research/models_computation/compact_guard_program|3,722-instruction program]].
Row 15 runs a loop at C or takes the exact exit from D. The two
cases require different numbers of divisions by 18. This leaves
row 1 for a reset to 1. Stopping on the first visit to that row
preserves the answer. The [[theory/models_computation/L14001_small_universal_maps/derivation/reach_one|derivation]]
also gives a version using the guarded interpreter built in L14001.
In either version the same initial integer reaches 1 if the program
halts and tends to infinity otherwise.

## Report on the two-letter programs

The notes *Undecidable divergence with 18 residue classes*,
*A fixed map with undecidable divergence modulo 22* and
*Undecidable divergence modulo 28* use the same guarded program as
the constructions for 35 and 36. A guard either removes a prime $p\le17$ and multiplies by
$u$, or, if the prime is absent, multiplies by $w$. It has one
destination for each outcome. The source takes the sixteen guards
from [Schroeder, §§3–4, p. 10](https://michaelschroeder.ai/research/OLOA144/oloa144_manuscript.pdf#page=10),
renaming the primes $(2,3,5,7,11,13,17)$ as $(2,5,7,17,3,11,13)$.
A factor of 103 at each step records elapsed steps outside these primes.

The cyclic constructions at 18, 22 and 28 give total positive-integer maps
with strictly positive slopes whose divergent inputs form co-c.e.-complete
sets under computable many-one reductions. At 18 and 22
every nonzero row strictly increases its input and maps it to a
multiple of the modulus.
At 28 an encoded halt gives least eventual period five. The variants for 35 and 36
use a reset to 1 at a dedicated residue. Their simulations give the
same divergence conclusion and a c.e.-complete set of inputs reaching 1.

The [[research/models_computation/compact_guard_program|shorter source program]] uses
a different prime permutation and 3,722 instructions. Its six-control
table keeps an extra factor of five so the same loop can exchange a
factor of five for 16 or divide by 1296 and multiply by five.

The original 18-row program represents the register by $(540N+10,2)$. If
one request fails, the machine performs the other action. Whenever
a request succeeds, both counters are positive. The dividend then
contains both 11 and 31, so a single division by 341 handles the two
tests. The failed requests give distinct remainders.

For the other four programs, at each guard encode $N$
by $(gN+c,0)$. The pairs $(g,c)$ are $(30,7),(60,14),(60,29),(60,9)$
in order of increasing modulus. A successful A subtracts
one from the first coordinate and adds two to the second. B transfers
one unit back. Consequently BA adds one to the second whenever it is
positive. A pass converts $(dG+c,0)$ into $((2d+k)G+c,0)$. It consumes
one block of $d$ first-coordinate units at a time, adding $2d+k$ to
the second. The initial block absorbs $c$, and the two failed tests
supply the corrections that restore $c$ at the end.

The first pass takes $d=k=g$ and counts blocks modulo $p$. Its output
is $3gN+c$. On the divisible branch the second pass takes $d=3gp$
and $2d+k=g\cdot103u$. Otherwise it takes $d=3g$ and
$2d+k=g\cdot103w$. This gives the guarded update.

* At 18 the [[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|six-control table]]
  reaches $131\bmod162$ at halt. Its least period is $a+3$, where
  $a$ is fixed by the table. Both cyclic implementations at 18 recover the
  answer on first entry to their respective halt progressions.
* In the six-cycle table at 18, rows 3 and 6 each implement two transitions. The three
  subtractions past zero share row 9. A halt reaches $115\bmod162$,
  a progression of points of least period six. The first visit
  exposes the output. The smallest positive member has orbit
  $115\to1818\to101\to670680\to37260\to2070\to115$.
* At 22 three subtraction loops can pass zero. Each then reaches
  residue 11 after division by a power of 22. The offsets allow a
  single rule to send the three cases to different controls. At
  halt the orbit reaches $235\bmod242$, where two ordinary rules
  close a cycle together with the divisions. On the first visit
  the power of two in the value minus its offset gives the final
  working counter. This output test needs the finer modulus 242.
* At 28 the halt program adjusts both data counters before the last
  lookup. The return control at an odd quotient then selects a pair
  of rows otherwise used for halving. Together with three divisions
  by 28 they close a cycle of least period five.
* At 35 and 36 an address with target zero reaches a reserved row
  that clears the unshifted integer. The row for zero only divides
  out a power of the modulus. These versions can return a value
  before the reset.

The finite program is stored in a constant by simultaneous congruences.
A countdown recovers the target address as a remainder while the final
quotient identifies the operation. The clock forces unbounded states
on infinite computations. Determinism then rules out any repeated state.
The [[theory/models_computation/L14001_small_universal_maps/derivation/six_cycle|division by 341 at 18]],
[[theory/models_computation/L14001_small_universal_maps/derivation/_index|pass words and address construction]],
[[theory/models_computation/L14001_small_universal_maps/derivation/shared_row|shared row at 22]],
[[theory/models_computation/L14001_small_universal_maps/derivation/cycle|28-row arithmetic]] and
[[theory/models_computation/L14001_small_universal_maps/derivation/reset|two reset tables]] give the details needed
to check these operations without the original programs.

## Comparison

[Kaščák's abstract](https://link.springer.com/chapter/10.1007/3-540-55808-X_31)
reports modulus 396 for a universal one-state linear operator
algorithm. [Schroeder, Theorem 1.1](https://michaelschroeder.ai/research/OLOA144/oloa144_manuscript.pdf#page=2)
gives 144 rows with a successful stop and computable input and output
conventions. For that comparison one should stop before a reset and
exhibit the decoder. A computation that merely runs forever might
cycle. That distinction matters for divergence of a total map.

## Standing

This page reports working constructions. Their authors and models
are unspecified. The report author read the program expansions,
the countdown arguments and the scalar tables. Separate GPT-6 readers
examined the cyclic program at 15 and the programs at 18, 22, 28,
35 and 36, including their failure paths.
They worked apart from the report author. Their independence from the
source writers is unknown. The original finite checks were rerun.
The [[theory/models_computation/L14001_small_universal_maps/evidence/_index|retained checks]] cover the arithmetic of the
tables. No verification record or tier attaches to this report.
[[theory/models_computation/L14001_small_universal_maps/_index|L14001]] gives a derivation using a separately constructed
guarded source and specifies which output can be recovered.

## What the report does not give

The parameter measured here is the number of residue classes. The
coefficient sizes and running times are unrestricted. No lower bound
for all universal maps or inference about the ordinary Collatz map
follows.
