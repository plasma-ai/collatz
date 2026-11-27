---
name: theory/g2_divergence/native_remainder/L9163_affine_self_recoding_barrier/_proof
title: Proof of L9163
desc: Two rational endpoints and a late isolated pulse force every positive universal self-recoding slope to be at least one.
tags: []
sources: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:20:00Z
---

# Proof of L9163

Set $c_+=\max(c_0,c_1)$, $c_-=\min(c_0,c_1)$,
$\Delta=c_+-c_-$ and
$$
l=-\frac{c_+}{p-q},\qquad u=-\frac{c_-}{p-q}.
$$
We use only eventually constant input tapes. Their 2-adic codings are
rational; their real interpretations are bounded and follow the same
recurrence. Bounded real intercepts make the rational output bounded
as a real sequence too. Unwinding its expanding recurrence puts every
output value in $[l,u]$.

Suppose such an output value has denominator dividing $p-q$, so it is
$n/(p-q)$ with $-c_+\le n\le-c_-$. Its next output must be a 2-adic
integer. Reducing the update modulo $q$ gives
$n\equiv-c_s\pmod q$ for one of the two output deposits.
The interval has length $\Delta<q$ and contains both $-c_+$ and $-c_-$;
therefore these are its only possible representatives. The output value
must be $l$ or $u$.

For the constant $c_+$ input, $x_0=l$. The dyadic affine expression
$Y_0=\alpha l+\beta_0$ has denominator a power of two times $p-q$;
2-adic integrality removes the power of two. The preceding argument
therefore makes $Y_0$ either $l$ or $u$.

Replace one input deposit, at a sufficiently late index $j$, by $c_-$,
keeping every other deposit $c_+$. Its initial rational value is
$$
x_0=l+\Delta\frac{q^j}{p^{j+1}}.
$$
For $j$ beyond the finite prefix used to select $\beta_0$, that initial
intercept is unchanged. If the constant-input output were $u$, positivity
of $\alpha$ would put the pulse output above $u$, contradicting its
bounded real coding. Thus the constant-input output is $l$, and the pulse
output starts at
$$
Y_0=l+\alpha\Delta\frac{q^j}{p^{j+1}}.
$$
Choose $j$ also large enough that $q^j\alpha$ is integral. After $j+1$
output blocks, the recurrence has multiplied this expression by
$p^{j+1}$ and divided by $q^{j+1}$, with only integer deposits added.
The only possible remaining odd denominator divides $p-q$.
2-adic integrality removes every power of two. The bounded terminal
value is consequently $Y_{j+1}\in\{l,u\}$.

Normalize $V_i=(Y_i-l)/\Delta$ and let $e_i=1$ when the output deposit
is $c_-$, otherwise $e_i=0$. Then $qV_{i+1}=pV_i-e_i$.
Unwinding exactly $j+1$ steps gives
$$
\alpha=\sum_{i=0}^j e_i\left(\frac pq\right)^{j-i}
       +qV_{j+1},\qquad
V_{j+1}\in\left\{0,\frac1{p-q}\right\}.
$$
Every term is nonnegative. A nonzero finite term is at least one;
a nonzero terminal term is $q/(p-q)>1$. Since $\alpha>0$, this proves
$\alpha\ge1$.

## Applications and scope

The hypotheses hold for these native dictionaries:

| Language | $p$ | $q$ | Deposits | $\Delta$ |
| --- | --- | --- | --- | --- |
| $1101110/1110110$ | $243$ | $128$ | $172,136$ | $36$ |
| $110/101$ | $9$ | $8$ | $4,6$ | $2$ |
| $11110111000/11110110100$ | $2187$ | $2048$ | $2224,2352$ | $128$ |

The last two also admit normalized deposits $0,1$. The finite
bounded-history games retain identity and forward shift, and exclude
all slopes $A/q^d$ with $0<A<q^d$ for depths $1\le d\le3$ in the
normalized length-three class, $d=1$ in the normalized length-eleven
class, and $1\le d\le2$ in the length-seven class.

The rational inputs are legitimate tests of a universal construction;
they are not positive ordinary infinite realizations. A construction only
for one unknown ordinary tape need not satisfy these tests. Different
output deposits, variable clocks or slopes, and unbounded intercepts
are outside the statement. The native plus-five analogues have block
multipliers $p\ge2q$, so this proof's terminal lower bound does not
transport. The general arithmetic statement is not itself a Collatz
exclusion and does not assert that signed-three cycles are absent.
