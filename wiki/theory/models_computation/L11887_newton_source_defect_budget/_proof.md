---
name: theory/models_computation/L11887_newton_source_defect_budget/_proof
desc: "An exact alternating-coefficient identity prices negative Newton differences at the unchanged native source."
tags: []
sources: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:46:01Z
---

# theory/models_computation/L11887_newton_source_defect_budget/_proof

***

For k>=0 define

    W_k(x)=sum_(j=0)^k [8(x-1)]^j,
    M_k=8^(k+1),
    L_k=[16^(k+1)+(-1)^k-17]/34.

Here L_k is a nonnegative integer (including L_0=0). The operator identity
8 Delta g=g+e gives, whenever the first k+1 native digits exist,

    M_k Delta^k f_0 = g_0 + W_k(E)e_0.                    (NS)

This is an exact joint source-and-word identity. It does not replace g_0 by
the least lift of a longer word.

Write W_k(x)=sum_(i=0)^k w_(k,i)x^i. Every coefficient is nonzero with sign
(-1)^(k-i). Indeed W_0=1 and W_(k+1)=8(x-1)W_k+1: two neighboring
coefficients have opposite signs, so their contributions add with the required
new sign; the constant term 1-8w_(k,0) has the same property. Also

    sum_i w_(k,i)=W_k(1)=1,
    sum_i |w_(k,i)|=(-1)^k W_k(-1)
                      =[16^(k+1)+(-1)^k]/17.

Consequently the negative coefficient mass is exactly L_k. Let e* have digit
one at the negative coefficients and zero at the positive coefficients, and
define the nonnegative, integer weighted mismatch cost

    D_k(e)=sum_i |w_(k,i)| 1_{e_i != e*_i}.

Then (NS) becomes

    M_k Delta^k f_0 = g_0 - L_k + D_k(e).                 (NSD)

In particular a negative initial kth difference satisfies the exact budget

    g_0 + D_k(e) <= L_k - M_k.                           (NEG)

This gives a finite source set for each k, with no assumption on the later
digits. The weaker inequality using only g_0 can lose the central weighted
digit information; that information is retained in (NEG).

As a convenient order bound, positivity and integrality give

    Delta^k f_0 >= -floor(2^k/17).                        (LOW)

To check the rounding, L_k/M_k = 2^k/17 + [(-1)^k-17]/(34 M_k),
whose second term is negative. Thus (g_0-L_k)/M_k > -2^k/17, and
2^k/17 is never an integer. All statements also hold at every admissible
shift of the same original path.

In particular Delta^k f_j>=0 for 0<=k<=4 whenever those differences exist.
The fourth-order conclusion is sharp as an unconditional order assertion.
The ordinary source g_0=42432 has digits 001000 and increments

    5304,5967,6713,7552,8496,9558;

its fifth difference is -1. Its terminal state 86022 admits no next binary
digit. Higher-order negativity is not an error caused by rounding the source.

Integrality is essential: the positive real source g_0=1 with formal digits
01010 has Delta^4 f_0=(1-30840)/32768<0. For digits in {0,...,K}, the
negative mass in (NS) is K L_k; the binary fourth-order conclusion cannot be
transferred to the eight-digit controls.

The polynomial identity is the original-source version of the sharp remainder formula in [[theory/models_computation/L11867_sharp_native_difference_threshold/_index|L11867]]. The retained proof above derives it directly from the native recurrence; the weighted source budget and finite-order cone are its stated consequences.
