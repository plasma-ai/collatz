---
name: theory/models_computation/L5821_center_reset_obstruction/_proof
desc: A terminal orbit count obstructs every nonpositive dyadic center reset at 13 and the fixed center -3 reset at 135135.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# theory/models_computation/L5821_center_reset_obstruction/_proof

[[theory/models_computation/L5821_center_reset_obstruction/_index|..]]

***

## The additive count

Write the forward branches as $o(x)=(3x+1)/2$, $u(x)=3x/4$, and
$p(x)=(x-2)/4$, with their literal integer guards. A word with $A$
letters from $\{o,u\}$ and binary cost $B$ has multiplier $3^A/2^B$.
Its additive count is $B-2A=2\#p-\#o$. The inverse letters $V,U,P$
have the respective forward costs of $o,u,p$.

For a known terminating integer $x$, let $I(x)$ be this count along its
orbit to the first $0$. The loop at $0$ is $u$ and has count zero.
Consequently, for any integer common-future certificate with forward
counts $(a,b)$ from $n$ and inverse counts $(a',b')$ toward $m$,

$$
I(n)-I(m)=(b-2a)-(b'-2a').
$$

This identity concerns complete, certified trajectories. It does not
define a terminal value for an unknown trajectory.

## A reset consumes the entire ternary reserve

Fix a dyadic $c\leq0$ and put $\beta=v_3(n-c)\geq0$. Follow a literal
forward word from $n$, applying the same affine letters formally to $c$.
If the counts are $(a,b)$, the discrepancy is

$$
\frac{3^a}{2^b}(n-c).
$$

Let a guard-valid inverse head have $j$ letters from $\{U,V\}$ and
binary cost $e$, and let its formal image be $-1$. Suppose
$K=\beta+a-j\geq0$. At the actual endpoint $y$,

$$
y+1=2^{e-b}3^{a-j}(n-c).
$$

The assumed actual inverse guards make $y$ a nonnegative integer.
Its $y+1$ has ternary valuation $K$, so all $K$ subsequent $V$ letters
are legal. They produce

$$
m+1=\frac{2^{e+K-b}}{3^\beta}(n-c).
$$

This argument also permits an integer reference value at the start of
the head, or redundant $V$ loops at reference $-1$; a bound on head
length is unnecessary. If $m<n$, then $m+1\leq n\leq n-c$, so

$$
2^{e+K-b}\leq3^\beta\leq4^\beta.
$$

The complete inverse word has counts $(j+K,e+K)=(a+\beta,e+K)$.
The additive identity therefore gives

$$
I(n)-I(m)=b-e-K+2\beta\geq0.
$$

The inequality is strict when $\beta>0$. Notice that the argument uses
the actual smaller endpoint and exact affine offset. Formal shadow
membership by itself supplies neither.

## A counterexample for all nonpositive dyadic references

Exact iteration gives

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $I(x)$ | 0 | 1 | 2 | 1 | 1 | 2 | 3 | 2 | 3 | 2 | 4 | 3 | 2 | -12 |

For $13$, the first-zero word has $48$ letters, $A=40$ and $B=68$.
For example its first $41$ letters are

```text
ouoooouuouoouoooupooououooooopoooopuuupup
```

They end at $7$, and the suffix `oooppop` ends at $0$. The evidence
replays every guard. Every possible smaller endpoint has $I(m)\geq0$,
contradicting the reset inequality $I(13)\geq I(m)$.

Thus the failure persists at every head length and every forward prefix,
and after choosing any nonpositive dyadic reference. It is not a finite
search failure. Ordinary forward payment at time $41$ remains valid.

## The fixed reference $-3$ and the required large certificate

For odd $n$, factor

$$
n+3=2^v3^\beta u,\qquad u>0\text{ odd},\quad3\nmid u.
$$

Stop a reset head at its first integer reference, necessarily $-1$.
Before the formal forward trajectory from $-3$ becomes fractional, it
is the literal cycle $-3,-4$, from which no integer inverse path can
end at $-1$. At a fractional prefix its reduced denominator exponent
is $b-v$, since its discrepancy from the actual integer is
$3^a(n+3)/2^b$.

Every such head to $-1$ has binary cost exactly $b-v$. To see this,
reverse it formally: the first step from $-1$, after removing $o$
loops, is $u$ or $p$ to $-3/4$. Thereafter $o$ increases the reduced
denominator exponent by one, and $u,p$ increase it by two. A head
cannot first reach another integer and later reach $-1$, because
$S(-1)=-1$.

The fully consumed tail therefore ends at

$$
m=2^K u-1,\qquad
I(n)-I(m)=v-K+2\beta.
$$

Any extra $V$ letters placed in the head can instead be placed in the
tail, so this normalization loses no final endpoint.

At $n=135135$, the factorization is $n+3=2\cdot3\cdot22523$ and
$I(n)=-44$. The complete list $2^K22523-1<n$ has three entries:

| $K$ | $m$ | $I(m)$ | $I(n)-I(m)$ | Required $1-K+2$ |
| --- | --- | --- | --- | --- |
| 0 | 22522 | -8 | -36 | 3 |
| 1 | 45045 | -14 | -30 | 2 |
| 2 | 90091 | -13 | -31 | 1 |

Each value of $I$ is obtained from its complete finite orbit. Thus no
fixed-reference reset pays this original at any later prefix. On the
other hand, literal replay gives

$$
S^{117}(135135)=142961=S^3(84717),\qquad84717<135135.
$$

The inverse word is $VUV$. Its acceptance occurs without a reset to
$-1$. The finite ranked query of
[[theory/models_computation/L5822_ranked_inverse_budget/_proof|L5822]]
keeps this kind of ordinary threshold acceptance.

## Scope and controls

The obstruction leaves the guarded infinite packet family of
[[theory/models_computation/L5820_packet_shadow_reset/_proof|L5820]]
intact. It rules out using those resets alone for universal coverage.
It does not rule out reference changes, other terminal centers,
acceptance before a center is reached, or inverse words outside a
chosen shadow budget.

The branch coefficients and the zero-count terminal loop are the literal
$3x+1$ section identities. The native $3x-1$ basins of $5,17$ and the
$5x+1$ basins of $13,17$ are kept separate by complete finite replay
in the evidence. No universal-capture conclusion is drawn from the
additive count, and no unknown native orbit is assigned a terminal label.
