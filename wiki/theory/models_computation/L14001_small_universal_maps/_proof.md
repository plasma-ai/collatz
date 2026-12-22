---
name: theory/models_computation/L14001_small_universal_maps/_proof
desc: |
  Encode a fixed universal tape interpreter in a guarded register
  with a clock prime. Use the two-letter simulation to distinguish
  a cycle, a reset and an infinite run.
tags: []
sources: []
created: 2026-12-15T22:58:41Z
updated: 2026-12-17T20:40:35Z
---

# theory/models_computation/L14001_small_universal_maps/_proof

***

For the [[theory/models_computation/L14001_small_universal_maps/_index|claim]] we need one program with a complete
halting set, a readable output and unbounded states on infinite runs.
We construct it here. The size of its instruction list will affect the
coefficients of the affine maps but never the number of rows.

## A fixed source

Fix a universal Turing interpreter for unary partial computable
functions. It reads the natural number $x$ in unary, where $x$ codes a
program and its argument by a computable pairing. A successful run
leaves the head at the start of the unary answer with a blank delimiter.
These conventions cost only ordinary computable input and output
conversions. Its halting set is c.e.-complete since a program can halt
exactly when an enumeration first prints a specified number.

Use three counters, initially $(0,x,0)$. Store the head symbol in
finite control and the two halves of the tape in two stacks. Each
stack is a base-$b$ integer with the top digit least significant,
using one digit per tape symbol and zero for blank. Popping an empty
stack therefore reads a blank. Pushing digit $r$ sends $n$ to $bn+r$,
and popping returns $n\bmod b$ and leaves $\lfloor n/b\rfloor$.
For a push transfer $b$ units per unit to the empty third counter,
transfer back and add $r$. For a pop count units modulo $b$ in the
control, transferring one unit per complete group to the third counter,
then restore the quotient. Thus a move after writing pushes the written
symbol to one stack and pops the other. All loops use only increments
and conditional decrements with two exits.

To initialize, push $x$ copies of the unary symbol onto the right
stack by counting down the input counter, then pop the head symbol.
At a successful stop clear the left stack and count the unary symbols
into it, popping successive symbols from the right stack. In particular
we can take the first counter as the output counter.

Encode the counters by the exponents of $2,3,5$ in a positive integer
$N$, initially $3^x$. A guard at a fixed label tests $p\mid N$ and
either takes $uN/p$ or $wN$ with its respective next label.
For increment use $u=p^2,w=p$ with equal destinations. For conditional
decrement use $u=w=1$. Multiply the result of every guard by 103.
None of the tests or output valuations sees this prime. At step $s$
the register is at least $103^s$. At halt the answer is $v_2(N)$.

## Compilation and the reductions

The [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/_index|construction at 10]] uses the two counter moves of
the binary program below. In the [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|base-five word]] every
ordinary 1 also increments a counter. Sections 3 through 7 of the
construction prescribe the number of these digits between labels
and show that both counters suffice throughout each path. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|scalar rules]] implement the three operations. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/powers|two exponent searches]] enter the first increment loop
on powers of 5 and the division exit on powers of 2.

The [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/word|base-four program at 12]] uses the same virtual
machine and grid as the binary program below. One digit selects
the operation. The [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|scalar proof]] implements the program
and the [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/powers|two exponent searches]] start it on exact powers.
The two searches use one translation. A separate variant changes
the translation to accommodate a prescribed finite list of bases.

The [[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|rotating program at 14]] uses the same stack
simulation with counter primes starting at 7. The two virtual
moves add $(-1,3)$ and $(1,-1)$. The placement of the marked blocks
implements their success and failure branches. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|scalar table]] reads the three low bits of the program
state through residues modulo 14. Section 6 there gives a single
computable seed for each input $i$ by taking $j=7^i$.

The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|reset at 15]]
implements a unary counter program with one or two passes per
operation. A countdown repeats the same computation to cancel
the unknown marker contribution. Section 7 and the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|input proof]] give a single
computable seed per instance. The other constructions use two
passes per guard. The
[[theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair|inverse pair at 15]]
uses the same two actions as the tables at 18 with a larger block
size and a new address assignment. It stops directly at the final
guard boundary. All three tables at 18 use the program
in Section 1 of the [[theory/models_computation/L14001_small_universal_maps/derivation/six_cycle|six-cycle proof]].
The [[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|six-control implementation]]
combines two division loops. These two tables signal a halt with a cycle, as
do the [[theory/models_computation/L14001_small_universal_maps/derivation/shared_row|22-row table]] and the
[[theory/models_computation/L14001_small_universal_maps/derivation/cycle|28-row table]].
The [[theory/models_computation/L14001_small_universal_maps/derivation/_index|pass words]] change with the modulus.
The [[theory/models_computation/L14001_small_universal_maps/derivation/reach_one|third table at 18]]
and the [[theory/models_computation/L14001_small_universal_maps/derivation/reset|tables at 35 and 36]]
reach a dedicated residue. Each page specifies the seed as a computable
function of $N$, proves totality on every residue and identifies the
least modulus of its particular map. Only the seed varies.

