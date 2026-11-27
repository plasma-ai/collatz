---
name: theory/g0_cycles/L12359_finite_native_source_norm_controls/_proof
desc: "Specified native-source records and full-algebra norm cells give finite controls without an ordinary coverage theorem."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12359_finite_native_source_norm_controls/_proof

***

## Replaying found sources

The exact input records specify forcing, minimum, word, length and total.
Every record is reconstructed from $cN/(2^A-3^K)$ and every actual valuation
is checked, including closure and least period. The filter and counts in
the statement are then finite set calculations. They say nothing about
cycles absent from the input list.

The input was obtained from odd $c\le3000$, $3\nmid c$, odd starting values
at most $20000$, walk limit $4000$ and height cutoff $10^{40}$. These search
bounds explain provenance, not exhaustiveness. The evidence needs no such
walk search to verify the supplied cycles. A minimum bound alone does not
remove the height cutoff from an earlier walk search.

## Complete enumeration inside each tested cell

For a complete positive source with minimum $m$,

$$
2^A=\prod_i(3+c/X_i)\le(3+c/m)^K.
$$

Let $B$ be the largest integer with $(3B+c)^K\ge2^AB^K$.
Its exact value is found by integer doubling and bisection. Every cycle in
this fixed $(c,K,A)$ cell has an odd minimum at most $B$. Starting at every
such odd integer, running exactly $K$ steps and checking total $A$ and
closure enumerates the cell without a height cutoff. Deduplicate by the
minimum, and count every primitive period rather than every displayed
length when counting rotated presentations.

Independently, enumerate positive compositions modulo the full source gcd
$G$. The dynamic state $(i,S,r)$ appends a letter using
$r_{\rm new}=3r+2^S\pmod G$, and only states with final total $A$ and
residue zero are accepted. The resulting count must equal the sum of
primitive periods of the enumerated cycles, since
$D\mid cN$ is equivalent to $G\mid N$ at $c=D/G$.

The distinct tested cells with nontrivial $G$ give:

| $c$ | $K$ | $A$ | $G$ | Admitted presentations |
|---:|---:|---:|---:|---:|
| 59 | 6 | 10 | 5 | 36 |
| 233 | 8 | 13 | 7 | 120 |
| 499 | 10 | 16 | 13 | 410 |
| 1753 | 12 | 20 | 295 | 300 |
| 2617 | 9 | 15 | 5 | 504 |

There are two binary records in the $(499,10,16)$ cell. All $22$ binary
records have a nonbinary target; the sole failure of the additional
$b\ge2$ condition is the $c=5,(K,A)=(3,5)$ cell.
Nonbinary target existence by itself does not assert strict primitive rank.
The separate $c=355,(17,27)$ cell has bound $52103$ and exactly $23$ cycles;
its least pair $(b,m)$ with $\gcd(m,355)=1$ is $(5,13781)$.

## Full-algebra norm computation

For each binary necklace form
$P_w(z)=\sum_i2^{S_i}z^{K-1-i}$ in
$\mathbb Q[z]/(z^K-2^A)$. Its multiplication matrix has columns obtained by
multiplying by $z^j$ and reducing $z^K=2^A$.
Exact Bareiss elimination gives its determinant. For a nonzero determinant,
remove all factors of two and three to get the six-free absolute norm.
All binary necklaces in each cell are enumerated directly; the table in
the statement is a complete finite calculation.

In the coprime cells an independent Kummer-coordinate matrix gives the same
six-free norm. That coordinate routine explicitly rejects noncoprime counts,
even under optimized Python. The seven zeros in $(16,26)$ are repeated
$(8,13)$ presentations; L12355 separately supplies primitive zero-norm
examples. No norm-zero value is treated as a positive exclusion bound.

The boundary word $22$ has $D=N=7$, whereas $13$ has numerator five.
Thus dropping target admission at unit forcing is invalid. Also
$(122)^4$ has count $75582<G=103427$: even repetitions alone prevent
inferring ordinary coverage from a supposed absence of a sparse regime.
The primitive construction L12352 removes that repetition restriction.

## Finite multiplier comparison

In each of the coprime cells $(13,21)$ and $(14,23)$, exhaust all positive
necklaces with $b<A-K$. The Kummer polynomial of a word is obtained by
reducing exponents $KS_i-Ai$ modulo $K$ in $\mathbb Q[\theta]$,
$\theta^K=2$, and multiplying by a power of two to clear negative
exponents. Because the counts are coprime, the residue positions are
distinct. For each binary source and each lower-block target, a necessary
condition for a quotient in $\mathbb Z[1/6][\theta]$ is divisibility of
the six-free norms. Every surviving pair is divided by an exact rational
linear solve; every coefficient denominator is checked and every accepted
quotient is multiplied back.

The numbers of binary sources with some such target are $60$ of $99$ and
$89$ of $143$. Restricting to sources whose six-free norm is at least the
number of lower-block target necklaces leaves $42$ and $60$ sources, of
which $5$ and $12$ have a target. None of those restricted sources has a
unit quotient. These are exact finite counts, not evidence that every
coexistence is statistical or that ordinary sources lack a multiplier.
The explicit sparse source and target of L12352–L12353 rule out the broader
claim that sparse native conditional occupancy cannot occur.
