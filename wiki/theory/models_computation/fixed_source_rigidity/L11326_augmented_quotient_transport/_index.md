---
name: theory/models_computation/fixed_source_rigidity/L11326_augmented_quotient_transport
title: "L11326: Augmented quotient transport"
desc: "Exact block transport retains future digit residuals, both original affine coordinates and the full boundary price."
tags: []
sources: []
id: "L11326"
statement: "Let q=2^s, s>=1, p>q odd, and q*y_(j+1)=p*y_j+(p-q)*e_j be one positive ordinary integer path with e_j in {0,1}, y_0=(a*n+b0)/h, a,h positive integers and n fixed. Define U_(R,k)=ker_Q(e_(j+i))^t, F_(R,k)(lambda)=(a*sum_j lambda_j*p^j*q^(R-j), odd(h)*sum_j lambda_j*y_j/q^k), and Q_(R,k)(u,v)=min odd(h)*sum_j |lambda_j|*y_j/q^k over that fiber in U_(R,k), with infinity for infeasibility. For Rprime=R+b and kprime=k+d, b,d>=0, let G,J be the new digit-contact matrix restricted to old and added rows, U_b,V_b the new boundary image coefficient rows, and wprime the new price weights. If A_old(eta,u,v) is the old weighted norm minimized over all rational old rows with G^t*lambda=eta and F_old(lambda)=(u,v), then Q_new(u,v)=min_z[q^(-d)*A_old(-J^t*z,(u-U_b*z)/q^b,q^d*(v-V_b*z))+sum_boundary wprime_j*|z_j|]. Every term uses the unchanged source, and the identity keeps all future residuals and all boundary coefficients."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-30T06:10:00Z
updated: 2026-10-30T06:11:00Z
---

# L11326: Augmented quotient transport

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11326_augmented_quotient_transport/_proof|_proof]]: Splitting and concatenating every old and boundary coefficient gives the exact infimal transport and its associative grouped form.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is claimed.

Let q=2^s, s>=1, p>q odd, and q*y_(j+1)=p*y_j+(p-q)*e_j be one positive ordinary integer path with e_j in {0,1}, y_0=(a*n+b0)/h, a,h positive integers and n fixed. Define U_(R,k)=ker_Q(e_(j+i))^t, F_(R,k)(lambda)=(a*sum_j lambda_j*p^j*q^(R-j), odd(h)*sum_j lambda_j*y_j/q^k), and Q_(R,k)(u,v)=min odd(h)*sum_j |lambda_j|*y_j/q^k over that fiber in U_(R,k), with infinity for infeasibility. For Rprime=R+b and kprime=k+d, b,d>=0, let G,J be the new digit-contact matrix restricted to old and added rows, U_b,V_b the new boundary image coefficient rows, and wprime the new price weights. If A_old(eta,u,v) is the old weighted norm minimized over all rational old rows with G^t*lambda=eta and F_old(lambda)=(u,v), then Q_new(u,v)=min_z[q^(-d)*A_old(-J^t*z,(u-U_b*z)/q^b,q^d*(v-V_b*z))+sum_boundary wprime_j*|z_j|]. Every term uses the unchanged source, and the identity keeps all future residuals and all boundary coefficients.

Write N=R+1 and take every digit and state through the new cut Rprime+kprime. The matrix H has N rows and k columns, H_(j,i)=e_(j+i). Boundary vectors z have b entries. All minimizations are over rational vectors and use +infinity for an empty fiber; positive state weights make every nonempty finite-dimensional fiber attain its minimum. The source denominator h is distinct from the residual vector eta.

    wold_j=odd(h)*y_j/q^k,
    wnew_j=odd(h)*y_j/q^(k+d),
    U_b,j=a*p^j*q^(R+b-j),
    V_b,j=odd(h)*y_j/q^(k+d),       R<j<=R+b.

The old augmented problem permits rows outside ker H^t. Their old residuals can be cancelled by the added boundary rows; restricting them prematurely would change the variational problem.

## Roadmap

The exact identity is proved in [_proof.md](_proof.md). The [[research/models_computation/source_arithmetic_tools/rigidity/quotient_transport/finite_comparisons|complete finite-body comparison]] tests it at every new vertex. An original-only upper bound on useful augmented fibers at cofinal native cuts, with all shifts and image cosets paid, remains open.
