---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/periodic_continuations
title: Periodic continuations, canonical seeds and their limits
desc: "Fixed-seed repetition explains sparse Hankel gains. Exact canonical quotients and formal countermodels isolate the remaining pointwise height input."
tags: []
sources: []
created: 2026-10-24T23:20:58Z
updated: 2026-10-24T23:20:58Z
---

# Periodic continuations, canonical seeds and their limits

***

**Standing.** The exact identities and formal countermodels below have
author proofs. They do not settle the primitive-height supplier or L528.

## The same seed and periodic approximation

[[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019 gives original-seed periodic-continuation forms]].
For a prefix v and a following period u, it removes the full odd
content of `3^O Delta n+Delta C_v-2^a C_u` and loses no dyadic
precision. Agreement with vu^infinity through t bits, followed by a
mismatch, gives valuation exactly t. No ordinary integer lift is
refreshed in this statement.

The crude height bound is `2*3^(a+p)`. Agreement over k periods
would therefore give unbounded surplus if the score
`J=kp-p log_2 3-a log_2(3/2)` were unbounded. For an actual positive
divergent seed, [[theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing/_index|L1017's repetition argument instead bounds J by log_2(n+1)]].
To use this as a contradiction one needs a separate H2 supplier.
[[theory/g2_divergence/L1018_bounded_repetition_formal_h2/_index|L1018 refutes that supplier on formal H2 tapes]],
even with exponential multiplier growth and a convergent real deposit
series. Full odd content or another arithmetic estimate is still a
possible repair; no such estimate is supplied here.

## Sparse defects and a quantitative repair

Define the single infinite tape

```text
W=product_(j>=0) (110)^K_j 1110,
a_0=0, K_j=(a_j+4)^2, a_(j+1)=a_j+3K_j+4.
```

Its depths are at most three, every depth-three block start is pd,
and P grows exponentially. It is aperiodic because occurrences of
the marker 111 have unbounded separating gaps. During a 110 stretch
starting at a, the full-tape coefficients satisfy
`9(h_(t+4)-h_(t+3))=8(h_(t+1)-h_t)` whenever the increments stay
in that stretch. An infinite 110 continuation from a has Hankel
rank at most a+4: every later column is a combination of earlier
columns by this order-four recurrence. Prefix agreement therefore gives

```text
H_s(Z) identically zero if a_j+4<s and 2s-2<=a_j+3K_j.  (1)
```

The ratios of endpoints of these zero intervals tend to infinity.
Thus aperiodicity, DIV*, H2 and a global depth ceiling do not by
themselves bound relative gaps between nonzero leading Hankel orders.
The fixed-integer bound of L1017 escapes this obstruction: repetition
of 110 k times at time a gives
`2^(3k)<=x_a+5<=(3/2)^a(n+5)` on a divergent positive orbit.
The quadratic K_j violates this bound for every fixed n. This
particular formal tape consequently has no positive integer realizer.

Before the first marker, a=0 and K=16 give n+5, with first mismatch
at time 50. After it, a=52 and K=3136 give, after removing odd
content nine,

```text
A=5559060566555523=3^33,
B=26669402925934991.
```

This is the double-border form at base order 48 in the retained
minor witnesses. Its first mismatch is at 9462, so exact precision
is 9462 and its height bit length is 55. The score 9407 is checked
using the residue through 9463 bits. The smaller retained score 175
uses a certified lower bound of 230; it is not the exact valuation.
The all-stage repetition argument above, not this large finite score,
excludes a positive integer seed for the sparse source.

## Canonical endpoint quotients

For each map 3x+1, 3x-1 and 5x+1, let R_t in [0,2^t) be the
least seed residue of a word and let y be its endpoint. Both negative
integers and nonnegative integers are invariant under these maps.
Thus `0<=y<a^O_t`: otherwise the negative seed R_t-2^t would have
nonnegative endpoint y-a^O_t. Let
`rho_t=rep_(a^O_t)(b C_t 2^(-t))`, with rho_t=0 when O_t=0.
Then exactly

```text
y=rho_t,
n=R_t+k2^t  ==>  x_t=rho_t+k a^O_t,
floor(x_t/a^O_t)=floor(n/2^t),
R_(t+1)-R_t=2^t[omega_t XOR (rho_t mod 2)].             (2)
```

The two seed lifts have opposite next parity since a^O_t is odd.
Hence eventual self-generation `omega_t=rho_t mod 2` is exactly
eventual constancy of R_t, equivalent to a nonnegative integer seed.
For 3x+1 under DIV* this seed is positive, since zero has a bounded
all-even orbit. Excluding such a self-generated DIV*/H2 tape is
therefore equivalent to L528, not a weaker supplied theorem.

A residue being large says little about successive lattice minima:
R=2^T-1 has the fixed short pair (1,1), and
R=3^(-1) mod 2^T has the fixed pair (3,-1). These exact examples
refute an inference from residue size to balanced vector lengths.
They do not rule out source-dependent height estimates.

## Formal DIV* does not ensure a finite real shadow

Set `O_t=ceil(t log_3 2)` and omega_t=O_(t+1)-O_t. This can be
defined without rounded logarithms: 3^O_t is the least power of
three at least 2^t. Then `1<=P_t=3^O_t/2^t<3`. There is no 00
or 111, so depths are at most two and depth-two starts are cofinal
pd anchors. The odd seed sum contributes at least 1/6 per odd
position; odd positions have gaps at most two. Thus S_t tends to
infinity and DIV* holds. The even deposit sum contributes at least
1/3 per even position, with gaps at most three, so it also diverges.
The tape is aperiodic because log_3 2 is irrational and an eventually
periodic tape would have rational odd density.

The form 39n-829 on this source is a periodic-continuation form with
prefix length one, period eight and first mismatch at 26. Its root
829/39 is rational and not an integer. No positive integer realizer
or universal real convergence assertion is inferred. L785's
bounded-depth conclusion requires an actual divergent orbit; its
extra arithmetic hypothesis cannot be replaced by this formal tape.
