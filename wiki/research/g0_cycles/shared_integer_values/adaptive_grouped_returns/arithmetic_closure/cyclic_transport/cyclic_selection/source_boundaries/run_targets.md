---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/source_boundaries/run_targets
desc: "Whole-source integral companions, an exact two-run obstruction modulo 3655, and three-run repairs on retained rational sources."
created: 2026-10-29T19:22:28Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/source_boundaries/run_targets

***

Fix the [same complete source](_index.md), $X=C/D$, and let
$g=\gcd(C,D)$, $q=D/g$. For any temporal binary word $b$ with $E$ bits
and $K$ ones, denote its numerator by $C_b$, so
$T_b(Y)=(3^K Y+C_b)/2^E$. An integral affine chart
$H(X)=\lambda X+\mu$ with $HP_w=T_bH$ exists exactly when
$g\mid C_b$. Necessity is the coefficient equation

$$
\lambda C+\mu D=C_b.
$$

For sufficiency choose the positive representative

$$
\lambda\equiv(C_b/g)(C/g)^{-1}\pmod q,\qquad
\mu=(C_b-\lambda C)/D.
$$

Use $\lambda=q$ for a zero residue; if $q=1$, choose $\lambda=1$.
Both coefficients are integers, and substitution proves the affine identity
and $H(C/D)=C_b/D$. Its reduced denominator divides the original $q$.
This is an admission from that source, not a separate integer matching or
a fixed point with an unpaid denominator.

The binary word is literal at $C_b/D$. Indeed $D$ is odd, so the initial
value is 2-adically integral. A first wrong binary branch would give negative
2-adic valuation. Once negative, each subsequent branch reduces that
valuation by one, contradicting return to the initial value. Every value is
also positive. An ordinary source therefore supplies a positive integer
target returning in $E$ steps with $K$ ones. Its least odd period is at
most $K<2K$, and it is nontrivial because $E<2K$ on the ordinary nontrivial
source domain, whereas a return on $1,2$ has twice as many bits as ones.
The missing supplier is a word with $g\mid C_b$; for an ordinary source
this is the full condition $D\mid C_b$.

## Two runs and their exact failure

A two-run word

$$
b=1^u0^v1^{K-u}0^{E-K-v},\quad
1\le u<K,\quad1\le v<E-K
$$

has numerator

$$
C_b=3^K+(2^v-1)2^u3^{K-u}-2^{K+v}.
$$

This follows by composing the two all-one maps and intervening divisions.
The complete count-range search pays $g=43$ on five retained fixtures.

| Source | $K,E$ | $u,v$ | Target minimum floor | Coefficient bits |
| --- | --- | --- | ---: | ---: |
| coprime_contents_61 | 417,661 | 1,4 | 20 | 659 |
| square_free_179 | 1224,1940 | 3,1 | 316 | 1942 |
| known_grouped_61 | 417,661 | 1,4 | 20 | 661 |
| late_defect | 417,661 | 1,4 | 20 | 659 |
| reset_179 | 1224,1940 | 3,1 | 316 | 1951 |

Coefficient bits means the maximum bit length of the absolute integral
coefficients. Every target has exactly $E$ distinct binary values and the
same reduced denominator $q$ as its source.

The complete two-run search fails on the 39-block source of content 76153
and the negative-offset 179-block source of content $3655=5\cdot17\cdot43$.
The second failure has an unbounded modular proof. Suppose

$$
K\equiv216\pmod {336},\qquad E\equiv36\pmod {56}.
$$

The orders of 3 and 2 modulo 3655 are 336 and 56 respectively, and
$3^{216}\equiv2^{36}$, so $3655\mid D$. Divide the numerator formula
by the invertible $2^K$ and set $r=3/2$. Divisibility requires

$$
r^K+(2^v-1)r^{K-u}-2^v=0.
$$

Modulo 43, the orders of $r$ and 2 are 21 and 14. The complete
$21\cdot14$ residue table has exactly

$$
(u\bmod21,v\bmod14)=(3,1),(13,9),(14,7),
$$

so $v$ is odd. Modulo 85, the respective orders are 16 and 8 and the
complete $16\cdot8$ table has exactly

$$
(u\bmod16,v\bmod8)=(4,6),(12,2),
$$

so $v$ is even. No such target exists. The residue proof includes degenerate
one-run choices. Rotating a word multiplies its numerator by a unit modulo
any divisor of $D$, so rotation cannot repair it. This obstruction applies
to at most two cyclic runs, not to all target words. The actual negative-offset
fixture has $(K,E)=(1224,1940)$ and full content 3655.

## Three-run repair and remaining scope

For

$$
b=1^u0^v1^h0^z1^{K-u-h}0^{E-K-v-z},
$$

composition gives

$$
C_b=3^K+(2^v-1)2^u3^{K-u}
 +(2^z-1)2^{u+h+v}3^{K-u-h}-2^{K+v+z}.
$$

The 39-block fixture has the repair $(u,h,v,z)=(3,3,15,2)$, target
minimum floor zero and 400-bit coefficients. The negative-offset 179-block
fixture has $(1,1,12,10)$, target minimum floor 244 and 1943-bit
coefficients. Their target values are positive rationals, with exactly the
original reduced denominator and $E$ distinct values. The first target's
minimum below one is not being called an integer value.

The [replay](evidence/main.py) checks the formulas, the complete modular
tables, both finite two-run failures and all seven companions. It transports
each chart through every actual source block, checks all literal binary bits,
and requires coefficientwise return after one lap. This repairs the failures
of the bounded seed families on these rational calibrations. It proves no
uniform supplier when $g=D$; adding a third run has no asserted universal
effect. The [boundary construction](boundaries.md) uses the actual source's
folded blocks to provide a more structured next supplier.

Standing: author-recorded algebraic proof, finite residue proof and explicit
rational witnesses, without independent verification or an integer-cycle
exclusion claim.
