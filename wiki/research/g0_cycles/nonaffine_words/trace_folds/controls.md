---
name: research/g0_cycles/nonaffine_words/trace_folds/controls
desc: "Exact failures of chain existence, plus-factor rigidity, trace membership and integer-shift repair, with a primitive quarter-sum success."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/nonaffine_words/trace_folds/controls

All words and finite-cell inputs below are retained in the
[[research/g0_cycles/nonaffine_words/trace_folds/evidence/_index|exact evidence]].
The results distinguish ordinary integers (forcing 1), unit-rational
cycles, and native integer cycles at a changed forcing. None is a
counterexample to L526.

## A full cancelled plus factor without equal half-words

Take t=8, R=13 and

\[
 u=(1,1,1,1,3,2,1,3),\qquad v=(3,1,3,1,1,1,1,2).
\]

Here D=1631, E=14753, C(u)=9409, C(v)=38915, and
C(u)-C(v)=-2E. The concatenated source has D_s=24062143,
C_s=380524129 and gcd(D_s,C_s)=14753. Its unit-rational boundary
values are 25793/1631 and 22531/1631; its minimum is 5377/1631>3.
The full native integer source at forcing 1631 is

\[
\begin{split}
(&25793,39505,60073,90925,137203,51655,39149,59539,\\
 &22531,8653,13795,5377,8881,14137,22021,33847).
\end{split}
\]

Its actual period is 16. The missing ordinary cancellation is exactly
D: C(u)+C(v)=48324 has residue 1025 modulo 1631. Thus cancellation
of E, positive unit-rational minimum above 3, and primitivity do not
force equal half-words or ordinary admission.

At fixed (t,R), the smallest carry is 3^t-2^t; the largest is
3^(t-1)(1+2^(R-t+1))-2^R. To see the bounds, each prefix sum S_i
lies between i and R-t+i for i>=1. These bounds are achieved by putting
all excess exponent in the last or first letter. The width is

\[
 W=(2^{R-t+1}-2)(3^{t-1}-2^{t-1}).
\]

Since carries are odd, distinct carries congruent modulo E differ by
at least 2E. A bound W<2E would force equality, but for every t>=6
and 2^R>3^t,

\[
\begin{split}
 W-2E&=2^R((3/2)^{t-1}-3)-8\,3^{t-1}+2^t\\
 &>3^{t-1}(3(3/2)^{t-1}-17)+2^t>0.
\end{split}
\]

This rules out that particular uniform width argument. It does not rule
out a finer analysis of the joint carry set.

## Chains, exchanges and complete small failures

The word (1^9,7) has (K,A)=(10,16), D_s=6487 and C_s=58025.
Its unit-rational minimum is 58025/6487>3, yet no five-letter window
has total 8: every such total is 5 or 11. More generally a one-surplus
word (1^(K-1),A-K+1) has a t-window total t or A-K+t, neither R
when K=ht,A=hR,h>1 and R>t. Divisible counts do not supply a chain.

The native forcing-11 source (1,1,2,2,1,1,3,3) has counts (8,14)
and determinant 9823. Among all 1716 words of those counts, matching
the prefix-kernel multiset of any source anchor, modulo 9823 or the
reduced modulus 893, gives only its eight rotations. None has an
admitted half-piece.

The native forcing-59 source (1,1,1,1,1,5) has counts (6,10),
determinant 295 and no half-chain. Full-kernel matching gives just its
six rotations. Matching modulo 5 also admits the six rotations of
(1,1,3,1,3,1), with native phases (301,481,751,289,463,181).
These create exact-slope chains. However the six possible (3,5) carries
are 19,23,29,31,37,49, none divisible by 5. Chain creation therefore
does not supply an admitted half-target at forcing 59.

The kernel used here is the multiset of 2^S_i*3^(-i) modulo the
stated modulus, as in
[[theory/g0_cycles/L2812_kernel_multiset_transport/_index|kernel transport]].
These complete cells refute the corresponding forcing-independent
repairs; they are not ordinary-only impossibility theorems.

## Trace decoding, actual returns and offsets

At forcing 11 the half-carries 103,179 give H=141 and trace seed 33.
The decoder reaches a zero remainder before its fourth term; the actual
orbit is 33->55->11->11. At forcing 59 the half-pairs of the exchanged
word give H=25 or 5 and seeds 295 or 59; 295->59->59. Thus positive
odd trace integrality does not force prescribed-period membership or
a nonconstant actual return.

For the forcing-1631 source, H=12081 leaves final decoder remainder
4096. Its trace seed follows
12081->18937->29221->44647->33893->51655 and then the original
period-16 cycle. An actual transient does not improve this source's rank.

All integer offset repairs at the same shorter counts are exactly the
admitted words at those counts. Exhausting all 20 words at (4,7) with
forcing 11 and all six at (3,5) with forcing 59 gives none. At (8,13)
with forcing 1631, all 792 words are admitted because the forcing equals
the target determinant. That is changed-forcing payment, not ordinary
carry cancellation.

## A primitive quarter-sum and the repeated-presentation control

Take u=(1,2,1,1,3), v=(2,2,1,2,1), f=(1,1,1,1,4).
The carries are 287,557,211, with C(u)+C(v)=4C(f). At forcing
6487 the primitive source uv is

\[
 (212333,321743,242929,367637,554699,
 208823,158239,120301,183695,139393),
\]

and its quarter-sum target is the primitive five-cycle

\[
 (105289,161177,245009,370757,559379).
\]

The anchor is (212333+208823)/4=105289. Actual period falls from ten
to five while the maximum rises from 554699 to 559379. The normalized
target denominator is 13. This is a genuine native construction and an
original-rank comparison, but not an ordinary target.

For p=186793, the doubled word (1,1,1,2,3)^2 at forcing 13p
decodes to the same primitive five-cycle p*(227,347,527,797,601).
The presented target determinant is 13*499 and its carry is 227*499;
only the repeated-word factor 499 cancels intrinsically. This tracing
operation alone lowers no actual period: the input already has period
five. The separate
[[theory/g0_cycles/L2815_prime_lower_cycle_batch_cost/_index|prime-source batch]]
starts with actual period fifteen and genuinely lowers it to five.

The retained 3x-1 cycles through 5 and 17, 5x+1 cycles through 13
and 17, negative unit cycles, and forcing-5 cycles are replayed with
their literal integer edges. Their primitive counts are coprime, so
the half-count construction excludes them from its domain, not from
existence. The multiplier-five defect of the common-prefix identity is
-4496. No exclusion carries unchanged to these controls.
