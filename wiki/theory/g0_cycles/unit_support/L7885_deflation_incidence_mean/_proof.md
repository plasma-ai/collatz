---
name: theory/g0_cycles/unit_support/L7885_deflation_incidence_mean/_proof
desc: |
  Exact argument, boundary hypotheses and literal controls.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7885_deflation_incidence_mean/_proof

***

## Quotient by each whole-state direction

Let $N_i$ be the nonzero prime-valuation vector of $n_i$ away from
$2,3$. Every state exceeds one: a positive unit-3 cycle containing 1
is trivial. Pairwise coprimality makes their coordinate supports disjoint.
The original ratio columns $B_i=N_{i+1}-N_i$ have kernel
$\mathbb Q\mathbf1$ and rank $k-1$, since a prime in state $i$
forces equality of coefficients $H_{i-1}=H_i$.

The actual reductions and their endpoint divisibility are supplied by
[[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_index|L7884]].
Quotient each state's coordinate block by $\mathbb QN_i$.
All original columns vanish. Every new input divisor has nonzero image.
For a square split the factorization $n_i=u(s+\epsilon)$ has two
coprime factors greater than one. The case $u=1$ gives source input 1
or 5, both in the trivial positive orbit, and is excluded. For odd
deflation the retained input exceeds one and loses a prime by L7884.
In either case its vector is nonzero and cannot be proportional to $N_i$.

A square split has zero output image, since its successor vector is
$N_{i+1}/2$. An odd deflation has nonzero output image, by the same
lost-prime law. A fundamental source row has no added column.

## Independence by propagation

In a relation among added columns modulo the original span, the quotient
equation at state $i$ equates its new input contribution with the previous
row's new output contribution. A fundamental row has absent output;
an even-index row has output image zero. Either starts a zero following
input coefficient. Every present input image is nonzero, so zero
propagates around the cycle and kills all added coefficients.

Consequently the added $q$ columns are independent modulo the original
span, and the augmented matrix $B'$ satisfies

\[
 \ker_{\mathbb Q}B'=\{(t\mathbf1,0_q):t\in\mathbb Q\}.
\]

The only case not covered by this propagation is the full cyclic chain
of odd nonfundamental rows. L7884 then gives a retained prime and a
lost prime in every state. Their disjoint supports imply at least
$2k+2$ primes including $2,3$. No impossibility or independence theorem
is claimed for that exception or for later deflation generations.

## Balanced accepted products

Every generator has 3-character $-1$. An accepted integer product has
coefficient sum one, positive dyadic exponent, and a literal unit-gap
equation. Summing its coefficient vectors over a prime-balanced family
gives $(H,K)$ in the kernel of $B'$. Hence $K=0$ and $H=t\mathbf1$.
Integer coefficients make $t$ integral; nonempty output makes $t>0$.
The row count is $kt$, and the dyadic exponent sum is $At$.
For a balanced family using only raw originals and reductions, all new
coefficients are nonnegative and thus zero: no new raw row can occur.

This checks the extension of
[[theory/g0_cycles/unit_support/L7883_balanced_coset_mean/_index|the original source-incidence mean law]]
instead of inferring it from unchanged prime support. It permits changed
words of the same mean, and gives no normalization or descent theorem.

## Square cuts and exact rank charge

For the square-only case one can see the independence directly. Choose
$p\mid u$, $\ell\mid s+\epsilon$ in the split at state $n_i$.
The character

\[
 \chi_i(R)=\frac{v_p(R)}{v_p(n_i)}-
            \frac{v_\ell(R)}{v_\ell(n_i)}
\]

vanishes on every original ratio, equals $-1$ on this split, and is
zero on any other first split. If another split ends at $\sqrt{n_i}$,
both normalized valuations are $1/2$. Thus the new block is $-I_q$.
The full ratio rank is $k+q$: a full original relation must first have
constant coefficients from $B$, then zero coefficients from its
3-character. Also the support has at least $k+q+2$ primes.
Independent directions are not a free amplification of balanced families.

## How dependent added directions can change the mean

For any original incidence matrix with kernel $\mathbb Q\mathbf1$,
put $\alpha=A/k$. An added eligible ratio with away-prime vector $b$
and exponent $e$ has zero coefficient in every balanced relation when
$b\notin\operatorname{col}_{\mathbb Q}B$. If $b=Bq$, the additional
kernel direction $(-q,1)$ has mean defect

\[
 \delta=e-a\mathbin{\cdot}q-\alpha(1-\mathbf1\mathbin{\cdot}q).
\]

This is independent of the choice of $q$. The old mean persists exactly
when $\delta=0$. For several added columns $C$, test the exponent
functional on $BH+CK=0$; individual independence from the old span
does not imply joint independence of the new directions.

On the negative M17 support, the two M5 ratios $14/15,20/21$ have
$v_7-v_{13}$ equal to $1,-1$, while every original ratio has value zero.
One alone raises away-prime rank from six to seven without changing its
kernel; both leave rank seven on nine columns and add the actual M5
cycle of length two, exponent three. Its mean defect relative to M17
is $7\cdot3-11\cdot2=-1$. This is a control for the algebra, not a
supplier of these rows from positive unit-3 sources. Acceptance, endpoint
matching, integral normalization and strict descent remain separate.
