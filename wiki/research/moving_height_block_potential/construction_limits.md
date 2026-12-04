---
name: research/moving_height_block_potential/construction_limits
desc: |
  Exact limits of fixed periodic shadows, finite-state obstructions, source reindexing and bounded-ratio rank arguments.
tags: []
sources: []
created: 2026-10-28T06:35:00Z
updated: 2026-10-28T06:35:00Z
---

# research/moving_height_block_potential/construction_limits

***

These author-recorded arguments delimit proposed obstructions to the
[[research/moving_height_block_potential/_index|native block-potential construction]].
They neither supply nor rule out an all-height certificate.

## Native families and symbolic cost

Within an inhabited first-block insertion family all members have the same
first endpoint and later boundaries. Its least positive original is the
hardest threshold: a common boundary below it is below every larger member.
This is an exact reindexing of native originals. It supplies no lower bound
on the cost of symbolic manipulation or inverse search. Uniqueness of a
source residue for a full word likewise says nothing about the cost of
excluding a whole parameter family. The
[[theory/models_computation/moving_height_blocks/L9742_source_interval_cover/_index|source-window construction]]
is a concrete exact operation on this data.

## Fixed periodic rational shadows

For a shortcut word of length L with tau odd steps write its affine action
as (3^tau n+C)/2^L. Put D=2^L-3^tau and p=C/D. If a positive integer
x differs from p and shadows r repetitions, its integer endpoint y satisfies

\[
 2^{rL}(Dy-C)=3^{r\tau}(Dx-C).
\]

The right multiplier is odd, so 2^(rL) divides the nonzero integer Dx-C.
Consequently rL<=log2(|D|x+C). For a fixed word this bounds the forced
bits by log2 x+O(L). It does not rule out periods growing with source height
or a different continuation rule. The actual integer cycle case x=p is
excluded by the nonzero-integer hypothesis. It cannot be excluded from a
control test by applying this bound.

The first h shortcut parities in an odd height-h binade have one fixed odd
bit and h-1 uniform bits. The h+1-bit law is not fully uniform: at h=2,
the sources 5 and 7 give 100 and 111, only two of four words starting in 1.
The sufficient first-block certificate therefore gives a binomial upper
bound on the exceptional set, as the
[[research/moving_height_block_potential/model_limits|model-limit note derives]],
not a matching lower bound or an exact exponential density for native
non-descent. Rounded and truncated model computations do not prove D16
false or any larger finite block bound true.

## What a finite abstraction would have to mean

A finite graph without numerical registers, finitely many formulas over
unbounded integer registers, and a partition by exact future properties are
different mathematical objects. The
[[theory/models_computation/moving_height_blocks/L9735_prefix_interval_counterplay/_index|residual carry-interval counterplay]]
refutes only its specified relaxation.

On stopped states (x,y), keep the original x fixed and stop when y<x.
For a fixed horizon J label a state by its exact first payment time
0,...,J, or overflow if payment does not occur through J. Membership is
decidable by J finite native blocks. Every positive finite label r moves to
r-1. This is an exact finite partition for that property. Proving that the
initial diagonal (x,x) never has overflow is D_J again; the partition is
not an efficient certificate. Its existence shows why equivalence to D_J
alone cannot forbid every finite property-relevant compression.

There is a narrower obstruction for unrestricted states. At threshold x=3,
[[theory/models_computation/moving_height_blocks/L9741_native_block_image/_index|native image surjectivity]]
and insertion allow arbitrarily long finite unpaid paths. Start with an odd
endpoint greater than 1 and not divisible by 3. Choose a larger preimage,
also not divisible by 3, and repeat. The first insertion family
4^m y+(4^m-1)/3 has residues y+m modulo 3, so the latter restriction can
always be met. All endpoints exceed the fixed threshold. A finite graph
sound for all these unrestricted states must contain an unpaid directed
cycle. Only conditional on Collatz would that graph cycle fail to be an
infinite integer trajectory. This does not concern just the unpaid states
reachable from the initial diagonal within sixteen boundaries, and it omits
the numerical guards allowed in a piecewise rational certificate.

## A bounded-ratio rank need not bound ordinary descent time

On positive odd integers define F(1)=1. Within 2^k<n<2^(k+1), let
F(n)=n+2 except at n=2^(k+1)-1, where F(n)=1. Set Phi(1)=1 and
Phi(n)=3*2^k-n otherwise. Then n/2<Phi(n)<2n and Phi strictly decreases
on every nontrivial edge. The source 2^k+1 first falls below itself after
2^(k-1) edges. Thus a rank within bounded ratio of the ordinary value does
not, in general, give a fixed ordinary descent horizon.

This terminating map is a counterexample to that inference, not a Collatz
counterexample or a potential for the native B. The
[[theory/models_computation/moving_height_blocks/L9748_boundary_clock_bound/_index|logarithmic shortcut-time bound for fixed B horizons]]
concerns that particular clock. A different rank for B needs its own exact
transfer and termination argument; the clock bound does not exclude it.

No argument here constructs a uniform rational piecewise ranking on the
native source/carry domain, and no argument here rules out all such rankings.
That construction remains open at the exact source guards and endpoint
coverage identified in the sketch.
