---
name: theory/g1_tower/L3169_finite_binary_pattern_drift/_proof
desc: "Finite-pattern averages, periodic unit words, and the all-width lower drift bound."
tags: []
sources: []
created: 2026-10-26T16:47:02Z
updated: 2026-10-26T16:47:02Z
---

# theory/g1_tower/L3169_finite_binary_pattern_drift/_proof

***

Let T be the positive shortcut 3x+1 map. Fix a width r>=1 and real weights w_u on binary words u of length r. Read
the canonical finite binary expansion of n from its least significant end,
starting with r-1 zero bits and appending r-1 zero bits at the top. Let C_w(n)
be the sum of the weights of the resulting successive length-r windows.
Allow in addition arbitrary bounded functions of a fixed number of low bits
and a fixed number of leading bits. Denote the resulting function by F(n),
and assume F is bounded below on positive integers. The weights need not be
nonnegative.

**Author-derived statement.** If, for some finite s and real p,


```text
F(Tn)-F(n) <= p-1 whenever v2(n+1)>=s,                (B2)
```

then p>=1. Thus this entire finite-pattern class cannot supply even the
negative-deep-step part of the global supplier in the
[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/_index|whole-target sketch]].

Write


```text
a=w_(11...1),       mu=2^(-r) sum_u w_u,
alpha=log2(3).
```

The elementary word averages used below are included explicitly, since the
claim is an all-width assertion rather than an extrapolation from the LP.

**Stage 1.** For a uniform odd integer below 2^L, every window away from the two ends
is uniform. Passing between a fixed-length word and the canonical word
costs only O(1) in expectation: the expected number of extra leading zeros
is bounded. Hence E F(n)=mu L+O(1), and boundedness below implies mu>=0.

**Stage 2.** Take D sufficiently larger than r, the endpoint widths and s. For all
sufficiently large odd m,


```text
F(2^D m-1)=D a+Psi(m),
```

with Psi independent of D. Inserting one additional low one changes
exactly one all-one window; neither endpoint correction changes. Also
Psi(m)=C_w(m-1)+O(1), with the error bounded uniformly in m. Since
T(2^D m-1)=2^(D-1)3m-1, (B2) gives


```text
Psi(3m)-Psi(m)<=a+p-1.                             (B3)
```

**Stage 3.** Let P_l=2*3^(l-1), and take N through multiples of P_l. The odd integer
m=(2^N-1)/3^l has a periodic binary bulk. Let A_l be its mean window
weight, and put A_0=a. Applying (B3) and then letting N tend to infinity
gives A_(l-1)<=A_l. The element 2 generates every unit modulo 3^l:
its order is P_l, by induction from v3(2^(2*3^j)-1)=j+1. During binary
long division of 1/3^l, its remainders therefore run through exactly the
units. The frequencies of r-bit blocks tend to 2^(-r), since the units
are uniformly distributed in any fixed subdivision of [0,3^l).
Reversing the reading direction preserves this uniform limit. Thus


```text
A_l -> mu,             a<=mu.                     (B4)
```

**Stage 4.** Iterate (B3) J times and average over odd m<2^L. For fixed A=3^J,
multiplication by A permutes the odd residues modulo 2^L. Therefore the
entire low-L window-count average of Am-1 is exactly the average of m-1.
Its upper quotient floor((Am-1)/2^L) tends to the uniform distribution
on 0,...,A-1 as L tends to infinity. The junction windows and endpoint
corrections cost a bounded amount independent of A. The event with zero
upper quotient also has bounded expected canonical-word correction.
Finally, for q uniform on 0,...,A-1,


```text
E C_w(q)=mu log2 A+O_r,w(1),
```

uniformly in A: at window position i the error from complete periods
is O(2^(i+r)/A), whose sum below the top r positions is bounded; the
top positions and the canonical-length correction also cost O(1).
Consequently


```text
J(a+p-1) >= alpha J mu-O(1).
```

First L tends to infinity for each fixed J, then J tends to infinity.
It follows that p>=1+alpha mu-a>=1+(alpha-1)mu>=1.

This proves the statement. It uses actual finite positive integers with
arbitrarily long periodic interiors and their genuine shortcut steps. It
does not use a stationary probability law for a hypothetical Collatz orbit.
