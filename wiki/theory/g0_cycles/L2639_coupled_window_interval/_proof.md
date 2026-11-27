---
name: theory/g0_cycles/L2639_coupled_window_interval/_proof
desc: "A proper source window has one common integer inverse-word parameter, an exact all-phase height interval, and a size-based pruning rule that preserves larger-maximum period descents. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2639_coupled_window_interval/_proof

***

Subtract the affine recurrences of two odd integer trajectories sharing
the prefix P. After t-1 rows,

```text
2^S (X_(t-1)-Y_(t-1)) = m^(t-1) (X_0-Y_0).
```

The left side is divisible by 2^(S+1), because both endpoint states
are odd. Since m is odd, X_0-Y_0=2^(S+1)q for an integer q. Propagating
this difference through each row gives Y_i=X_i-c_i*q. Conversely any
integer q gives odd integer states satisfying all prefix rows, since
each c_i is even and c_(i+1)=m*c_i/2^P_i. Positivity and the final
closing row are separate requirements, not consequences of the residue.

All-phase bounds 1<=Y_i<=M give exactly the stated intersection of
integer intervals. It contains zero, the actual source prefix. At the
last phase c_(t-1)=2*m^(t-1). If this exceeds M-1, subtracting or
adding any nonzero multiple to X_(t-1) leaves [1,M]. Thus only q=0
is possible. A closing row at q=0 would be

```text
m*X_(t-1)+b = 2^k*X_0 = 2^e_(j+t-1)*x_(j+t).
```

Both odd factors force k=e_(j+t-1), then X_0=x_(j+t), contradicting
the primitive source period because 0<t<K.

The final target row gives

```text
2^k = (C-2*m^t*q)/(X_0-2^(S+1)*q),
q = (2^k*X_0-C)/(2*(2^(S+k)-m^t)).
```

The full source affine row gives b*r=2^S*C-m^t*X_0. For an actual
positive integer closing anchor, b*r/(2^(S+k)-m^t)>=1, proving the
finite range on k. This rederives, for an odd multiplier m, the
[[theory/g0_cycles/L2634_free_closing_window/_index|free-closing-window
criterion]]; no existence of a successful k follows from its bound.

On the interval where its denominator is positive, the endpoint ratio
has derivative with numerator 2*b*r>0. An increasing rational function
need not take a power-of-two value at an integer q. Monotonicity is
therefore no candidate-existence argument.

The rank is ordered first by primitive odd period. A positive nonfixed
literal return after t<K rows lowers that first coordinate, whatever
its maximum. In particular negative q can produce Y_i>X_i for every
retained phase and still yield a valid descent. The source-height
pruning must not discard such targets. The retained period-18 control
has seventeen nonfixed proper-window returns; sixteen lie in the source
height box and one has a larger maximum. The evidence checks all of them.

For negative forcing the algebra and interval identity persist, but the
positive anchor has negative determinant: b*r<=2^(S+k)-m^t<0. The
control tests use this sign-correct range, preserving actual 3x-1
returns and their negative ordinary 3x+1 mirrors. None of these
calculations forces a closing candidate for an arbitrary positive
ordinary 3x+1 source.
