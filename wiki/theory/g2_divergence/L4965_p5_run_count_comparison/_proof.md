---
name: theory/g2_divergence/L4965_p5_run_count_comparison/_proof
title: "Ordinary runs supply full-window hits"
desc: |
  L4965: Exact affine bounds give a lower count from a long run and
  a converse source-run bound for every complete joint hit.
tags: []
sources: []
created: 2026-10-27T17:20:00Z
updated: 2026-10-27T17:39:24Z
---

# Ordinary runs supply full-window hits

***

This proves [[theory/g2_divergence/L4965_p5_run_count_comparison/_index|the run/count implications]]
at author standing. All logarithms below have base two except where stated.

## Affine bound and literal hits

For a finite run from y write L_j=sum_(i<=j)(d_i+1), O_j=sum_(i<=j)d_i,
and let R be its total cost. Set c=log2(3), Lambda=log2(y+4)+1.
The forward deposit satisfies

```text
2^L_j z_j=3^O_j y+E_j,
0<=E_j/3^O_j<4,
3^O_j y/2^L_j <= z_j < 3^O_j(y+4)/2^L_j.             (1)
```

For the deposit bound, appending depth d increases E/3^O by
(2^d/3^d)(2^L/3^O). The first factor is at most 4/9 and the prefix
ratio is at most (8/9)^j. The finite geometric sum is strictly below four.

Suppose an index j obeys

```text
L_j>=Lambda,                 c O_j<=R-Lambda.         (2)
```

For b_j=floor(log2 z_j), equation (1) gives

```text
2^(b_j+1)<=2z_j<3^O_j 2(y+4)/2^L_j<=3^O_j,
b_j+1<Lambda+c O_j-L_j<=R-L_j.
```

The actual past therefore meets K_(b_j), and the remaining actual future
meets b_j+1 with its complete terminal guard. These are literal ordinary
joint hits. Further z_j<2^(R-Lambda-1). They are distinct because f_d(z)>z
for positive z. Every admissible anchor has band at least 3: the only
smaller anchor in D is 4, whose next anchor 5 is outside D, whereas (2)
requires a nonempty past and remaining future.

Let j0 first cross L_j>=Lambda. If R<Lambda the lower bound below is
vacuous. Otherwise L_(j0)<Lambda+4 and O_(j0)<3Lambda/4+3.
The final O is at least 2R/3, which exceeds X=(R-Lambda)/c because
1/c<2/3. Subsequent O increments are at most three. Counting indices up
to X gives, also when the admissible interval is empty,

```text
S_(floor(R-Lambda)) >= (R-Lambda)/(3c)-Lambda/4-2.     (3)
```

Only sufficiently large nonvacuous B=floor(R-Lambda) is needed. At an
admissible index O_j>=K_(b_j) and the supplied past are actual integer
conditions; (3) never counts formal words as integers.

## Every joint hit supplies a long source run

For z in F_b intersect P_b, truncate its positive inverse history at the
first crossing of K_b. Its oldest source y is in D, its odd cost O' is
in [K_b,K_b+2], and its shortcut cost J' is at most 3O'/2. Then

```text
y<z 2^J'/3^O'<2^J',
O'<=(b+1)/c+3,
run(y)>=J'+b+1>(1+2c/3)log2(y)-3c.                  (4)
```

The strict first inequality follows from positive deposits in the inverse
formula. The second uses 3^(K_b-1)<=2^(b+1). For the last inequality,
b+1>=(O'-3)c>=(2J'/3-3)c and J'>log2 y. Concatenating the actual past
with the actual complete future preserves all endpoint guards.

If run(y)<=lambda log2(y)+C uniformly with lambda<lambda1=1+2c/3,
equation (4) bounds the possible y. Each such y has a bounded run under
the same hypothesis. Finitely many sources with finite runs supply only
finitely many joint-hit integers, proving eventual empty bands.

## Necessary run bounds from small total counts

An infinite run at even one fixed source contradicts S_B=o(B): apply
(3) to arbitrarily long finite prefixes, with Lambda fixed. Thus every
run is finite under that count hypothesis.

Put lambda0=1+3c/4. If the asserted limsup exceeded lambda0, unbounded
sources would have complete costs R>(lambda0+epsilon)Lambda for some
fixed epsilon>0. In (3) write r=R-Lambda. Then

```text
S_(floor r)/r >= 1/(3c)-Lambda/(4r)-2/r
              >= 1/(3c)-1/[4(lambda0-1+epsilon)]-2/r.
```

The last constant is positive. This contradicts o(B). Replacing Lambda
with log2 y in the limit is valid because their ratio tends to one.

If instead S_B=O(B^(2/3)), equation (3) gives

```text
r <= (3c/4)Lambda+O(r^(2/3)+1).
```

First absorb the sublinear r term to obtain r=O(Lambda+1), then substitute
this bound into its error. Adding Lambda gives
R<=lambda0 log2 y+O((log2 y)^(2/3)+1), uniformly. Infinite runs are
already excluded by the preceding argument.

These are the claimed implications. Cofinal empty bands alone provide no
sublinear bound for S_B by counting alone; the proof supplies no converse
with matching constants.
