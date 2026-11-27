---
name: research/g0_cycles/shared_integer_values/coupled_pencils/content_split
desc: >-
  Exact cyclotomic splitting of coefficient contents, with capped valuations
  and the distinction between an identity and a strict-divisor estimate.
tags: []
sources: []
created: 2026-10-27T22:30:54Z
updated: 2026-10-27T22:30:54Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/content_split

Use the [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|closed-source notation]]
and the actual states of
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]].
The statement below is
[[theory/g0_cycles/L2528_cyclotomic_coefficient_content/_index|L2528]],
author-recorded at tier zero. It does not provide a strict divisor bound.

## Coefficient-content identity

Put `Psi_d(X)=3^phi(d)*Phi_d(X/3)`, a monic integer polynomial, and

```text
G(X,Z)=P_h0(X)+sum_(j=1)^(r-1) Z_j P_hj(X),
R_d(Z)=Res_X(Psi_d,G),
b_(d,p)=v_p(content_Z R_d),
```

with `v_p(0)=infinity`. For every prime power `p^k || D`,

```text
v_p(gcd(D,Pcal_r)) = min(k, sum_(d | K+1) b_(d,p)),
min(k,b_(1,p)) = v_p(g).
```

Consequently, if `a_(p,r)=sum_(d>1, d | K+1) b_(d,p)`, then

```text
v_p(gcd(D,Pcal_r)) = min(k, v_p(g)+a_(p,r)).
```

This last expression uses a capped true valuation. It does not assert
`b_(1,p)=v_p(g)` when `g` already contains all of `p^k`.

To prove the first equality, reduce the monic anchor modulo `p^k`:

```text
F_+ = X^(K+1)-3Q
     = X^(K+1)-3^(K+1) (mod p^k)
     = product_(d | K+1) Psi_d(X) (mod p^k).
```

The resultant is an integer polynomial in the coefficients of its two
inputs. Hence its congruence is coefficientwise in the independent Z_j,
and multiplicativity in the first input gives

```text
Res_X(F_+,G) = product_(d | K+1) R_d(Z) (mod p^k).
```

The p-adic valuation of the content of a product of integer polynomials
is the sum of their content valuations. Divide out each smallest power
of p and reduce modulo p: the product of the resulting nonzero
polynomials over a field is nonzero. This proof also covers several
indeterminates; if one factor is identically zero, use valuation infinity.
Coefficientwise congruence preserves content valuations truncated at k.
Removing factors two and three has no effect since `gcd(D,6)=1`.

For d=1, `R_1(Z)=G(3,Z)`, up to the irrelevant resultant sign.
The integral odometers give `h_j=2^j f-Mu_j`, and telescoping all
rows, including the closing row, gives

```text
P_(Mu_j)(3)=D*u_(j,0),
P_hj(3)=2^j*N_0-D*u_(j,0).
```

Thus `gcd(D,content_Z G(3,Z))=gcd(D,N_0)=g`. If `v_p(g)<k`,
the true piece has that exact valuation; if `v_p(g)=k`, both displayed
formulas are already saturated at k. This proves the identity.

## Intersection with the other members

For each member of C_2, the corresponding single-polynomial identity
uses divisors of K or K+1, as in the
[[research/g0_cycles/shared_integer_values/coupled_pencils/linear_coordinates|single-member splitting]].
Let a_p be the minimum of their five sums of d>1 valuations and
a_(p,r) above. Taking the minimum of the six capped valuations proves

```text
v_p(gcd(D,Jhat_r)) = min(k, v_p(g)+a_p).
```

The same reasoning applies to the lower anchor: modulo D it is three
times `X^(K-1)-3^(K-1)`, and the extra resultant factor is a power
of three. No prime power dividing D is discarded.

The d>1 factors need not represent distinct residue roots. When p
divides d, a scaled cyclotomic polynomial can reduce at X=3 itself.
The identity remains valid with these multiplicities. It is incorrect
to treat every d>1 term as information independent of the true piece.

## What the identity does and does not settle

On the full domain of
[[theory/g0_cycles/L2526_strict_coupled_pencil_supplier/_index|L2526]],
define NoAlias_3 to mean that whenever `g<D`, some prime power
`p^k || D` satisfies `v_p(g)+a_p<k`. Then

```text
L2526 holds if and only if L526 and NoAlias_3 both hold.
```

Indeed, `g=D` makes every capped valuation complete. Otherwise
strictness is exactly the stated missing-prime-power condition. The
closed-source reduction identifies absence of domain words with `g=D`
with L526. This is a logical decomposition of a sufficient condition,
not a proof of either conjunct. In particular, no strict weakening of
L526 has been established.

The decomposition does not prohibit an estimate of Jhat_3 from the
actual forcing and carries. A certificate's divisibility by the unknown
g is the reason a strict bound would exclude an integer cycle, not a
reason such a bound is impossible. Likewise, an identity valid on
rational sources may be combined with an integer or size inequality.
More observations can reduce the alias contribution; whether their
matching-dependent arithmetic also supplies a useful uniform estimate
remains open. The identity gives no bound on primes outside D or on the
full numerical size of Jhat_3.

## Finite checks and controls

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence entry point]]
reconstructs the full two-state coefficient polynomial on every one of
the 215 primitive sources with `3<=K<=9` in its two stated total cells,
and on the 17-state four-observation counterexample. It checks all
cyclotomic content factors and every prime power dividing D. Additional
boundary examples include a nonprimitive source and the word
`(1,1,1,5)`, whose D=175 and g=5 test a partially saturated five
valuation at the ramified upper degree five. Two-variable coefficient
interpolation on the boundary examples tests the three-state identity.
Finite replay is not the proof of the all-r statement above.

The proof uses integral odometers and exact cyclic closure, but no
cycle-exclusion premise. With physical forcing c, g becomes
`gcd(D,c*N_0)` throughout. Signed controls may use their algebraic
rows without invoking positive-dissipation stabilization. For multiplier
five, replace three by five and strip only two and five; D may then
have a factor three. Thus the signed, changed-multiplier, offset-five
and offset-59 integer cycles retain their complete physical divisor.
The 27 transient lacks a closing row and supplies no cyclic anchor.
