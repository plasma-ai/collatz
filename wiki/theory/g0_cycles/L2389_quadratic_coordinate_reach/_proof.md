---
name: theory/g0_cycles/L2389_quadratic_coordinate_reach/_proof
desc: "Full localized reach of quadratic half coordinates, with both conductor orientations retained. Proof and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2389_quadratic_coordinate_reach/_proof

***

Use the coordinates and conductor supplied by
      [[theory/g0_cycles/L2380_quadratic_half_clock/_index|L2380]]. Put

      ```text
      R=Z[1/6], O=R[sqrt(d)],
      P=2^ceil(A/2), Q=3^floor(K/2), theta=P-Q*sqrt(d).
      ```

      Here d is 2, 3 or 6, gcd(q,6)=1, q divides Delta=2^A-3^K, and
      P,Q are units in R. Both q*S_j and theta*S_j belong to O. Work first
      with q>1. Write q*S_j=a_j+b_j*sqrt(d), with coefficients in R, and
      reduce in O/qO. Let t=P/Q modulo q. Multiplication by theta gives

      ```text
      a_j=t*b_j (mod q), t^2=d (mod q).
      ```

      In each half coordinate exactly one of its two fine-clock states
      contributes to each rational coefficient. Its multiplier is a unit
      supported on 2 and 3. Every fine-clock state has, away from those
      primes, exact reduced denominator q and numerator coprime to q.
      Consequently b_j is a unit modulo q. Thus the class of S_0 generates
      the complete line (t,1) in (q^(-1)O)/O, of additive order q. Every
      S_j has its class on this line, proving L=O+R*S_0. Also

      ```text
      sqrt(d)*S_0=(P/Q)*S_0-(theta*S_0)/Q
      ```

      lies in L, so L is an O-module and equals O+O*S_0.

      Conjugation replaces (t,1) by (t,-1). Their determinant -2t is a
      unit modulo q. The two lines meet only at zero and together span
      (Z/qZ)^2. This proves the intersection and sum assertions, including
      composite q and all prime powers. At q=1 every S_j belongs to O,
      so all assertions reduce directly to L=O.

      Every allowed operation stays in q^(-1)O. Conversely sqrt(d) is an
      O-unit, because d is supported on 2 and 3. Localized linear
      combinations of multiplication by 1 and sqrt(d) give multiplication
      by every element of O. Thus the operations attain L+sigma(L),
      proving equality with the asserted reach.

      The proof also applies to the stated multiplier-five controls with
      O=Z[sqrt(d)][1/10]. Positivity is not used; negative cycles and the
      natural additive signs obey the same calculation.

      ## Limit of the conclusion

      Equal reachable sets do not imply equal selectors. A rule choosing
      an element of O can depend on the source's word, values, forcing and
      valuations even when the set of allowed choices is O for every
      ordinary source. The theorem proves that unrestricted membership
      alone supplies no literal closure or strict norm inequality. It does
      not exclude source-conditioned selection.
