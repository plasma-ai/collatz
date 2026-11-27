---
name: theory/g2_divergence/native_remainder/L9150_finite_terminal_height/_proof
title: Proof of L9150
desc: Every legal prefix has an exponential terminal-height bound; positive integer lifts pay the complete prescribed prefix of one fixed positive rational counterexample.
tags: []
sources: []
created: 2026-10-28T13:20:00Z
updated: 2026-10-28T13:20:00Z
---

# Proof of L9150

***

Let the two affine deposits be $E,F$ for lengths $t,t-1$ and one counts
$O,V$. For a word of length $t$ with $O$ ones,

$$
0\le E\le3^O(2^{t-O}-1),\qquad E/2^t\le(3/2)^O.
$$

Moving all zeros first maximizes the deposit: exchanging 10 for 01
changes its local numerator deposit from 2 to 3 with unchanged slope;
any later branch multiplies the difference positively. The all-zero
prefix then has deposit $2^{t-O}-1$, followed by multiplication by
$3^O$. The same reasoning bounds $F$.

The initial source cancels from the terminal expression:

$$
w_t=-3^{V-O}(1/5+E/2^t)+F/2^{t-1}. \tag{1}
$$

The legal inverse construction gives denominator dividing
$5\cdot3^{\max(O-V,0)}$. If $O\ge V$, multiply (1) by
$5\cdot3^{O-V}$. Its numerator is a difference of two nonnegative
quantities bounded by $1+5(3/2)^O$ and $5\cdot3^O/2^V$.
Since $O\ge1$, both bounds and the denominator are at most
$5\cdot3^O$. If $V>O$, the denominator divides 5 and the corresponding
numerator bounds are $3^V(3^{-O}+5\cdot2^{-O})$ and $5(3/2)^V$,
both at most $5\cdot3^V$. Reduction can only decrease the height.
This proves the finite bound. In particular a fixed ordinary source
automatically pays $\operatorname{ht}(w_t)\le r^5$ through
$t\le\lfloor\log_3(r^5/5)\rfloor$.

For the rational control, numerator trajectories with denominator 5 are

$$
28\to 42\to 63\to 34\to 51\to 28,
\qquad14\to 21\to 13\to 9\to 7\to 6\to 9.
$$

The source cycle has three ones in five steps and the output cycle
one in three. At $t=15j+4$, direct counting gives
$K_t=4j+2$, $z_t=51/5$, and $Y_{t-1}=9/5$. Substitution in L9148's
definition yields the stated fraction. Its numerator is prime to
3 and 5, so its height tends to infinity. All unshifted states are
positive, but these are rational, not ordinary, originals.

An ordinary $r\ge4$ sharing $N$ source letters satisfies
$2^N\mid5r-28$ by the parity-cylinder congruence. For $N\ge4$ this
nonzero integer must be positive: its only possible negative value
for even $r\ge4$ is $-8$, which is not divisible by 16. Thus
$5r-28\ge2^N$ and $r>2^N/5$.
For $N\ge5$, $(32/3)^N\ge5^6$, so

$$
\operatorname{ht}(w_t)\le5\cdot3^N
\le(2^N/5)^5<r^5\qquad(t\le N).
$$

For $N\le4$, $5\cdot3^4<4^5$ suffices. The output prefix and its
terminal shadow depend only on the source prefix, so the rational and
ordinary shadows agree at all these precisions.

The nonzero fixed integral norm $5r-28$ is what pays these ordinary
lifts. An arbitrary aperiodic source has no such fixed norm supplied
here. Positivity, exact parities, and formal growth alone do not give
uniform compactness, as this very rational control shows.
