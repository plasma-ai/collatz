---
name: theory/g0_cycles/L2486_consecutive_norm_pencil_content/_proof
desc: >-
  Argument for L2486, with its hypotheses and limitations explicit.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2486_consecutive_norm_pencil_content/_proof

***

Let g=gcd(D,P(a)). Both F0 and F1 vanish at a modulo g, and so
does P+s(X-a). The resultant identity in Z[s,X], evaluated at a,
shows that every coefficient of both pencils is divisible by g.
The leading coefficients in s are, up to signs, D and aD. Thus their
common content divides |D|. This also covers |D|=1.

Fix a prime p dividing D and put r=v_p(D). Coprimality gives p not
dividing aA. At least one of L=K,K+1 is prime to p. Use the corresponding
binomial F. Its value at a is -D or -aD and F'(a) is a p-adic unit.
Successive root corrections with this invertible derivative give a root
alpha in Z_p with v_p(alpha-a)=r. Indeed alpha=a modulo p^r, and the
Taylor expansion with unit linear coefficient makes the first nonzero
correction have exactly the valuation of F(a).

Factor F=(X-alpha)F* in Z_p[X]. Multiplicativity of resultants gives

```text
Res(F,P+s(X-a))
 = (P(alpha)+s(alpha-a)) Res(F*,P+s(X-a)).
```

The second factor has a unit leading coefficient: up to sign it is
F*(a)=F(a)/(a-alpha), whose numerator and denominator both have
valuation r. The minimum coefficient valuation of a product equals the
sum of the two minima. To see this, divide each polynomial by its common
power of p and reduce modulo p; their nonzero reductions have nonzero
product. Therefore the chosen pencil has minimum coefficient valuation

```text
min(v_p(P(alpha)),r) = min(v_p(P(a)),r),
```

where v_p(0)=infinity and the equality follows from alpha=a modulo p^r.
This is v_p(g). The other pencil's content cannot have smaller valuation,
because g already divides every coefficient. Every prime dividing the
common content divides D, so the prime-by-prime equality proves the claim.

The argument is generic integer polynomial algebra. Positivity, connected
successors and unit forcing have not yet supplied any strict inequality.
