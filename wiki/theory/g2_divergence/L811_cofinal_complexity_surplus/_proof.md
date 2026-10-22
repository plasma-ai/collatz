---
name: theory/g2_divergence/L811_cofinal_complexity_surplus/_proof
title: Proof of cofinal complexity surplus
desc: |
  A cross polynomial bounds each jump. A deficient post-window
  complexity forces surplus at the next jump; principal whole
  spaces have exact order r and therefore cannot occupy that subsequence.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Proof of cofinal complexity surplus

***

This is an author proof by Plasma AI of the [claim](_index.md).
Work throughout over the fixed field F_p unless specified otherwise.
The empty prefix has complexity zero.

## Elementary jump facts

Complexity is nondecreasing, since a recurrence on a longer prefix
restricts to every shorter prefix. If the complexities were bounded
by l, padding would give an order-l recurrence on every prefix.
There are only p^l possible coefficient vectors. One would recur
on arbitrarily long prefixes and would therefore hold on the
infinite sequence. Its finite state space makes g eventually
periodic, say of period h. The sums of h consecutive differences
are then a constant S modulo p. Hence a_(j+ph)=a_j modulo p
eventually. The signs are distinct modulo p, so the source would
be eventually periodic, a contradiction. Thus jumps are unbounded.

Suppose the complexity jumps at length n, from l to h. A normalized
order-l connection C and its numerator P on the first n-1 terms
satisfy

```text
CD-P=delta X^(n-1) mod X^n, delta!=0, deg P<l.
```

A normalized order-h connection E on all n terms, with numerator
J of degree below h, gives C J-E P of degree at most l+h-1
and nonzero coefficient delta in degree n-1. Therefore

```text
h>=n-l.                                               (1)
```

For r=ceil(n/2), either l>=r, when h>l>=r, or l<=r-1,
when (1) gives h>=n-r+1>=r. Thus the post-jump complexity
is at least r, including both parities of n.

## Fullness and nontrapping at the same level

If M_r is not full, reverse the coefficients of a nonzero row
relation. For its first nonzero coefficient index u in[0,r-1],
normalization gives an order r-1-u recurrence for the signs
a_1,...,a_(3r-u). Differencing gives an order r-1-u recurrence
for the first3r-u-1 differences. This prefix has at least2r
terms and therefore includes the jump just used, contradicting
complexity at least r there.

If the ones row belongs to the row space of M_r, the same
reversal gives an affine recurrence with right-hand side1 on
the signs. Differencing removes that constant and again gives
an order r-1-u recurrence on the first3r-u-1 differences.
This is the same contradiction. Hence both asserted ranks hold.

For clarity, the reversed relation is
sum_(i=0)^(r-1) mu_i a_(j-i)=c for r<=j<=3r,
where c is0 or1. With u least such that mu_u!=0, the sign
recurrence begins at j-u=r-u, and its difference recurrence
begins at j-u=r+1-u. These are exactly the defining start
indices for the stated orders; no untruncated recurrence is assumed.

## The surplus subsequence

Start from any eligible r and put l=L_p(3r-1). If
l>=6r/5-1, retain r. Otherwise let n be the length of the
first subsequent jump. It exists, n>=3r, and the preceding
complexity is still l. Put t=ceil(n/2). By (1) and monotonicity,

```text
L_p(3t-1)>=n-l>n-6r/5+1
                    >=3n/5+1>=6t/5+2/5.              (2)
```

Thus t is an eligible level with the required surplus, and t>=r.
Applying this rule to unbounded eligible inputs proves unbounded
eligible outputs. All jumps and ranks use the same fixed prime.

## Principal spaces have no surplus

Suppose at an eligible low-score r>=2 that
S0=G Q[X]_(degree<=r-1). Scale G to be primitive integral.
The degree limit on its last displayed shift gives deg G<=r+1,
and G(1)=0. The shifts give

```text
[GF]_j=0 for r+2<=j<=3r.                              (3)
```

Let u be the first nonzero coefficient index of G modulo p.
Primitivity ensures that its reduction is nonzero. Since G(1)=0,
one has u<=r. If 1<=u<=r-1, strip X^u(1-X) and normalize.
Equation (3) yields a difference recurrence of order at most r-u
on the first3r-u-1 differences. That prefix includes the actual
jump and has complexity at least r, a contradiction.

If u=r, the reduction of G is a nonzero multiple of X^r(1-X).
Equation (3) forces a_2=...=a_(2r) modulo p, hence literally.
The signed comparison i=2,k=1,t=2r-2 then gives

```text
E_r>=7(2r-2)-3beta>14r-17>r/10, r>=2,                (4)
```

since beta<1. This contradicts low score. Thus G(0) is a p-unit.
Dividing G by1-X in (3) supplies an order-r recurrence on all
3r-1 differences. The earlier jump gives the reverse lower bound,
so L_p(3r-1)=r.

Consequently every surplus output in (2) with r>5 and low score
is nonprincipal. Eventual low score qualifies an unbounded tail
of the already obtained subsequence.

Finally, start with an eligible principal low-score r>=3. Before
its next jump at length n>=3r the complexity is r. Equation(1)
gives, for t=ceil(n/2),

```text
L_p(3t-1)>=n-r>=2t-r-1>t,
t>=ceil(3r/2).
```

If this successor is low-score, the principal equality just proved
rules out a principal whole S0 there. This is a source-coherent
transition. It proves neither a short selector nor balanced rational
order-basis degrees at its output. ∎

**Verification record.** Complete elementary author argument, with
no finite computation substituted for its unbounded quantifiers.
