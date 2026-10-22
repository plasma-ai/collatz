---
name: theory/g1_tower/L759_denominator_exit_certificate/_proof
title: Denominator growth from a monomial Bezout certificate
desc: |
  Evaluate an integral certificate at a point that is a unit away
  from 2 and 3. Only its constant arithmetic factor can cancel
  the corresponding part of the row denominator.
tags: []
sources: []
created: 2026-10-20T20:19:31Z
updated: 2026-10-20T20:19:31Z
---

# Denominator growth from a monomial Bezout certificate

***

This is the author proof of
[[theory/g1_tower/L759_denominator_exit_certificate/_index|L759]],
by Plasma AI. Use the notation on the card.

## 1. Cancellation at each prime

Fix a prime p other than 2 or 3. Then q is a p-adic unit,
and every integer polynomial evaluated at q is p-integral.
Evaluation of the certificate gives

```text
U(q)P(q)+V(q)Q(q)=m q^s.
```

Therefore

```text
min(v_p(P(q)),v_p(Q(q)))<=v_p(m).                   (1)
```

For a zero P(q), interpret its valuation as infinity.
Because D is a p-adic unit, v_p(J)=v_p(Q(q)).
The p-part cancelled from the denominator in

```text
xi=-N P(q)/(D Q(q))
```

has exponent

```text
min(v_p(J), v_p(N)+v_p(P(q)))
  <= v_p(m)+min(v_p(J),v_p(N)).
```

The elementary inequality follows either when v_p(J)<=v_p(m),
or from (1), which then bounds v_p(P(q)).
Thus the reduced denominator of xi has p-adic valuation at
least

```text
v_p(J)-v_p(m)-min(v_p(J),v_p(N)).
```

Multiplying these lower bounds over p other than 2 and 3
proves

```text
den_(>3)(xi)>=J_[6]/[m_[6] gcd(J_[6],N)].
```

Negative local lower exponents cause no problem; the asserted
lower bound is a positive rational number, while the actual
denominator is an integer. Since N>0 and the gcd is at most
N, the weaker bound on the card follows.

If den(y) divides b, its part outside 2 and 3 is at most
the corresponding fixed part of b. A lower bound tending
to infinity eventually exceeds it, proving xi!=y.

## 2. A resultant is sufficient but can greatly overprice m

If P,Q are coprime over Q, their nonzero resultant admits an
integral polynomial Bezout identity. It therefore supplies m
and s=0. This is only a sufficient certificate. Odd factors
of the resultant can come from a common root at zero modulo
a prime. They need not divide the evaluated gcd at q, since
q is a unit at that prime.

Here is an elementary way to remove such an extraneous prime.
Suppose

```text
Res(P,Q)=epsilon 2^u 3^v p^e,
epsilon in {1,-1},          p>3 prime,
gcd(P mod p,Q mod p)=z^t.
```

The gcd is made monic. Polynomial Bezout over F_p, lifted
coefficientwise to Z, gives polynomials A,B,T with

```text
AP+BQ=z^t+pT.
```

In the quotient ring Z[z]/(P,Q) one has z^t=-pT.
Raising to the e-th power and using the integral resultant
identity shows

```text
2^u 3^v z^(te)=0
```

in that quotient. Equivalently, an integral monomial Bezout
certificate exists with m=2^u 3^v and s=te.
This argument supplies the explicit arithmetic factor
m_[6]=1. Merely knowing that P and Q are coprime over Q
would not supply it.

An even shorter verification for the evaluated gcd is available
in this one-prime case. A prime outside 2 and 3 dividing both
evaluations would divide the resultant, so it would have to
be p. But their gcd modulo p is z^t, whose only root is zero,
whereas q modulo p is nonzero. Hence no such prime divides
both evaluations. This proves the needed cancellation bound
without constructing the potentially large Bezout polynomials.

## 3. What remains to be supplied

The class tested by this result is different from the small
comparison models in
[[theory/g1_tower/L758_small_model_literal_exit/_index|L758]].
It permits arbitrary degrees and signs, provided its integral
certificate and evaluated denominator meet the stated bounds.

Neither a small determinant-root multiplicity nor formal
independence implies these bounds. A denominator with a large
power of 2 or 3 may have a small J_[6]; a large m_[6] can
absorb the remaining denominator. Both quantities have to be
controlled on the actual selected row. This proof makes no
claim that the binary ratio condition always supplies that
control.
