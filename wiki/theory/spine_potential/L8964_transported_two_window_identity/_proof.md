---
name: theory/spine_potential/L8964_transported_two_window_identity/_proof
desc: "Transport before half descent pays two complete reset windows with every original ancestor and leaves an exact labelled tail. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8964_transported_two_window_identity/_proof

***

Use positive shortcut T, lambda_t(m)=3^o_t(m)/2^t, s=1/4,
alpha=5/4, a(m)=2^v_3(m+1), v(m)=a(m)/(m+1)^alpha,
h(m)=floor(log_2 m), and B_K=[2^K,2^(K+1)) intersect positive integers.
Write phi_p=(2^(-p)+(3/2)^p)/2 and A=(3/2)^s. All extended identities
are nonnegative sums. The source-transfer notation is defined below.

Take beta=59/200, kappa=log_2 A, and nu as in
[[theory/spine_potential/L8963_transported_seed_moment/_index|L8963]].
Let sigma(n)=inf{t>=1:T^t(n)<=n/2}, allowing infinity, and let
D(n)=T^sigma(n)(n) only on completed descents. Q is the actual
completed transfer of
[[theory/spine_potential/L8953_half_descent_green_identity/_index|L8953]].
That claim's source-tail bound implies every v moment below 1/4.
The elementary bound sum_(t<h(m))lambda_t(m)^s<m^kappa/(A-1)
(the h=0 sum is empty) therefore pays E, since kappa<1/4.
Positive carry gives lambda_sigma(n)(n)<=D(n)/n<=1/2.
Here ||a||_theta means sum_n a(n)n^theta. For every theta>=0,
the same column inequality gives ||Qa||_theta<=2^(-s-theta)||a||_theta.

Keep the exact Q of L8953: only completed first half descents, with every
actual odd predecessor guard and the positive even conjugation factor.
Its weighted column estimate, proved there from positive affine carry, is

    ||Qa||_beta <= 2^(-s-beta)||a||_beta.

Apply this estimate to the transported seed, and define

    b_tilde=sum_(j>=0)Q^j nu,
    ||b_tilde||_beta <= ||nu||_beta/(1-2^(-s-beta)).       (BM-new)

This is the COMPLETE incoming measure. Its original-source expansion is

    b_tilde(n)=sum_(m,j:D^j(z(m))=n)
        v(m) lambda_(h(m)+d_j(z(m)))(m)^s,

where d_j uses only actual completed resets following z(m). None of these
summands receives a new free source price. The old b remains distinct:
b>=v still has an infinite 1/4 moment, and no contrary assertion is made.

Finite-horizon accounting first: for each m, before h(m) use the early
segment. After h(m), use L8953's half-descent partition with remaining
horizon H-h(m). At a completed reset count the endpoint in its new head,
not the old one. Inside the new head from n, split at 2h(n), again putting
the boundary in the later part; if the descent occurs at that boundary, the
endpoint belongs to the next head instead. Equivalently the contribution
of that original m to head n at global time h(m)+d_j+t is

    v(m) lambda_(h(m)+d_j)(m)^s lambda_t(n)^s,
    0<=t<sigma(n), h(m)+d_j+t<=H.

It is exactly the direct original coefficient. This proves the finite-box
identity before any horizon or source limit. The shared evidence compares
direct and segmented finite inventories, with the late entries retained.

Let

    P2(n)=sum_(0<=t<min(sigma(n),2h(n)))lambda_t(n)^s,
    R2(n)=sum_(2h(n)<=t<sigma(n))lambda_t(n)^s.

For n>=2,

    P2(n) <= (A^(2h(n))-1)/(A-1)
          < n^(2 kappa)/(A-1).

The exact integer inequality 3^100<2^159 proves

    2 kappa=log_2(3/2)/2 < 59/200=beta.

Consequently

    sum_(n>=2) b_tilde(n)P2(n)
      <= ||b_tilde||_beta/(A-1) < infinity.             (TWO)

For reset band B_k this also gives the uniform geometric upper bound

    sum_(n in B_k)b_tilde(n)P2(n)
      <= ||b_tilde||_beta/(A-1) *2^(-(beta-2kappa)k),

with beta-2kappa approximately 0.0025187496>0. This pays the expanded
cohort as well as the contracted cohort, and every completed ancestor,
without needing a divisor moment for the old b. The core has the explicit
finite cost b_tilde(1)g(1), with g(1)=(1+A)/(1-(3/4)^s).

Thus the complete replacement sketch is

```text
M = E + b_tilde(1)g(1)
      + sum_(n>=2)b_tilde(n)P2(n)
      + sum_(n>=2)b_tilde(n)R2(n).                  (NEW-HEAD)
```

The first three terms are proved finite here or at the cited author scope.
The LAST term is OPEN. For sigma(n)>2h(n), its exact labelled continuation
starts at

    z2=T^(2h(n))(n), r2=b_tilde(n)lambda_(2h(n))(n)^s,

and still uses the ORIGINAL threshold n/2, not z2/2. Define ell2 as
sum_(j>=0,2h(n)+j<sigma(n))lambda_j(z2)^s. The full r2 ell2
is precisely b_tilde(n)R2(n). The total boundary mass sum r2 is finite,
but its correlation with ell2 is not controlled. A summable boundary
measure is not a proof that its full future has finite cost.
