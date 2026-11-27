---
name: theory/g0_cycles/L2668_virtual_filter_descent/_proof
desc: "A virtual zero word isolates the fifth and gives full-prime-power admission plus a strict rank theorem for positive nonrotation filters."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2668_virtual_filter_descent/_proof

***

The virtual exponents f_i=e_i+h_(i+1)-h_i are the blocks 20 2^t.
Their ratios are one at Z and four elsewhere. The identity (Y+2)U=6W
is the three-case equality 2^e_i*2^h_(i+1)+2*2^h_i=6. Since A>K,
Y+2 is invertible over Q. The virtual states j_i=J_i/U_i are

```text
j_i=(3*x_i-b)/5 at i in Z,
j_i=(6*x_i-b)/5 otherwise.
```

Substitution in every virtual row proves this including the cyclic wrap.
Consequently 5J and (Y+2)J=6C are integral vectors derived from the one
actual integer source. If F(-2)/5 belongs to R, division by Y+2 gives
F=(Y+2)Q+5c with Q in R[Y] and c in R. Hence FJ=6QC+5cJ belongs
to R^K. Normalize the initial forcing power to one. The literal cycle
formula gives denominators dividing D; the cofactor formula gives
denominators prime to D. Therefore every target state is integral.
Positivity follows from b,D>0, and the positive-letter rows imply oddness.
This proves all prime powers at once, including period primes, with no
assumption that the forcing or cofactor is a unit in the cyclic algebra.

For positive coefficients, each target ratio is a weighted average of
one and four. Positive literalness forces it to be two or four. The
target ones are precisely the union of Z-s over supported shifts s.
Writing B=|Z| gives A=2K-2B, so this union has size exactly 2B.

Call a position a peak if it follows a second one. All source states
exceed b: the binary recurrence centered at b has nonnegative additions,
one positive addition, and product slope less than one. Virtual peaks
are at most H=(6M-b)/5. A nonpeak other than a second one follows a
two and is at most N=(9M+b)/10<M. A second one has the stronger bound
(2M-2b)/5<N. If the preceding target ratio is two, its preceding
zero-shift weight w satisfies 2=w+4(1-w), so w=2/3. At the current
phase the peak weight is w/2=1/3. If there was no preceding zero, the
peak weight is zero. Every target state is therefore at most N or

```text
(H+2N)/3=M.
```

A primitive actual integer orbit has distinct states. Equality requires
every peak contribution at the unique source maximum, and every nonpeak
contribution at its unique following down-step. Thus equality requires
two adjacent supported shifts. Literalness then fixes their coefficient
ratio, yielding a multiple of a shift of Y+2 and a rotation of the source.
Three distinct shifts or two nonadjacent shifts give strict inequality.
A monomial retains virtual zero rows and is not positive literal.
The target is binary with both letters, hence nonfixed, and has primitive
period at most K. The original-rank conclusion follows.

The [[research/g0_cycles/trace_integrality/segment_filters/virtual_filters|full virtual-source account]]
records the role of the actual source and the union law used in the
complete positive-cone computation. The sufficient localization condition
is not asserted necessary for individual cofactor cancellations.
