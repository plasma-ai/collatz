---
name: theory/g0_cycles/L10891_internal_response_terminal_bound/_proof
desc: "Argument and exact qualifications for L10891."
tags: []
sources: []
created: 2026-10-29T00:48:18Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10891_internal_response_terminal_bound/_proof

***

The complete author argument is section 1 below. The opening paragraph of [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/terminal_slopes|terminal slopes]] and [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the literal-source conventions]] state its definitions and all retained hypotheses.

The identity 3w0=(3P+1)Lambda-lambda0 controls the full cyclic slope. The large bottom coefficients become locally bounded only after division by the top multiplier. This is not a bound on their unscaled height.

Verification record: author derivation and exact rerunnable evidence only. The finite local cover used by L10894 is exhaustively checked by the owning entry point; it is not an independent review or ordinary integer coverage. No external source proof is accepted or promoted.

## 1. Local terminal slope without an after-top window

**Standing: proved, deterministic author lemma.** This applies to two
actual canonical presentations or ordinary pairs, including primitive
division, two-active reductions, fallbacks, and labels canceled in their
difference. It is not asserted here for every bounded triangle-plus-pair
enlargement.

Cluster the union of the two presentations' labels before canceling
combined coefficients. Alternatively reduce a two-active presentation to
its actual pair first and retain its inactive labels wherever the original
recipe needs them. Do not silently take the width of a smaller canceled
support. Let C0,...,Cr, r>=1, be in temporal and height order with local
spans O(Theta). Assume Q on **every internal gap** only:

    |w_j|<=B mu_(b_j), B<=2^(C_q Theta),
    w_j=P Lambda+(1/3)sum_(k>j)lambda_k.

Let W be the full presentation height span, L0,Lr the height widths of the
first and last clusters, and t the first label in Cr. Actual normalizers
satisfy |u|<=1/2. Each primitive canonical coefficient is at most 2^(W+1)
in modulus, including the fallback; pairs meet the same bound. At most
six contributions occur before cancellation. For x0>=1, DENS gives

    mu_i/mu_t=(x_i/x_t)*(x0+A_t)/(x0+A_i)
               <=65*x_i/x_t.

Since the minimum height is in C0 and the maximum in Cr,

    |lambda_0|/mu_t <= 780*2^(L0+Lr).                 (LB)

In particular, the globally large lowest coefficients become locally
bounded after division by the TOP multiplier. This is not the false
claim that the lowest coefficients themselves have local height.

The two exact identities

    3w0=(3P+1)Lambda-lambda0,
    lambda_r=3(w_(r-1)-P Lambda)

give |P Lambda|<=|w0|+|lambda0|/3. For an earlier nonclosing label i<t,
DENS gives mu_i/mu_t<=8. Thus

    |lambda_r/mu_t| <= 48B+780*2^(L0+Lr).             (LAST)

Every intermediate slope has the usual local bound from
lambda_j=3(w_(j-1)-w_j). The final response w_r=P Lambda is never
assumed small and no free block after the last label is used.
