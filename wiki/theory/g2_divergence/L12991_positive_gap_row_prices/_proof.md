---
name: theory/g2_divergence/L12991_positive_gap_row_prices/_proof
title: "Proof of L12991"
desc: "Complete author-recorded argument for L12991, with its precise scope."
tags: []
sources: []
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:21:54Z
---

# Proof of L12991

***

For the positive gap, the original row is

    prim(3^s_t, C_t-2^t n).

Its evaluation divided by its leading coefficient is q_t. Transport to t
and use 2^t X_t=3^s_t n+C_t to obtain(1,-n). At u its value is
3^O d_t/2^L; the new row's value is d_u. Their primitive comparison tuple is

    (3^O d_t,-2^L d_u,K)/G.

The non6 part of G is exactly g0. The non6 product of the tuple is
Omega non6(K)/g0, while the common scalar converting it to the two values
is G/2^L. The claimed price follows from
[[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988's complete primitive price identity]]. The old value's
denominator is2^L/gcd(d_t,2^L), because3^O is odd. The new leading is1.
The reduced ratio q_u/q_t=2^L d_u/(3^O d_t) has denominator core
non6(d_t)/g0, which divides the incoming core. For a one-step transition
K=n+1 at an odd step and K=-n at an even step; this follows directly from
the shortcut recurrence. Positivity comes from X_t>n, for example on a
least divergent H2 source. That hypothesis supplies no small price.

For a periodic center put Delta=3^s-2^t>0 and g=gcd(Delta,C_t).
The original(A,B)=(Delta/g,C_t/g) is fixed by its own complete transport:

    prim(2^t A, 3^s B-A C_t)=(A,B).

Its positive evaluation E=An+B equals2^t(X_t-n)/g. Since Delta is prime
to6, g is prime to6 and A is prime to6. If P_t=3^s/2^t tends to infinity
and c_t=C_t/3^s is bounded, q=E/A=n+c_t/(1-1/P_t) is uniformly bounded
above by some Q for all sufficiently large t. Divisibility by2^t and
positivity give E>=2^t, hence A>=2^t/Q. Combining this with
X_t+1<=(3/2)^t(n+1) proves the leading lower bound.

In the stated divergent case, bounded c_t and X_t=P_t(n+c_t) imply
P_t->infinity. Finally q is reduced, its denominator A is prime to6, and
multiplication by powers of2 and3 does not alter that non6 denominator.
This rules out this own-cut family at a fixed leading body. It does not
rule out using different cuts, different centers, or other source rows.
