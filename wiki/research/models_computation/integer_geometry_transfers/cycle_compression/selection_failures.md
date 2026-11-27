---
name: research/models_computation/integer_geometry_transfers/cycle_compression/selection_failures
title: "Selection failures and tested repairs"
desc: "Exact first tests, successful finite gadgets and failed scalable extensions, native controls, and the remaining integer-only selection problem."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Selection failures and tested repairs

***

The remaining input is a source-dependent selection theorem on one
complete positive integer cycle. It must choose a shorter positive word
whose **entire** conductor divides its numerator and must come with
terminal recovery. A rational-domain counterexample defeats only its
stated extension; it is not a proof that every integer-only selection
is impossible.

## Complete short-block calibration

Every cyclic partition into blocks of lengths 2 or 3, and every replacement
of each block by a word of length 1 or 2, is tested on these complete
cycles. All corrections are solved jointly over exact rationals, all
branch parities are checked, and actual least periods are used.

| map | start | word | partition/replacement pairs |
| --- | --- | --- | ---: |
| 3x+1 | 5/7 | 1100 | 72 |
| 3x+1 | 19/5 | 11100 | 180 |
| 3x+1 | 19/37 | 111000 | 540 |
| 3x+1 | 1 | 10 | 12 |
| 3x-1 | 5 | 110 | 18 |
| 3x-1 | 17 | 11110111000 | 99792 |
| 5x+1 | 13 | 1110000 | 1512 |
| 5x+1 | 17 | 1100100 | 1512 |

The rational examples through \(5/7,19/37\) calibrate the terminal
fibers in the
[[research/models_computation/integer_geometry_transfers/folding|folding account]].
The only nonterminal, denominator-dividing strict descent among the
three nonterminal \(3x+1\) calibrations is the \(19/5\) cycle to the
\(1/5\) cycle. For example \(111|00\to00|1\) gives initial target
\(4/5\), corrections \(-3,-15\), and displayed word \(001\).
Its counts \((3,1)\) fail the integer product bound.

All four native integer controls have strict terminal outputs. The
signed 17-cycle also maps via
\(11|11|01|11|000\to0|1|1|0|11\) to \(011011\), with actual least
period 3 rather than displayed length 6. The corrections are
\(-7,-32,-75,-51,-131\). Thus a parameter-independent decoder
would prove too much. Requiring all corrections in \(21\mathbb Z\)
leaves no positive strict survivor on any of the eight calibrations;
the [[theory/models_computation/L5871_cyclic_boundary_terminal_decoder/_index|modulo-21 decoder]]
does not supply its own selection hypothesis.

## Odd and negative-fixed-block deletion

