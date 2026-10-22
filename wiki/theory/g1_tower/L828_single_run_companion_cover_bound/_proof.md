---
name: theory/g1_tower/L828_single_run_companion_cover_bound/_proof
desc: |
  Positive integral inversion makes contraction equivalent to a
  strict slope inequality. Minimal odd depth then gives one residue
  class per even count; an explicit summable bound survives every
  fixed binary cylinder.
tags: []
sources: []
created: 2026-10-20T15:26:00Z
updated: 2026-10-20T15:26:00Z
---

# theory/g1_tower/L828_single_run_companion_cover_bound/_proof

The precise statement and standing are on
[[theory/g1_tower/L828_single_run_companion_cover_bound/_index|L828's card]].

## Exact membership criterion

The carry of `1^q 0^k` is `3^q-2^q`. Its inverse at the positive
endpoint `2n+1` is therefore

```text
z+1 = 2^q [2^k(2n+1)+1]/3^q
    = a [n+c],
a = 2^(q+k+1)/3^q,   c = 1/2+2^(-k-1),   0<c<=1.       (1)
```

Its integrality is equivalent to
`3^q | 2^k(2n+1)+1`. When integral, the branch lemma in
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_proof|L827]]
gives `z>0`, the actual word `1^q 0^k`, and the stated endpoint.

If `z<n`, integrality gives `z+1<=n`; (1) then forces `a<1`.
Conversely, if `a<1`, then
`z=an+ac-1<an<n`, since `c<=1`. Thus an integral inverse is
smaller exactly when `3^q>2^(q+k+1)`.

For fixed `k`, this inequality holds exactly for `q>=q_k`:
the ratio `(3/2)^q` is strictly increasing. If any such `q`
satisfies the divisibility condition, so does `q_k`. Conversely,
the divisibility condition at `q_k` supplies a smaller positive
inverse. This proves the exact membership criterion.

The condition at `q_k` is one residue class modulo `3^(q_k)`,
because its coefficient of `n` is the unit `2^(k+1)`.
The first three classes are

```text
k=0, q_k=2: n=-1   (mod 9);
k=1, q_k=4: n=60   (mod 81);
k=2, q_k=6: n=455  (mod 729).
```

## Uniform counting bound

First, `q_k>=k+2`. For `q<=k+1`,

```text
(3/2)^q <= (3/2)^(k+1) < 2^(k+1),
```

so the strict slope inequality cannot hold. Consequently

```text
sum_(k>=0) 3^(-q_k)
  <= sum_(k>=0) 3^(-k-2) = 1/6.                         (2)
```

Only finitely many `k` matter below a height `N`. A successful
inverse at `q_k` satisfies `z+1<=n<=N`, and (1)'s first expression
shows that `z+1` is a positive multiple of `2^(q_k)`.
Thus `q_k<=floor(log_2 N)` and
`0<=k<=floor(log_2 N)-2`. There are at most
`max(0,floor(log_2 N)-1)` such indices.

Fix a binary class `R mod M`, `M=2^L`. By coprimality, its
intersection with the class for a fixed `k` is a single residue
class modulo `M*3^(q_k)`. It contains at most
`N/(M*3^(q_k))+1` positive integers through `N`.
The union bound and (2) give

```text
#{n<=N: n in E, n=R mod M}
  <= N/(6M)+max(0,floor(log_2 N)-1).                     (3)
```

The full binary class contains `N/M+O(1)` positive integers.
Dividing (3) by that count and taking a limit superior proves
the relative density bound. Its complement has lower relative
density at least `5/6`, and in particular is infinite.

Every finite parity word fixes exactly one binary residue class,
by the literal carry equation and the branch lemma. Hence no
finite parity prefix, at any depth, can by itself force a smaller
predecessor of `2n+1` in this entire single-block family.

## What the count does not settle

A natural H1 word, if one exists, has restrictions on all its
future pd positions. The counting proof uses only one finite
prefix and supplies no information about which seeds could
satisfy that infinite condition. It therefore rejects uniform
finite-prefix availability, not availability conditional on H1.
