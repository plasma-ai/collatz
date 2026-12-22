---
name: theory/models_computation/L14001_small_universal_maps
desc: |
  One map modulo 10 has complete reachability of 1 and complete
  divergence even on powers of 2 alone and powers of 5 alone.
  Every orbit hits 1 or grows without bound.
tags: []
sources: []
id: L14001
statement: |
  For each D in {15,18,22} a fixed total map on positive integers
  divides multiples of D by D. On every other class modulo D an
  integer affine rule of positive slope sends each input to a
  strictly larger multiple of D. Divergence to positive infinity
  is Pi^0_1-complete. At D=15 the seeds reaching 1 are exactly
  the nonnegative powers of 15. A single halt progression modulo
  3*5^(h_H+1) contains one point from each of infinitely many
  distinct cycles of least period 2(N+1). The table fixes h_H and N.
  At D=18 two constructions give halt progressions
  131 and 115 modulo 162, with respective least periods a+3 and six.
  At D=22 the progression is 235 modulo 242 with least period L+3.
  For each map reaching its progression and having its indicated
  least eventual period are each Sigma^0_1-complete. Stopping on
  first entry to that progression gives universal computation
  with computable input and output conversions. A further fixed map,
  rational affine on each residue class modulo 28 with strictly
  positive slopes, has a Pi^0_1-complete set of seeds tending to
  positive infinity and a Sigma^0_1-complete set of seeds of least
  eventual period five. For each D in {10,12,14,15,18,35,36} a fixed map
  rational affine on each residue class modulo D
  with a constant reset to 1 on one class and positive slopes on
  the others has Pi^0_1-complete divergence and Sigma^0_1-complete
  reachability of 1 via the same encoding. At 10, 12, 14 and 15 the
  reset map sends the class of 1 to 1 and strictly increases every
  other input. Its only cycle is 1. At 10 one map retains both
  completeness results on the positive exponents of powers of 2
  and separately of powers of 5. At 12 the bases are 2 and 3.
  A variant at 12 for any prescribed finite list of bases at least
  2 not divisible by 6 retains both results on powers of each base,
  with 1 on a longer cycle. A second variant at 12 achieves both
  on a fixed translate of powers of 3.
  On fixed sequences A+B 7^(D 2^(E j))
  for j>=1 at 14 and A+B 3^(C D_0^j) for j>=0 at 15, with constants
  specific to each table, the indices reaching 1 form a
  Sigma^0_1-complete set of noncomputable natural density.
  For the main reset maps at 10, 12 and 14, any total residue-affine
  map realizing the full reachability set or its complement by
  reachability of 1 or divergence must have modulus divisible by
  10, 6 and 14 respectively, even after fixed residue-affine input
  recoding and up to density-zero errors.
  At 18 the reset map divides multiples of 18 by 18 and resets
  the class of 1. All other rows send each input to a strictly
  larger multiple of 18 by integer affine rules. Making the reset
  class the identity preserves divergence completeness. Each displayed
  total map has least affine modulus the stated one. Completeness
  uses computable many-one reductions varying only the seed. For the
  main reset tables, stopping on entry to the reset class gives a
  universal one-state linear operator algorithm on z=n-1 with total
  computable input and output encodings for unary partial computable
  functions. The modulus 36 map also gives complete
  reachability of 1 in the class of maps presented modulo 396.
  [map: generalized Collatz]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T22:58:41Z
updated: 2026-12-17T20:40:35Z
---

# theory/models_computation/L14001_small_universal_maps

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14001_small_universal_maps/_proof|_proof]]: Encode a fixed universal tape interpreter in a guarded register
with a clock prime. Use the two-letter simulation to distinguish
a cycle, a reset and an infinite run.

[[theory/models_computation/L14001_small_universal_maps/derivation/_index|derivation/]]: A base-five word needs ten rules. The same two counter moves
also work with a base-four word at 12 and a binary word at 14.

[[theory/models_computation/L14001_small_universal_maps/evidence/_index|evidence/]]: Check twelve tables, including the power entries at 10 and 12.
Trace short paths and verify the compact program's addresses.