Deleting one odd letter from a nonterminal integer source gives
\[
 z+1=\frac{D(x+1)}{2D'},\qquad
 D'=2^{n-1}-3^{k-1},\quad \gcd(D,D')=1.
\]
It is integral exactly when \(2D'\mid x+1\); then \(z=qD-1\ge4\).
Positivity, strict period decrease, and terminal recovery are settled.
The missing part is the phase in this exact residue class.

For a word starting with 1, the largest numerator in a count cell is
\[
 B_{\max}=3^{k-1}+2^{n-k+1}(3^{k-1}-2^{k-1}).
\]
Moving any later 1 rightward through a neighboring zero increases the
numerator, proving the bound. The inequality
\(B_{\max}<D(2D'-1)\) excludes the selector in all 557 nonunit
integer-feasible cells through length 90. This finite statement is not
extrapolated to unbounded counts.

For a run \(1^r\), \(r<k\), put \(u=(x+1)/2^r\),
\(D'=2^{n-r}-3^{k-r}\), \(g=\gcd(D,D')\).
Then \(z+1=Du/D'\), and integrality requires \(D'/g\mid u\).
The same numerator maximization gives
\[
 B_{\max}=3^{k-r}(3^r-2^r)
      +2^{n-k+r}(3^{k-r}-2^{k-r}).
\]
Among all 84036 count/run triples through length 150, the bound
excludes an integral source with positive integral output. The simple
test \(u<D'/g\) has only \((n,k,r)=(5,3,2),(8,5,4)\) as exceptions;
their upper bounds are \(9/5,21/13\), respectively, and \(u=1\)
would give zero.

The
[[theory/models_computation/L5870_negative_fixed_block_deletion/_index|negative-fixed-block criterion and primitive terminal decoder]]
extend the operation to all rotations of \(1,110,11110111000\).
For any tested power \(X\), length \(a\), one count \(b\), fixed
point \(h\), the exact prefix bound is
\[
 B_{\max}=3^{k-b}B(X)
       +2^{n-k+b}(3^{k-b}-2^{k-b}),\qquad
 u\le\frac{B_{\max}-hD}{2^aD}.
\]
Integral positivity requires
\[
 u\ge(D'/g)\left(\left\lfloor\frac{-h}{D/g}\right\rfloor+1\right).
\]
For counts through 90, the bound excludes 67360 of 67363 compatible
prefix/power choices. The other three have counts \((8,5)\) and
prefix \(110,101,011\); all ten suffixes for each have denominator
5 and are nonintegral. Every occurrence and permitted power was
also tested on the complete calibration cycles. Positive integer
outputs on the nonterminal \(3x+1\) rational calibrations occur
only at two terminal deletions from the \(19/5\) cycle. They do
not violate the decoder, whose source premise is integrality.

## The finite distributed gadget and its two lifts

Deleting odd letters preserves positivity and every old occurrence
of 00. Such an integral output is nonterminal. For words with
isolated zeros, this decoder need not apply: \(11010\), through
\(23/5\), can lose either initial odd letter to give terminal \(1010\).
All odd subsets of the calibration words and two longer words
\((110)^8 100\) and \(11101100110110110111000\) are tested.
The small search through length 18, restricted to possible shared
denominators, finds no nonintegral live transfer among 9339 primitive
strictly feasible source necklaces and 191802 eligible subsets.
That filter does not enumerate all integral terminal fibers.

The 27-letter word \(A=(110)^8 100\) does have six live
denominator-dividing outputs. One is \(A\to u^2\), with
\(u=1101101000\), \(x(u)=29/71\), actual least period 10.
Both explicit extensions of this surviving gadget were tested:

- \(W_t=A u^{t-2}\to u^t\) works at \(t=2,3\). Every \(t\ge4\)
  violates \(2^n\le(10/3)^k\), since counts are
  \((10t+7,5t+7)\), the inequality already fails at 4, and its
  left/right ratio multiplies by \(2^{10}3^5/10^5>1\).
  At \(t=55\) the rational transfer itself fails: source numerator
  cancels its factor 71 while the target still has denominator 71.
- Scaling the number of \(A\) blocks as well encounters
  [[theory/models_computation/L5872_balanced_deletion_prime_obstruction/_index|the exact 1819-step prime-cancellation obstruction]].
  It rejects every nonempty atomic batch and every balanced odd-deletion
  subset on that source, despite its minimum exceeding 18.

This follows the successful first gadget through its proposed
generalizations; neither an isolated success nor an isolated failure
is treated as a general selection theorem.

## Rearrangement and interval covering

The
[[theory/models_computation/L5873_integral_local_swap_rigidity/_index|local-swap criterion]]
shows that swaps of blocks of length at most three cannot change a
whole integral word when its conductor exceeds 171. Larger simultaneous
swaps are outside that theorem and still owe full numerator divisibility.

The two-template language generated by \(A,u\) can itself contain no
positive integer cycle, by the interval/parity-cylinder argument in
[[theory/models_computation/L5872_balanced_deletion_prime_obstruction/_index|L5872]].
Trying to cover general cycles by proper contracting blocks fails
already in counts \((27,17)\): every proper positive-conductor pair
\((a,b)\), \(a\le26\), satisfies \(8b\le5a\). A partition would
force \(136\le135\). The exact check includes all 234 pairs,
including zero-one-count blocks. The smaller \((5,3)\) cell has
the analogous obstruction.

Contraction alone does not imply integer descent. The literal
27-step path from 165 to 167 has word
\(100011111010110111011110100\), 17 ones, conductor 5077565,
and fixed point \(1106233681/5077565>165\); 165 is the least
positive integer in its parity cylinder. Its first coefficient dip,
however, is at step 2 and already decreases to 124.

The first-dip repair therefore asks for
\((2^j-3^a)r_*>B\) at the least positive parity-class representative
\(r_*>1\), for every first coefficient dip. This is the existing
[[theory/models_computation/L22_sigma_chi_agreement/_index|coefficient-stopping agreement question]],
also identified with the same counterexample in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/integer_return_lifts|integer-return account]].
It is an open first-passage input, not a new cycle-compression selector.
For native \(5x+1\), both cycles through 13 and 17 first dip at step 7
and return to their starting values, so the coefficient-3 hypothesis
cannot be dropped.

The exact remaining link is simultaneous integer selection together
with a decoder for that selection. It is unknown on hypothetical
nonterminal integer cycles. A new selector could reuse the retained
decoders, but no such construction follows from the tested operations.
