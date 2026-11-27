---
name: theory/g0_cycles/L12360_binary_first_floor_coverage/separation
desc: "Complete-divisor pair transport, binary valuations, past packing and the precise first-floor consumer."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:16:49Z
---

# theory/g0_cycles/L12360_binary_first_floor_coverage/separation

[[theory/g0_cycles/L12360_binary_first_floor_coverage/_index|The coverage statement whose consumer is analyzed here]]

***

These elementary lemmas justify the quotient language and the finite
all-pairs reduction. They do not select a small quotient uniformly.

## Whole-source payment

For a positive word $w=(e_0,\ldots,e_{K-1})$, put
$A=\sum e_i$, $S_i=\sum_{j<i}e_j$ and

$$
D=2^A-3^K>0,\qquad N_0=\sum_{i=0}^{K-1}3^{K-1-i}2^{S_i}.
$$

The rotated numerators obey $2^{e_i}N_{i+1}=3N_i+D$.
With $G=\gcd(N_0,D)$, all rotations have this same gcd with $D$;
$G$ and $D$ are prime to six. The actual native odd phases are
$X_i=N_i/G$ at forcing $c=D/G$. Ordinarity is the condition $D\mid N_0$
on this entire source, equivalently actual $c=1$.

If distinct rotations $i,j$ have a common future of length $n$ and sum $b$,
subtracting their complete rows gives

$$
2^b(N_{j+n}-N_{i+n})=3^n(N_j-N_i).
$$

The endpoints are odd. Therefore the oriented quotient

$$
T=\frac{N_j-N_i}{2^{b+1}}
 =\frac{N_{j+n}-N_{i+n}}{2\cdot3^n}
$$

is an integer, and $G\mid T$. The same payment holds after dividing a
nonzero phase difference by all of its factors of two and three. This
assertion is valid for nonbinary words as well. It is payment by the full
source gcd, not by a selected divisor of the closing seam.

For $M=2^a3^h$ and positive paid $U$, let $r_M$ be the least positive
representative of $UD^{-1}$ modulo $M$. At an ordinary source $U/D$ is a
positive integer in that class, so

$$
U\ge r_M D.
$$

Thus $0<U<r_MD$ is a valid complete-source exclusion. The statement that
some such inequality always occurs is an additional selection assertion.

## Exact binary valuations and complete pair search

Assume now that $w$ is primitive and binary. Let $f,p$ be the maximal common
future and past lengths of two distinct cuts, and $b$ the sum of the $f$
future letters. At their first unequal future letters one exponent is one
and the other two. The next odd rows imply that the current difference has
2-adic valuation one. Transporting back through the common future gives

$$
v_2(N_j-N_i)=b+1.
$$

At the first unequal past letters, the new endpoints are congruent to
$2c$ and $c$ modulo three. Since $3\nmid c$, their difference is a unit
modulo three. Each subsequent common row raises its 3-adic valuation by
one. Consequently

$$
v_3(N_j-N_i)=p,\qquad
U_{ij}=\frac{|N_j-N_i|}{2^{b+1}3^p}.
$$

Shifting both cuts back by $p$ represents this same $U_{ij}$ as a
common-future quotient $T$: the shift contributes $2^s/3^p$ to the
numerator difference and $2^s$ to its binary divisor. Any shorter prefix
quotient is a positive product of powers of two and three times some
fully stripped quotient. For any positive integer $k$,
$r_M(kU)\le k r_M(U)$. Hence multiplication cannot improve the ratio
$U/(r_MD)$. Searching all fully stripped phase pairs and searching all
common-future quotients have the same minimum first-floor ratio.

For the latter search, group rotations by their shared cyclic future.
Within one group, divide all differences by $2^{b+1}$ and sort actual
$N_i$ values. For each ordered residue class, only the nearest preceding
value in each possible other class can minimize the positive ratio.
Recursing through the cyclic prefix tree therefore checks every relevant
pair without assuming that global range represents a local difference.

Let $R$ be the longest repeated cyclic factor. The concatenated common
past and future repeats, so $p+f\le R$. The binary letters give $b\le2f$,
and therefore

$$
2^{v_2(N_j-N_i)}3^{v_3(N_j-N_i)}
 \le 2\cdot4^{f+p}\le2\cdot4^R.
$$

This is the exact bound used to prune the all-pairs audit. Its proof uses
binary letters, both cyclic contexts and the full source. For nonbinary
words the displayed maximal valuation equalities need not hold.

## Past packing and its limited sharpness

More generally let $X_i$ be distinct odd integral phases of a primitive
binary $3x+c$ cycle, with signed odd $c$ allowed. Equal pasts of length $L$
give endpoints congruent modulo $2\cdot3^L$. With
$W=\max X_i-\min X_i$, there are at most $2^L$ past classes and hence

$$
K\le2^L\left(1+\left\lfloor\frac{W}{2\cdot3^L}\right\rfloor\right).
$$

For $K\ge2$, taking $L$ to be the first integer with $2\cdot3^L>W$
gives

$$
W\ge2\cdot3^{\lceil\log_2K\rceil-1}
 \ge\frac23K^{\log_2 3}.
$$

If $3\nmid c$, binary pasts of length $L$ yield distinct endpoint
residues modulo $3^L$: compare the most recent unequal letter, then
transport through the equal suffix. Their odd representatives in
$[1,2\cdot3^L)$ realize those past congruences. This sharpness statement
does not provide compatible binary futures, exact closed rows, or an
ordinary orbit. It is not a barrier to selection using the full source.

The packing argument retains the $3x-1$ cycle through five. A
multiplier-five analogue uses powers of five, not three. The strict
positive residue floor uses the actual sign and the positivity of $U$;
no positive-unit-three floor is transferred to a signed control.