***

**One map modulo 10 has undecidable reachability of 1 and
undecidable divergence even on powers of 2 alone or powers of 5
alone.** Its only cycle is the fixed point 1. Every orbit either
reaches 1 or increases without bound.

## Statement

An affine modulus $D$ means that a total map $T$ on positive integers
has one rational affine rule on each class modulo $D$. Define
$$
 I(T)=\{n:T^k(n)\to+\infty\},\qquad
 H(T)=\{n:\exists k\ge0,\ T^k(n)=1\}.
$$
Use computable many-one reductions and vary only $n$.

* For each $D\in\{10,12,14,15,18,35,36\}$ a fixed map has $\Pi^0_1$-complete $I(T)$ and
  $\Sigma^0_1$-complete $H(T)$. One class resets to 1 and all other
  slopes are positive.
* The [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/_index|reset map at 10]] sends $1\bmod10$ to 1 and
  strictly increases every other input. For each $b\in\{2,5\}$,
  the [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/powers|positive exponents]] $n$ with $b^n\in H(T)$ form
  a $\Sigma^0_1$-complete set. Those with $b^n\in I(T)$ form its
  $\Pi^0_1$-complete complement. Any total residue-affine map
  realizing either full set $H(T)$ or $I(T)$ by either question
  needs modulus divisible by 10, even with a fixed residue-affine
  input map and errors of natural density zero.
* The [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|reset map at 12]] sends $1\bmod12$ to 1 and
  strictly increases every other input. For this one map and each
  $b\in\{2,3\}$ the [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/powers|positive exponents]] $n$ with
  $b^n\in H(T)$ form a $\Sigma^0_1$-complete set. Those with
  $b^n\in I(T)$ form its $\Pi^0_1$-complete complement. Reproducing
  either full set of seeds by either question forces a modulus
  divisible by 6, with the same allowances as at 14 below.
* For any finite list of bases $b\ge2$ with $6\nmid b$, a variant at
  12 works simultaneously on powers of every listed base. It resets
  $7\bmod12$ to 1 and strictly increases every other input.
  Here 1 lies on a cycle of length greater than one. Another variant
  with 1 fixed gives both completeness results on inputs $A_0+3^n$
  for a fixed integer $A_0$, restricting to positive seeds.
* The [[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|reset map at 14]] sends $1\bmod14$ to 1 and
  strictly increases every other input. Thus $H(T)$ and $I(T)$
  partition all positive integers. For fixed integers $A,B,D,E$
  with $B,D,E>0$, the seeds $n_j=A+B7^{D2^{Ej}}>1$ for $j\ge1$
  reach 1 exactly when $v_7(j)$ belongs to a fixed complete c.e. set.
  The successful indices form a $\Sigma^0_1$-complete set of
  noncomputable natural density.
* For this same map at 14, any total residue-affine map whose
  reachability of 1 or divergence realizes either **full** set
  $H(T)$ or $I(T)$ must have [[theory/models_computation/L14001_small_universal_maps/derivation/reset14/separation|modulus divisible by 14]].
  This still holds with a fixed total residue-affine recoding of
  the positive input and errors on a set of natural density zero.
* The [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|reset map at 15]]
  sends $1\bmod15$ to 1 and strictly increases every other input.
  Thus $H(T)$ and $I(T)$ partition the positive integers. There are
  fixed integers $A,B,C,D_0$ with $B,C>0$ and $D_0>1$ such that
  $n_j=A+B3^{C D_0^j}>1$ for $j\ge0$. The
  [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|indices reaching 1]]
  form a $\Sigma^0_1$-complete set of noncomputable natural density.
* The [[theory/models_computation/L14001_small_universal_maps/derivation/reach_one|reset map at 18]]
  divides multiples of 18 by 18 and resets $1\bmod18$. Every other
  class has an integer affine rule sending each input to a strictly
  larger multiple of 18. Replacing reset by identity preserves the
  conclusion about $I(T)$. The modulus 36 example also works as a
  presentation modulo 396.
