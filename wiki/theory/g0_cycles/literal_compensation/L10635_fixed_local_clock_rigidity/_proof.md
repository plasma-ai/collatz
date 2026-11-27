---
name: theory/g0_cycles/literal_compensation/L10635_fixed_local_clock_rigidity/_proof
desc: "The three-value dyadic identity forces a fixed full-language linear clock law to have singleton support."
tags: []
sources: []
created: 2026-10-29T13:59:38Z
updated: 2026-10-29T13:59:38Z
---

# theory/g0_cycles/literal_compensation/L10635_fixed_local_clock_rigidity/_proof

***

## Full-language restriction


Fix finite coefficients a_0,...,a_r, with arbitrary signs, not all zero.
Suppose the SAME coefficients satisfy

    G(e_0,...,e_(r-1))
       = a_0 + a_1 2^e_0 + ... + a_r 2^(e_0+...+e_(r-1))
       in {2^h : h integer}

for EVERY window over {1,2,3}. Then exactly one coefficient is nonzero,
and that coefficient is a positive power of two. The associated normalized
target is only a physical source phase shift. Multiplying the whole law by
a fixed nonzero scale does not alter the conclusion about support.

Here is the elementary three-value fact. If B+2L, B+4L and B+8L are all
positive powers of two, write them 2^p,2^q,2^r. They satisfy

    2^r - 3*2^q + 2*2^p = 0.

If q<p, the expression 3*2^(q-p)-2 is negative. If q=p, all three values
agree and L=0. If q>p, the equation is
2^(r-p)=2*(3*2^(q-p-1)-1). For q-p>=2 the right side has valuation one
and exceeds two, so it cannot be a power of two. Thus q=p+1,r=p+2,
and B=0. The only possibilities are a constant affine law or one
proportional to its argument.

Now take the greatest index r with a_r nonzero and fix the preceding
r-1 letters. Vary the last letter through 1,2,3. In the three-value fact,
L=a_r 2^(e_0+...+e_(r-2)) is nonzero. Consequently the preceding sum B
is zero for every prefix. Varying the last letter of B forces a_(r-1)=0,
and repeating this argument forces every lower coefficient to vanish.
The remaining a_r must itself be a positive power of two. If r=0 the
conclusion follows immediately.

To spell out the consequence, on a cyclic source word define the weighted
shift by (Hv)_i=2^e_i v_(i+1). The actual source equations are
(H-3I)x=b*1. For f(H)=sum_j a_j H^j, commutation gives
(H-3I)f(H)x=b*f(H)1. Its forcing vector is precisely
G_i=sum_j a_j 2^E_i(j). When G_i=2^h_i, division by G_i therefore gives
a normalized target row with exponent e_i+h_(i+1)-h_i.

The classification makes f(H)=a_r H^r (using r for its one supported
index). Then G_i=a_r 2^E_i(r), the normalized value is y_i=x_(i+r),
and the target exponent is e_(i+r). Thus it is a physical phase shift
and supplies no strict original rank decrease.

The universal quantifier over all windows is essential. This statement
does not cover a coefficient law chosen from the entire source, multiple
charts with paid entry and exit, unequal local source and target odd counts,
or a restriction derived from the complete ordinary integer admission.
It is a reason to use the variable-chart repair, not a proof that ordinary
source conditioning cannot select a useful literal return.

## Verification record

This is an author-recorded full proof, without independent review. The
supplementary finite test in the coprime-packet evidence checks all
(p,q,r) in [-8,8]^3 and obtains the 32 solutions allowed by the argument.
No finite test is used to infer the universal quantifier.
