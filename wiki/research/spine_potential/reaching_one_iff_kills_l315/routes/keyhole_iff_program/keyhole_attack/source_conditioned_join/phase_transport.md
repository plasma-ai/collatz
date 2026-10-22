---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/phase_transport
desc: |
  Congruent positive inverse states transport a continuation only through
  their shared ternary depth. An all-precision actual-source family makes
  the smaller state lose the next odd guard while the larger state has a
  word from below the original seed.
tags: []
sources: []
created: 2026-10-21T09:11:27Z
updated: 2026-10-21T09:11:27Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/phase_transport

This author-recorded argument tests a phase-aware repair of the
[greedy inverse controller](inverse_policy.md). It retains the actual source,
integer quotients, positivity and original-seed comparison.

## Exact finite-horizon transport

Let `a,b` be positive integers with `a<b`, and let `r>=0` be an integer
such that `3^r | b-a`. A formal binary inverse word of length `ell` and
one-count `p` acts by

```text
I_B(z)=(2^ell*z-C_B)/3^p.
```

If `p<=r`, integrality at `b` is equivalent to integrality at `a`, and

```text
I_B(b)-I_B(a)=2^ell*(b-a)/3^p>0.                    (1)
```

Both integral seeds are positive by the endpoint lemma on the
[target page](_index.md). Every branch is actual. The same statement applies
to each partial inverse continuation, so a bounded-height continuation from
`b` transports to a smaller bounded-height continuation from `a` while this
odd-count budget remains. The even count has no fixed cap.

If `a` and `b` already reach the same actual source endpoint by known words,
and this common inverse continuation reaches `m<n` from `b`, then the
transported seed is a still smaller positive join through `a`. This is a valid
dominance rule **for the specified horizon**. It does not allow dropping the
quotient or using the same continuation after more than `r` odd inverses.

For example, after a partial inverse with exactly `r` ones, write
`b-a=3^r q`. The remaining difference is `2^ell q`, not zero. Its actual
residue modulo three determines which next odd guard survives. Valuation
alone has consumed all the information it promised.

## A counterfamily at every finite precision

The proposed stronger supplier is:

> Among odd predecessors of an actual source endpoint, retain the smallest
> state in each residue class modulo `3^r`; any smaller joining continuation
> of a discarded state can be reused from its retained representative.

This continuation-reuse statement is false for every `r>=1`. The following
family also prevents the lower state from already reaching the original
bound during its shared all-odd continuation.

Put

```text
j_0=3r-1,                j_1=j_0+3^r,
A_0=4^j_0,               A_1=4^j_1.
```

Choose the least positive `P` with `3^P>=2^(P+1)*A_1`. It satisfies
`P>r`. Choose a positive integer `n` satisfying

```text
A_1*n+(A_1+2)/3=0 mod 3^P.                          (2)
```

This is one prescribed class, since `A_1` is a ternary unit. Also
`A_1=7 mod 9`, because `j_1=2 mod 3`. Thus (2) forces `3 | n`.
Independently impose

```text
n=2^d-1 mod 2^(d+1),                                d>=2.       (3)
```

The coprime moduli give infinitely many positive choices. Condition (3)
makes the initial odd depth exactly `d`; it is a compatibility control,
not H1. Set

```text
x=T(n)=(3n+1)/2,
a=A_0*n+(A_0-1)/3,
b=A_1*n+(A_1-1)/3.
```

The two positive odd states are actual predecessors of this same actual
endpoint `x`, with words `1 0^(2j_0)` and `1 0^(2j_1)`. They satisfy

```text
0<a<b,                    v_3(b-a)=r,
v_3(b+1)>=P>r,            v_3(a+1)=r.                (4)
```

To prove the valuation in (4), use

```text
b-a=(4^j_1-4^j_0)*(3n+1)/3,
v_3(4^k-1)=1+v_3(k)        for k>=1.                (5)
```

The latter identity follows from `(4^k-1)/3=k mod 3` when `3` does not
divide `k`, and from `v_3(z^2+z+1)=1` whenever `z=1 mod 3`, applied to
`z^3-1`. Thus it needs no uninspected external result. The other valuations
follow from (2) and subtraction.

More precisely, `a` is the **smallest odd predecessor of `x` in its
residue class modulo `3^r`**. All odd predecessors are

```text
q_j=4^j*n+(4^j-1)/3,       j>=0.
```

Equation (5) gives `q_j=q_(j_0) mod 3^r` exactly when
`j=j_0 mod 3^r`; and `0<=j_0<3^r`. So the claimed pruning rule really
would keep `a` and discard `b`.

There is a strictly smaller positive source seed at `b`. Namely,

```text
m=2^P*(b+1)/3^P-1.                                  (6)
```

It is an integer by (2), and `m>=2^P-1>0`. Write
`eta=2^P*A_1/3^P<=1/2`. Then

```text
m+1=eta*n+eta*(A_1+2)/(3A_1)
    <=n/2+(A_1+2)/(6A_1)<n/2+1/2<=n.
```

Thus `m<n`. Its whole actual joining word is

```text
B=1^(P+1) 0^(2j_1),
L=P+1+2j_1,             one-count=P+1,
T^L(m)=x=T(n).                                       (7)
```

The first `P` odd steps take `m` to `b`, and its known predecessor word
takes `b` to `x`. These are integer endpoint equations, so the branch lemma
certifies actualness. All source seeds are divisible by three and have no
smaller direct ancestor. Their displayed source step increases strictly.

The proposed reuse from `a` fails exactly at the next unpaid guard. The
inverse all-one word of length `p` gives

```text
a_p=(2/3)^p*(a+1)-1.
```

It is integral for `p<=r` and nonintegral at `p=r+1`, by (4). Moreover,
`A_0>=4^r`, so

```text
a_r >= (8/3)^r*n-1 >= n.
```

The earlier `a_p` are still larger. Thus this lower branch does not terminate
below `n` before its shared all-odd continuation breaks. The discarded
branch does have the complete smaller join (7).

The construction uses arbitrary precision but changes `n` with that
precision. It is a counterfamily for the local continuation-reuse law, not
a cofinal supplier on one fixed source and not a natural-H1 counterexample.
It does not show that a different inverse word from `a`, or another retained
residue class, cannot also find a smaller join. That stronger pruning claim
has not been refuted by this family.

## Height does not restore the missing guard for free

At the last protected stage in (1), positivity gives the exact requirement

```text
I_U(b) >= 2^ell*q+1,       ell>=r,       q=(b-a)/3^r>=1.         (8)
```

Thus a controller may use a separately proved upper bound on this particular
future state to rule out reaching that stage. The bound cannot be assumed
from the original seed: candidate trajectories may rise before returning.

For example, attempting to justify unlimited reuse using only a global path
height bound `H` and `2^r>=H` gives no nontrivial compression. Two distinct
positive states `a<b<=H` congruent modulo `3^r` would require
`H>b-a>=3^r>=2^r>=H`, a contradiction. This scopes the cost of that
specific sufficient criterion; it is not an impossibility theorem for every
height-sensitive or adaptive comparison.

The post-mortem is to retain the actual quotient at an exhausted horizon,
or to prove a new state-specific continuation bound. Increasing a fixed
precision does not establish the omitted infinite-horizon implication.
The [complete source-height controller](source_height.md) retains unresolved
branches, at the cost of leaving the H1 terminal-access theorem open.