In the main reset maps at 10, 12, 14 and 15 each step outside the reset class
strictly increases the integer. Hence every input that avoids 1 tends to
infinity. The marker argument makes the orbit reach the reset
class exactly on halting instances. This proves both hardness
claims and excludes every other cycle. For the maps at 10, 12 and 14 the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/separation|separation argument]] uses marker freedom at
two visits to force both prime divisors in any realization of
the same answers. At 12 this forces divisibility by 6. This step
uses the full sets of seeds.

For the remaining maps each simulated guard occupies finitely many
scalar steps. At guard boundaries the first data exponent is
$243100N+10$ for the cyclic map at 15,
$540N+10$ at 18, $30N+7$ at 22 and $60N+c$ at the other moduli. Hence an infinite run
has an unbounded subsequence of scalar states. A repeat in a deterministic
orbit gives an eventually periodic tail. Conversely, without a repeat
a positive-integer orbit visits every finite interval only finitely
often and tends to infinity. Waiting for a repeat therefore semidecides
the complement of divergence, and the simulation reduces nonhalting to
divergence. This proves $\Pi^0_1$-completeness, including the variants
where the dedicated residue fixes its input.

In the cyclic map at 15 each simulated halt has least period $2(N+1)$, where $N$
in this formula is the fixed number of divisions between the two
inverse rules. Section 9 of the same derivation shows that the only
seeds reaching 1 are the powers of 15, including 1.
At 18 the two simulated halt cycles have least periods $a+3$ and six.
At 22 and 28 they have least periods $L+3$ and five respectively.
For each fixed period $p$, search for $k$ with
$T^{k+p}(n)=T^k(n)$ and $T^{k+j}(n)\ne T^k(n)$ for every $0<j<p$.
This semidecides the exact least eventual period on arbitrary seeds.
Infinite computations diverge, giving $\Sigma^0_1$-completeness.

At 15 each cyclic halt reaches the progression $\mathcal H$ of Section 8
of the [[theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair|15-row construction]].
At 18 each cyclic halt reaches $131\bmod162$ in the six-control map and
$115\bmod162$ in the six-cycle map. At 22 it reaches $235\bmod242$.
Every point of the respective progression cycles, so the infinite
runs avoid it. Hence reaching it is also $\Sigma^0_1$-complete.
In each case the first visit recovers the register and hence the
answer $v_2(N)$ with a stopping test at the finer modulus.

With a reset, the raw integer $z=n-1$ becomes zero, which is fixed.
At 18 every represented state before the reset exceeds 1. Only
the terminal lookup selects row 1. At 35 and 36 no continuing
transition from a positive raw value can give zero.
Reaching 1 thus represents halting on the encoded seeds and is
semidecidable on all inputs. The same map of modulus 36 is affine
on each class modulo $396=11\cdot36$ by restriction.

Finally stop on entering the dedicated residue before applying its
rule. The decoders for the [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/_index|ten rows]] and the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|twelve rows]]
use the same method as [[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|Section 7 at 14]]. Each
puts the paired input in the valuation of the initial marker at a
prime coprime to every nonreset slope numerator and denominator.
At halt the known A center gives back that valuation. Strict growth
bounds a simulation of the interpreter by the stopped positive
integer, making the decoder total.
At 15 the [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|decoder]]
recovers the saved program and input from the first visit. The
strict increase bounds the number of simulated instructions by the
last positive state, giving a total decoding algorithm.
At 18 the [[theory/models_computation/L14001_small_universal_maps/derivation/reach_one|first visit to row 1]]
gives the working exponent from the valuation at 2, then the final
register from the valuation at 11. At 35 and 36 the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset|stop-value formula]] recovers $N$
and hence $v_2(N)$. On arbitrary malformed outputs return zero whenever
the power test fails, the recovered exponent is zero, the division
by 540 or 60 is inexact or the recovered register is nonpositive.
This is a total computable decoder. The input pairing followed by the seed
map is also total computable. Thus the stopped machines realize every
unary partial computable function, including nontermination off its
domain.