* For the seven main reset tables, write $z=n-1$ and stop on entry to the
  reset residue. With total computable encodings of program and input
  and a total computable decoder of the final $z$, each stopped table
  computes every unary partial computable function and runs forever
  on undefined inputs.
* For each $D\in\{15,18,22\}$ a fixed map has $\Pi^0_1$-complete $I(T)$.
  It divides multiples of $D$ by $D$. Every other rule has integer
  coefficients and positive slope and sends each input to a strictly
  larger multiple of $D$.
  In the [[theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair|cyclic map at 15]],
  $H(T)=\{15^j:j\ge0\}$. The halt progression consists of the
  positive integers $y$ satisfying $y\equiv1\bmod3$ and
  $y\equiv o_H-5^{h_H}3^{-x}\bmod 5^{h_H+1}$. Its members lie on
  distinct cycles of least period $2(N+1)$.
  At 18 the [[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|six-control map]]
  gives halt progression $131\bmod162$ with least period $a+3$.
  A [[theory/models_computation/L14001_small_universal_maps/derivation/six_cycle|second map at 18]] gives
  $115\bmod162$ with least period six. At
  [[theory/models_computation/L14001_small_universal_maps/derivation/shared_row|22]] the progression is
  $235\bmod242$ with least period $L+3$. Each table fixes
  its constants. In each case, reaching the progression and having
  that least eventual period are each $\Sigma^0_1$-complete. Stopping
  at the first visit computes every unary partial computable
  function with total computable input
  encoding and output decoding.
* At modulus 28 a fixed map with strictly positive slopes has
  $\Pi^0_1$-complete $I(T)$. The seeds of least eventual period
  five form a $\Sigma^0_1$-complete set.

Each displayed total map has least affine modulus the one used in
its construction.

## What it says

At 10 a [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|rotating base-five word]] uses three operations.
A digit 1 advances the word and increments a counter. The
placement of the 1s controls how much the counter changes between
instructions. The [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|ten rules]] use one multiplication
for both floor operations, once on a short overrun and twice on
a long one. An exact subtraction selects the reset.

At 12 the [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/word|base-four program]] uses a carry to
distinguish two requests. One digit now suffices. Its four values
fit in a single column of the table. The A helper serves both
entry to the subtraction loop and return from an overrun. Powers
of 2 can enter at the A row and powers of 3 at the last turn
of the division-by-four loop.

At 14 the [[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|rotating program]] stores the finite control
in a marked binary word. Three low bits select halving, a rotation
or one of two floor operations. The scalar table reads the bits
one at a time. One transfer loop serves all four paths. Only the
terminal subtraction on the A path ends exactly at zero.

The reset map at 15 gives two transfer loops the same decrement.
Each finishes by taking one turn of the other loop. Their outputs
now use the same exit, leaving one residue free for the reset.
The remaining rules all have slopes greater than one. A translation
makes each of them increase even the smallest input in its class.

The cyclic map at 15 uses the rows differently. Two transitions
through residues 13 and 1 undo each other after division. An ordinary
computation does work between them. A halt skips that work and closes
a cycle. Each such cycle contains just one member of the halt
progression, so there are infinitely many cycles.

To reach 1 at 18, use row 15 both to run a loop and to leave the
halving control. The number of divisions that follow distinguishes
the two uses. This frees row 1 to reset the state to 1. A stop just
before that step preserves the answer.

For a simpler divergence proof at 18, read the
[[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|six-control construction]].
Keeping five times the working value lets one subtraction loop handle
two operations. The [[research/models_computation/compact_guard_program|compact example]] stores
3,722 instructions in a single 78,875-bit integer.

The two-letter program stores a whole finite instruction list in a
coefficient. A shared rule removes extra factors from the scalar updates.
This answers the request for a construction below 396 in the
[[research/models_computation/immortal_tag_configurations_l19/doors/minimal_programmable_extension/_index|question about programmable extensions]].
The [[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/_index|offset simulation bound]]
concerns a more restrictive encoding with a prescribed step structure.

