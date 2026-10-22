---
name: theory/g1_tower/L829_finite_pd_profile_completion/_proof
desc: |
  Positive integer realization of a finite pd profile, with a
  uniform endpoint bound controlling all later scores.
tags: []
sources: []
created: 2026-10-20T17:10:00Z
updated: 2026-10-20T17:10:00Z
---

# theory/g1_tower/L829_finite_pd_profile_completion/_proof

The
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|claim states the word and pd conventions]].
All powers in the proof are exact; a negative exponent denotes a
positive rational.

## Congruence and actual branches

Write `a_0<...<a_(O-1)` for the one positions of `v`.
The carry recurrence gives

```text
C = sum_(j=0)^(O-1) 2^(a_j) 3^(O-1-j),
0 < C < 2^L 3^O < 2^(L+3O) = 2^M.
```

For the middle bound, each `2^(a_j)<=2^(L-1)` and
`sum_(j=0)^(O-1) 3^j=(3^O-1)/2`.
The word starts with one, so `C` is odd. Since `3^O` is
invertible modulo `2^M`, the specified residue `n` exists,
is odd and nonzero, and satisfies `0<n<2^M`.

Let `w=v 0^H`. Its final carry and one-count are still `C,O`.
For every prefix of length `i<=M`, write its carry and one-count
as `C_i,O_i`. Reducing the final congruence modulo `2^i`
and cancelling the odd factor from the remaining letters yields

```text
3^(O_i)n+C_i = 0 (mod 2^i).
```

Thus all the affine prefix values
`x_i=(3^(O_i)n+C_i)/2^i` are integers. The congruence at
`i+1` gives

```text
3^(w_i)x_i+w_i = 0 (mod 2),
```

which is equivalent to `x_i=w_i (mod 2)`. Induction therefore
identifies every prescribed branch with the actual shortcut branch.
Positive integers remain positive under both branches.

At time `M` the actual value is
`q=(3^O*n+C)/2^M`. The preceding bounds imply
`0<q<3^O+1`. Integrality gives `1<=q<=3^O`.

## The infinite tail lies below the padded zero

For every positive integer `x`, both shortcut branches satisfy

```text
T(x)+1 <= (3/2)(x+1),
2^d(x) <= x+1.
```

Iterating and cubing gives, for every `k>=0`,

```text
2^(3d(T^k q)-2k) <= (q+1)^3 (27/32)^k.
```

Since `q+1<=2*3^O` and `H=3O`,

```text
2^(3d(T^k q)-2(H+k))
  <= 8 (27/64)^O (27/32)^k
  < 1.
```

The strict inequality holds for every `O>=3`, because
`8*27^3<64^3` and both ratios are less than one.
This is an estimate on every later actual state, with no assumption
of convergence and no finite lookahead substituted for the tail.

At the times `L,...,M-1`, all branches are even, so their depths
are zero. Their absolute scores `3d(x_i)-2i` are at most
`-2L`, with equality at `L`. The displayed estimate proves that
the scores at every time `M+k` are strictly below `-2L`.
Consequently the future maximum score from `L` is exactly `-2L`.

## The finite profile determines pd

The zero at time `L` terminates every one-run in the prefix, so
`d(T^i n)=r_i` for `0<=i<=L`. For any `p<=L`, all scores
after `L` are bounded above by the score already present at `L`.
The pd condition at `p` is therefore exactly

```text
3r_k-2k <= 3r_p-2p     for every p<=k<=L.
```

In particular `L` is pd of depth zero. Finally `O<=L` gives
`M=L+3O<=4L`; since `n<2^M`, the stated binary-length bound
follows.
