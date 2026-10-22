---
name: theory/g1_tower/L840_post_support_pd_profile_completion/_proof
desc: |
  A padded congruence gives an odd ternary-unit profile; coprime
  inverse blocks place its suffix after all nonzero seed digits,
  and the endpoint bound settles every initial pd comparison.
tags: []
sources: []
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# theory/g1_tower/L840_post_support_pd_profile_completion/_proof

Use the notation in the
[[theory/g1_tower/L840_post_support_pd_profile_completion/_index|statement]].
Since the word begins with one, `O>=1`.

## A ternary-unit completion

If `a_0<...<a_(O-1)` are its one positions, then

```text
C=sum_(j=0)^(O-1) 2^(a_j) 3^(O-1-j),
0<C<2^L 3^O<2^M.
```

The first summand is odd and the others are even, so `C`
is odd. The odd unit `3^O` has an inverse modulo `2^M`;
hence `y_0` is odd and `0<y_0<2^M`. If three divides
`y_0`, it cannot divide `y_0+2^M`. The specified choice
of `y` is therefore positive, odd, prime to three, less
than `2^(M+1)`, and satisfies `3^O y+C=0 mod 2^M`.

Let `w=v 0^H`. For its prefix of length `i`, denote the
carry and one-count by `C_i,O_i`. Contributions from
letters after that prefix are divisible by `2^i`.
Reducing the final congruence and cancelling the odd
factor `3^(O-O_i)` gives

```text
3^(O_i)y+C_i=0 mod 2^i.
```

Thus `x_i=(3^(O_i)y+C_i)/2^i` is an integer for every
`i<=M`. At the next step, integrality says
`3^(w_i)x_i+w_i=0 mod 2`, which is equivalent to
`x_i=w_i mod 2`. Starting from `x_0=y`, induction
identifies these as the actual positive shortcut states.
In particular their parity prefix is exactly `w`.

The endpoint is `q=(3^O y+C)/2^M>0`. Also

```text
q<2*3^O+3^O/2^H<2*3^O+1.
```

Its integrality gives `q<=2*3^O`.

## Every later score is below the padded zero

For every positive integer `x`,

```text
T(x)+1 <= (3/2)(x+1),        2^d(x)<=x+1.
```

Consequently for `k>=0`,

```text
2^(3d(T^k q)-2k) <= (q+1)^3 (27/32)^k.
```

Since `q+1<=2*3^O+1<=3^(O+1)` and `H=3O+3`,

```text
2^(3d(T^k q)-2(H+k))
  <= (27/64)^(O+1) (27/32)^k < 1.
```

All positions from `L` through `M-1` have depth zero.
The displayed inequality bounds every score at `M+k`
strictly below the score at `L`. Hence every pd decision
through `L` is exactly its finite suffix-score decision.
The added zero terminates every initial run, so those
depths are `r_0,...,r_L`. In particular `L` is pd of
depth zero. No statement about the eventual orbit of
`q` is used.

## Backward blocks use only bounded exponents

For any positive odd `z` prime to three, choose
`e in {2,...,7}` so that

```text
z^-=(2^e z-1)/3
```

is also a positive odd integer prime to three. The
admissible exponents are exactly:

| `z mod 9` | admissible `e` |
| --- | --- |
| `1` | `2,4` |
| `2` | `3,7` |
| `4` | `2,6` |
| `5` | `3,5` |
| `7` | `4,6` |
| `8` | `5,7` |

The table follows by checking `2^e z=1 mod 3` and
`2^e z!=1 mod 9`; these are precisely integrality
and nondivisibility by three of the quotient. Positivity
holds because `e>=2` and `z>=1`; oddness follows because
the numerator and its divisor are odd.

Moreover

```text
3z^-+1=2^e z,
z^-+1=2*(2^(e-1)z+1)/3.
```

The second parenthesized quotient is an odd integer.
Thus `d(z^-)=1` exactly. The first shortcut step is
odd, the next `e-1` are even, and `T^e(z^-)=z`.
This proves all branch guards in the inverse block.

## Putting the entire profile after the binary support

Take the least positive integer `J` with `3^J>y`.
Iterate the preceding construction `J` times, starting
from `y`. Let `n` be the last predecessor and let
`s=e_1+...+e_J`. By composition `T^s(n)=y`.
Since each inverse step obeys the strict inequality
`z^-<2^e z/3`, one has

```text
0<n<2^s y/3^J<2^s.
```

Hence `bitlength(n)<=s`: every digit of `n` at or
above position `s` is zero. The target bound
`y<2^(M+1)<3^(M+1)` gives `J<=M+1`, so

```text
s<=7J<=7(M+1)<=28L+28.
```

Every state and every future state from time `s` is
identical to the corresponding state on the orbit of
`y`. Pd is defined solely by that future. Therefore
the certified depths and pd flags transfer with the
uniform shift by `s`, proving every claimed clause.

The prelude contains only depth-one odd-run starts,
and the profile has a later pd zero. Neither part is
asserted to meet a whole-tail depth floor. Varying the
profile or the prelude produces different natural
seeds; it does not certify H1 for any one of them.
