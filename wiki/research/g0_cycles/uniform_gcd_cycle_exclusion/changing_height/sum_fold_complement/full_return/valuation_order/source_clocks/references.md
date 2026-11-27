---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/references
desc: "The telescoping defect retained by changing minus-map references, and why mean exponent two does not bound the rational reference."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:03:59Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/references

For a normal signed prefix of length $q$, exponent sum $P$, partial
sums $A_i$, and affine numerator $R_q$, choose arbitrary reference
values $k_i$. Define

$$\delta_i=3k_i-1-2^{\alpha_i}k_{i+1},\qquad
E=\sum_{i=0}^{q-1}3^{q-1-i}2^{A_i}\delta_i.$$

Telescoping gives

$$E=3^qk_0-R_q-2^Pk_q,$$

$$3^q(ck_0-v)-2^P(ck_q-z_q)=cE.$$

The defect modulo $2^P$ depends only on the initial reference and the
actual prefix. Interior resets cannot change it. Dropping the defect is
invalid when $\nu_2(E)<P$. Arbitrary rational initial references can
remove it, but then the unrestricted reference denominator is again the
arithmetic left open by
[[theory/g0_cycles/L2333_fixed_core_tail_certificate/_index|the fixed-core tail theorem]].

The [[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_refutation|retained height-31 difference word]]
begins with $(2,2)$, whose
numerator is seven and exponent total four. For the ten positive minus
cycle phases $k_0=1,5,7,17,25,37,55,41,61,91$, the valuations of
$9k_0-7$ are

$$1,1,3,1,1,1,3,1,1,2.$$

All lie below four. Appending further positive exponents adds numerator
terms divisible by $2^4$ and multiplies the old defect by an odd power
of three, so these clocks persist through the entire prefix. No chain
starting at one of those ten phases yields a homogeneous high clock,
regardless of its intermediate reference choices. This does not rule out
a source-coupled new reference family or a proof controlling the defect.

Mean exponent two also fails to bound the reference numerator by a
constant multiple of $2^{E_\gamma}$. For
$\gamma=(r,1^{r-2},2)$, $E_\gamma=2r$ and
$p=R_\gamma+2^{2r}$, but

$$p/2^{2r}\ge(3/2)^r/9,$$

by retaining the first term following the large initial exponent.
This grows without bound. For the contrasting word $\gamma=2^r$,
$p=2\cdot4^r-3^r$. The tail theorem's first comparison fails with
zero appended normal ones and passes after one for every $r\ge1$.
The respective left-minus-right differences are

$$-4\cdot12^r+3\cdot9^r<0,\qquad
8\cdot16^r-14\cdot12^r+9\cdot9^r>0.$$

Divide the second by $9^r$; its quadratic is
$8x^2-14x+9>0$ for $x=(4/3)^r$, since its discriminant is
negative. Thus the arrangement of the prefix matters, even with its mean
fixed. The separate all-normal-exponents-at-least-two theorem continues
to cover $2^r$; this failed bound does not invalidate it.

These exact failures replace a proposed homogeneous chain or scalar
mean classification. They do not prove that all stronger reference methods
fail. A retained signed-defect estimate or a source-conditioned exhaustion
would be an additional input, not a consequence of these identities.
