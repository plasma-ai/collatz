---
name: research/g2_native_remainder/native_returns/supplier
title: Original payment for infinitely many native returns
desc: The exact finite return predicate, its unbounded affine coefficient, complete ordinary first tests, and the unproved infinite renewal implication.
tags: []
sources: []
created: 2026-10-28T15:40:00Z
updated: 2026-10-28T21:03:33Z
---

# Original payment for infinitely many native returns

The native binary words $M_0=1101110$ and $M_1=1110110$ have
seven-step multiplier $\lambda=243/128$ and deposits
$c_i=172-36s_i$. If $z_i=S^{7i}(r)$, then

$$
R_i=2z_i-z_{i+1}=\frac{13z_i-c_i}{128},\qquad
128R_{i+1}=243R_i+D_i,\quad
D_i=172-36(2s_i-s_{i+1}).
$$

The actual source residues are $r=92+128a$ for $M_0$ and
$r=40+128a$ for $M_1$, with $a\ge0$. Their initial remainders
are $8+13a$ and $3+13a$, respectively. Thus $R_0-1$ is a smaller
positive original. This pays for one literal output, not its growth.

## A finite return predicate

Fix nonnegative integer allowances $b,c$ and
$C=50+\lceil21(b+c)/2\rceil$. A window starting at native time $a$
and ending at $a+N$ qualifies when its relative seven-step count
deficit lies between $-b$ and $4k/3+c$ at every complete prefix
of $k$ blocks, its endpoint is odd, its endpoint satisfies
$Z(a+N)^3\le2^{2N+C}$, and its homogeneous product is at least two.

[[theory/g2_divergence/native_remainder/L9154_finite_return_consumer/_index|L9154]]
proves that each window bounds the complete future discounted depth
by $C$ and at least doubles the actual value. Its proof separates
growth from the depth estimate, so the count slope can be $4/3$.
An infinite consecutive chain with the same $b,c$ proves divergence
and a shallow pd subsequence of this single output.

The exact open implication is that a hypothetical minimum-H2 source
with an infinite binary future supplies such a chain with finite
allowances paid by that original. No estimate establishing this
implication is known here. A successful finite return need not renew.

## Exact unbounded affine state

Let $t_i$ be the selected output clocks and write
$Z(t_i)=a_iR_i+b_i$, with $a_0=1,b_0=0$. For a selected native
word of length $N_i$, one-count $o_i$, and deposit $E_i$,

$$
a_{i+1}=a_i3^{o_i-5}2^{7-N_i},\qquad
b_{i+1}=\frac{3^{o_i}b_i+E_i}{2^{N_i}}-\frac{a_{i+1}D_i}{128}.
$$

These identities retain the complete intercept and all actual parity
guards. The gain-two condition forces
$a_{i+1}/a_i\ge256/243>1$. Thus the coefficient escapes every bounded
interval; no compact count or intercept hypothesis is being supplied
implicitly. The allowance symbols $b,c$ above are distinct from $b_i$.

The 01 source $r=463964$ gives remainder 47120. Its qualifying word
1111 reaches 238545 with $(a_1,b_1)=(8/3,-13/3)$ and $D_0=208$.
The 100 source $r=572072$ gives remainder 58100. Word 11 reaches
130725 with $(a_1,b_1)=(32/27,-25/27)$ and $D_0=100$.
The next word 0010111111 has deposit 12393 and gives
$(a_2,b_2)=(4/3,25/3)$ at 279207. These are literal switch-direction
tests, not a census of constant affine embeddings.

## Complete finite tests and repair

The trial allowance is $b=c=\lceil\operatorname{bitlength}(r)/2\rceil$,
fixed before choosing returns. This is not a proved universal price.
The smaller outputs in the following table reach $\{2,3\}$.
Every qualifying edge from every transient time is checked, and
dynamic programming over the return graph checks every selector.

| Binary source | Smaller shifted output | $b=c$ | $C$ | Longest chain from the original: lengths | All return edges | Longest chain from any time |
| --- | --- | --- | --- | --- | --- | --- |
| 463964 | 47120 | 10 | 260 | 4 | 17 | 1 |
| 572072 | 58100 | 10 | 260 | 2,10,11 | 291 | 3 |
| 42663920682412258583204444 | 4333054444307495012356700 | 43 | 953 | 2,11,12 | 1612 | 4 |

The displayed endpoints are 238545, 894483, and
150088733882656662230398737. The first and third are lifetime
maxima. The second output's lifetime maximum is 1208925, below twice
894483. Therefore no later choice of return length can renew these
final windows. At or after the cycle, positive forcing and endpoint
values at most three preclude a gain-two return from any start at
least two, so no infinite tail was omitted.

The stricter test with slope $1/3$ and endpoint payment
$Z(a+N)^3\le2^{2N}$ has no initial return for the first or third
input; the second first qualifies at length 31, endpoint 849063.
Allowing the already available depth budget $C$ at the endpoint and
the full slope $4/3$ repairs that unnecessary restriction. It does
not repair the infinite supplier.

These are finite-prefix sources, not positive ordinary sources with
the stipulated infinite binary future. Their convergence refutes an
unconditional renewal rule on finite prefixes, not the actual
minimum-H2 supplier. Their coarse $C$ values also make depth checks
easy; successful finite windows are evidence of legality, not
statistical evidence for infinite renewal.

## Product crossings alone

Another literal selector is the first native time $\phi(i)$ for which
$\mu_Z(\phi(i))\ge\lambda^i$, with $\mu_Z(s)=3^{O(s)}/2^s$.
Since $\lambda>3/2$, its selected times strictly increase and
$1\le\mu_Z(\phi(i))/\lambda^i<3/2$. Both prime exponents may drift.
The same exact intercept recurrence applies.

For the twelve-block source in the table, the first clocks are
$2,6,13,20,25$, with lengths $2,4,7,7,5$. Their final affine state is
$(1024/729,-4247/729)$. The output's full product maximum is

$$
\frac{3^{19}}{2^{25}}=\frac{1162261467}{33554432}<\lambda^6.
$$

Thus the sixth crossing fails within the twelve-block input. The first
missing crossings for outputs 47120 and 58100 are three and five.
Infinite availability is exactly unboundedness of the output products,
which
[[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_index|L9133 identifies with ordinary positive divergence]].
The selector therefore does not manufacture the missing growth.

## What would advance the supplier

The finite-return consumer removes the need to assert an all-future
cone before certifying depth, and explicitly permits unbounded state.
It leaves the original-source arithmetic gap unchanged. A next
argument must use the fixed minimum-H2 source to force renewal with
one fixed price, or derive a different sufficient future-count bound.
More finite returns alone cannot establish that implication.
Arbitrary-H2 extraction remains a separate gap of this binary route.

For $3x-1$, negative forcing breaks product-to-value growth. For
$5x+1$, the tail base becomes $125/32>1$. The construction also uses
$2-243/128=13/128>0$, which fails with multiplier five. These are
precise points where the proved consumer and smaller-source construction
use plus-three arithmetic; they do not prove the supplier.

## Transported defects and original credit

The [[research/g2_native_remainder/transported_defects/_index|transported-defect analysis]]
keeps count, endpoint height and product gain separate. It gives a positive
normalized carry floor paid by the first binary source switch, an ordinary
nonrepetition forcing budget, and exact rational cancellation witnesses.
Those bounds leave the joint renewal supplier open. Its delayed inverse
and state-dependent recoding repairs retain their complete original prices.
