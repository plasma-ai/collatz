---
name: theory/g0_cycles/L2720_complementary_full_u_targets/_refutation
desc: "An occupied size-qualified full-U strip need not contain two complementary legal targets, even with every interior height allowed."
tags: []
sources: []
created: 2026-10-28T06:56:07Z
updated: 2026-10-28T06:56:07Z
---

# theory/g0_cycles/L2720_complementary_full_u_targets/_refutation

***

Use the primitive source word

```text
w=(1,1,2,1,2,1,3,2,3,1,3,1,1,1,1,2,1,3),
t=9, a=15, D=13085, M=52451, f=2617,
alpha=(1,1,2,1,2,1,3,1,3),
H=(1,1,3,2,2,1,1,0,1),
U=(1,1,1,-1,-3,-3,-5,-2,-3).
```

The second U half is the negative of the first. Reconstructing every
physical value as rho(rot_i(w))/(D*M) gives 18 distinct positive values
with minimum 4199/2617>1 and denominator 2617. Thus the source is
primitive, size-qualified and full-U. It has S_0=26661/2617; ordinary
unit S is absent.

The complete legal-height language has 132 words and 16 targets at the
actual forcing. For example

```text
q=(0,0,2,1,1,0,0,0,1), N(q)=55655, R_0=N(q)/5=11131.
```

The target is positive, ordinary and literal in every phase. Since
G=D/gcd(f,D)=5, divisibility is equivalent to a zero residue modulo five.
There are exactly 28 words for which q and H-q are both legal. Their
ordered residue-pair histogram is:

| (N(q),N(H-q)) modulo 5 | Count |
| --- | ---: |
| (0,2) | 6 |
| (1,4) | 1 |
| (2,0) | 6 |
| (2,3) | 1 |
| (3,2) | 1 |
| (3,4) | 6 |
| (4,1) | 1 |
| (4,3) | 6 |

The pair (0,0) is absent. This is a complete finite refutation: enumerate
q_0 from 0 to H_0, and each subsequent coordinate using both inequalities

```text
q_i >= max(0,q_(i-1)+1-alpha_(i-1)),
q_i <= min(H_i,q_(i-1)+alpha_(i-1)+H_i-H_(i-1)-1).
```

Retain both final seam inequalities. The evidence checks that recurrence,
the histogram's total, complete target enumeration and all inverse phases.

For the displayed q its complement is (1,1,1,1,1,1,1,0,0). Its first
rational phase is 62422/5. The complementary contraction has K=15228
and positive deficit Z_0=15228/5, so it is a genuine contraction whose
second target is not ordinary. Allowing independent height words repairs
this restriction on the example. This does not prove target supply from
an ordinary unit source or refute that source-conditioned implication.
