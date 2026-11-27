---
name: theory/g0_cycles/L2391_signed_transport_modes/_proof
desc: "Exact signed periodic transport and its full prime-power integrality criterion. Proof and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2391_signed_transport_modes/_proof

***

All exponent prefixes are extended periodically. Set u_i=2^E_0(i)
      for i>=0, so u_(i+K)=2^A*u_i. The K-row equations extend to all
      i>=0 because both sides acquire the factor 2^A after K steps.
      Define time-dependent weights and states by

      ```text
      c_j(i)=c_j*2^(E_j(i)-E_V(i)),
      y_i=sum_j c_j(i)*x_(j+i).
      ```

      The mass equations give sum_j c_j(i)=1. For a source obeying
      2^e_j*x_(j+1)=m*x_j+b, its literal rows now give
      2^V_i*y_(i+1)=m*y_i+b. The states and weights return after K
      steps. Since 2^A!=m^K, the composed affine map has one fixed
      point; this is precisely the rational cycle of V repeated p times.
      In particular the formulas hold for m=3 or 5 and b=1 or -1.

      To prove coefficient periodicity, define
      c'_(j+t)=c_j*2^(E_j(t)-a). Then

      ```text
      sum_h c'_h*2^E_h(i)
        =2^(-a)*sum_j c_j*2^E_j(i+t)=2^E_V(i).
      ```

      Uniqueness of the K-row solution gives c'=c. Signs are constant
      along each orbit of j->j+t, but different orbits can have different
      signs. A mass-one transport supported on one such orbit is positive;
      full-support periodicity does not imply positivity.

      ## Exact local criterion

      Let H_ij=u_(i+j), and W_(i,lambda)=lambda^i, with columns indexed by
      all K roots of X^K-2^A. The finite Fourier identity gives

      ```text
      u_i=sum_lambda b_lambda*lambda^i,
      b_lambda=rho_e(lambda)/(K*lambda^(K-1)),
      H=W*diag(b_lambda)*W^T,
      M=H*diag(u_j^(-1)).
      ```

      For 0<=i<K the first identity follows from the sum of powers of
      the K-th roots of unity; extension by u_(i+K)=2^A*u_i proves it
      at all needed indices. This is a congruence factorization of H,
      not a similarity diagonalization of M. The analogous Fourier
      coefficient of d is rho_(V^p)(lambda)/(K*lambda^(K-1)). Thus

      ```text
      W^T*diag(u_j^(-1))*c
        = (rho_(V^p)(lambda)/rho_e(lambda))_lambda.
      ```

      The denominators rho_e(lambda) are nonzero by invertibility.
      If ell does not divide 2K, X^K-2^A has unit roots and separable
      reduction. A finite residue-field extension splits it, and each
      simple root has a unique lift by the derivative-unit Newton
      recurrence. Hence its splitting field is unramified. All root
      differences are units, so W and its inverse are integral there.
      The diagonal u_j factors are units too. The displayed identity
      proves both directions of the criterion, for all prime powers.

      Decomposing the repeated target into p blocks gives

      ```text
      rho_(V^p)(lambda)
        =rho_V(lambda)*sum_(s=0)^(p-1) 2^(a*s)*lambda^((p-1-s)*t).
      ```

      The sum vanishes unless lambda^t=2^a. On those roots it is
      p*lambda^(K-t). Since ell does not divide 2K, this multiplier
      is a unit. Both the zero modes and the unit factor must be retained.

      Suppose additionally ell divides D=2^a-3^t, ell does not divide
      6K, and all source modes except the root lambda_ell congruent to
      3 are units. The criterion reduces exactly to

      ```text
      v_ell(rho_V(lambda_ell)) >= v_ell(rho_e(lambda_ell)).
      ```

      The root near 3 also solves X^t-2^a. The derivative is a unit,
      so v_ell(lambda_ell-3)=v_ell(D)=v_ell(2^A-3^K); the last equality
      uses ell not dividing p. If the source is ordinary, its carry
      rho_e(3) is divisible by 2^A-3^K. Polynomial subtraction therefore
      gives v_ell(rho_e(lambda_ell))>=v_ell(D). The criterion then forces
      ell-integrality of the target. This is a conditional transfer, not
      a source-conditioned supplier of V. Without the one-mode hypothesis
      every mode must be checked; primes dividing K are outside this proof.

      ## Counterexamples to weakened conclusions

      For e=(2,2,2,1,2,1,2,2,1), V=(1,1,3), the exact coefficients are

      ```text
      c=(-2,-1,7,-4,-1,7,-2,-1,7)/10.
      ```

      The three shift orbits have signs negative, negative, positive.
      The source has denominator 2617 and the literal target is
      (19,31,49)/5. This defeats full-support positivity, not the
      nonnegative-mixture obstruction or the ordinary integrality gap.

      For e=(3,2,1,1,1,2,2,2,2,1,1,3,1,1,2,2,1,2), at ell=5,
      the only nonunit mode is near 3 and has valuation two. Across all
      120 primitive (6,10) target words, the exact minimum coefficient
      valuation is min(0,v_5(rho_V(lambda_5))-2). In 30 words the target
      valuation is one: 5 divides rho_V(3), but the coefficient vector
      is not 5-integral. The finite evidence checks the full cell and
      verifies the source mode and roots modulo 5^12.