## What it does not give

Whether a smaller modulus works with some other computable encoding
remains open here. The densities at 14 and 15 concern indices of the
specified sequences. The density among all starting
integers is unresolved here. At 18 the reset proof allows other
cycles outside the encoded inputs. The positive-slope constructions
with halt cycles at 18, 22 and 28 give no hardness result for
reaching 1. Reading the output of the cyclic versions at 18 and 22
uses finer moduli 162 and 242 respectively. There is no
claim about small coefficients, the relatively prime case or the
ordinary Collatz map.

## Standing

Tier 0. The [[research/models_computation/small_residue_machines|report on the source constructions]] identifies
the two-letter simulations and the guarded interface. The working
authors and their models are unspecified. Separate GPT-6 readers
examined the 18, 22, 28, 35 and 36 constructions independently of the
card author, including the addressing conditions and exceptional rows.
Three further readers examined the reset construction at 18, covering
the program, the shared exit and the reductions. Three GPT-6 readers
examined the program, parameter choices, exceptional transfers and
marker equations of the cyclic map at 15. Independence from the
source authors is unknown. These readings are not verification
records. The reset proofs at 10, 12, 14 and 15 are author-recorded.
At 10 the working notes give the placement, scalar rules, power
entries and full-set obstruction. The card extends the stopped
decoder to these rows.
At 12 the table, the base-four program and the two power entries
adapt the working notes. The card extends the output decoder
and the two-prime obstruction to the main table.
At 14 the program and table adapt the working notes. The card
author added the stopped decoder using a further prime and the
density calculation for the sequence indices.

The card author derived the common guarded program and the reductions.
The calculations at 15, 18 and 22 adapt the working notes and
their tables, adding first-visit arguments to recover output. The
cyclic map at 15 uses even multipliers and offsets to control the
preimages of 1. The reset map at 15 uses the unary source and
repetition argument of the working notes. Its output decoder
recovers the input from the final register and uses the last
state to bound the simulation. The proof is independent of the
particular sixteen-guard interpreter from the notes.

**Dependency roles.** The proof starts from a universal interpreter
in the definition of computability, implements its tape operations
and adds a clock. Only the separate 3,722-instruction example uses
the external sixteen-guard interpreter for universality. No other
claim is assumed.

## How to verify

Run the [[theory/models_computation/L14001_small_universal_maps/evidence/_index|row and trajectory checks]].
At 10 follow the two skipped increments and the repair on a failed
second test. Check the counts of short and long jumps, the budgets
at both ends of each path and the two uses of the helper. Verify
both power inputs against the same translation.
At 12 verify the slot alignment and the surplus correction. Check
both uses of the A helper. For each power entry check both marker
precisions and the congruences on the common translation.
At 14 check the two switches in the rotating word, the paths between
labels and the terminal signal. Follow the markers at 2 and 7 through
the common transfer and verify that the output prime divides no slope
numerator or denominator. For the modulus bound compare the two
families of progressions at the initial visit and the first H exit.
For the reset at 15 compare the two expressions for the common
center. Follow the extra turn of the opposite loop, then check
the cancellation of the marker over the repeated computations.
For the cyclic map at 15 follow the five J remainders, the E projections
and the last digit of the stop transfer. Check why neither inverse
rule can land on a power of 15.
Check the word endpoints and the parity of targets for the even
address moduli. For the reset at 18 check the two division counts
after row 15 and the output before row 1. For the six-control map
with halt cycles check the two ways of entering
H and the three uses of row 9. For the six-cycle map check the changes
in the number of divisions after rows 3, 6 and 9. Compare an ordinary F exit with the six-cycle.
At 22 follow the three subtractions past zero through
row 11. Compare the first E step after an ordinary halving with the
return on the halt progression. At 28 trace the odd final return
through the five steps of the halt cycle. At 35 distinguish the single division in the failure
case from an ordinary return. At 36 check the quotient phase on the
last odd return.

## Roadmap

The [[theory/models_computation/L14001_small_universal_maps/_proof|proof and its derivations]] establish all clauses.
