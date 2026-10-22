---
name: theory/g1_tower/L827_positive_anchor_backtrace_bound/_proof
desc: |
  Integrality of a positive-endpoint inverse word forces all branch
  guards. Transferring that integrality to beta gives an integer
  floor, which the positive carry turns into the back-trace bound.
tags: []
sources: []
created: 2026-10-20T15:15:00Z
updated: 2026-10-20T15:15:00Z
---

# theory/g1_tower/L827_positive_anchor_backtrace_bound/_proof

The precise statement and standing are on
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|L827's card]].
The empty word is allowed.

## Integer endpoints force actual branch guards

Let `p` have length `h`, one-count `a`, and carry `C_p`.
Suppose integers `z,y` satisfy

```text
3^a z+C_p=2^h y.                                      (1)
```

For `h>0`, the carry is odd exactly when the first letter of `p`
is one: the first letter contributes its bit times an odd power of
three, and every later contribution contains a factor of two.
Reducing (1) modulo two therefore forces the first letter to be
`z mod 2`. Apply that actual branch, substitute into (1), and
divide by two. The remaining equation is the same identity for
the remaining word. Induction proves that `p` is the actual parity
prefix of `z` and that `T^h(z)=y`.

If `y>0`, then also `z>0`. Indeed `T` preserves the nonpositive
integers: an even nonpositive input halves to a nonpositive integer,
and an odd nonpositive input is at most `-1`, so its next value is
at most `-1`. No such input can reach `y>0`.

Thus integrality of `B_p(y)` for a positive integer `y` supplies
positivity and all branch guards. It is not merely a formal affine
endpoint calculation.

## Transfer to the positive anchor

Assume the statement's hypotheses and put `Q=3^a`. Since `Q|n`,
integrality of

```text
z = [2^h(alpha*n+beta)-C_p]/Q
```

implies integrality of

```text
r = [2^h beta-C_p]/Q.
```

The preceding argument applied at the positive endpoint `beta`
gives `r>=1`. Every carry summand is nonnegative, so

```text
2^h beta=Q r+C_p>=Q,
2^h/Q>=1/beta.                                       (2)
```

Moreover

```text
z=alpha*(2^h/Q)*n+r>0.
```

Using `r>=1` and (2) yields

```text
beta*(z-1)
  =alpha*beta*(2^h/Q)*n+beta*(r-1)
  >=alpha*n.                                         (3)
```

The first argument also gives the actual prefix and endpoint for
`z`. If `alpha>=beta`, inequality (3) implies `z>=n+1`.
For `alpha=2,beta=1`, it gives `z>=2n+1`.

If `3^A|n` and `a<=A`, then `3^a|n`, so the same proof applies
to every word with at most `A` ones, with no restriction on its
length. The words and the positive affine partners may be selected
after seeing `n`. A bound on their one-count is the restriction
that matters.

## Hypotheses and the positive carrier

The coefficient restriction in the no-lowering corollary is
essential. At `alpha=1,beta=2,n=9,p=1`, the inverse value is

```text
B_1(11)=(22-1)/3=7<9.
```

Here `3|n`, and the general bound (3) holds, but `alpha<beta`.

The ternary divisibility restriction is also material. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/prefix_mergers|explicit companion construction]]
has a genuine smaller predecessor of `2n+1` at `n=492783`,
using four odd steps although `v_3(n)=1`.

For the negative-carrier twin, the one-letter inverse at the
positive anchor `1` is `1`, but the anchor equation is
`2=3*1-1`. It does not give (2). Concretely, at `n=9` the inverse
of `n+1=10` is `(2*10+1)/3=7`. Thus the no-lowering conclusion
does not transport to that sign.
