---
name: theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_proof
desc: "A rational period-15 witness blocks every bounded dyadic two-phase seed descent, even with arbitrary transients. Proof and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_proof

***

Put p=186793. The source word is primitive, has

      ```text
      q0=2^24-3^15=2428309=13*p,
      M0=2188171493/q0,
      ```

      and every phase has reduced denominator q0. Literal evaluation
      verifies these data; the distinct exponent 7 already prevents a
      repeated presentation of the word.

      ## Multiplicative certificate

      Trial division through 432 verifies primality of p. Direct modular
      exponentiation gives

      ```text
      ord_p(2)=46698=2*3*43*181, 2^6228=3 (mod p).
      ```

      To certify the order, 2^46698=1, while the powers with exponents
      46698/r for r=2,3,43,181 have residues
      186792,43048,2428,147601, respectively. Therefore
      2^a=3^k modulo p requires a=6228*k modulo 46698. For k=1,...,14
      the least nonnegative residues are

      ```text
      6228,12456,18684,24912,31140,37368,43596,
      3126,9354,15582,21810,28038,34266,40494.
      ```

      A positive rational unit-forcing cycle whose denominator q' divides
      q0 has y_i>=1/q0. Multiplication of its rows gives

      ```text
      2^a=product_i(3+1/y_i)<2^(22*k),
      ```

      since 3+q0<2^22. If p divides q', composition of the cycle gives
      p|(2^a-3^k): its numerator is a unit modulo p. Every displayed
      residue exceeds 22*k at its corresponding k. Thus no such cycle
      has period below 15. At k=15 the residue is 24, and a<330
      forces a=24.

      ## A bounded pair seed cannot cancel p

      Take any period-15 source with sum 24, denominator q' dividing q0
      and divisible by p, and maximum at most M0. Write x_i=n_i/q'.
      Along a proper nonempty arc of r steps and exponent sum s,

      ```text
      2^s*n_j=3^r*n_i (mod p),
      1<=r<=14, r<=s<=r+9.
      ```

      Each n_i is a unit modulo p. Cancellation of p in
      2^u*x_i-2^v*x_j requires
      6228*r=s+u-v modulo 46698. The displayed residue list, with
      every s in its interval, has minimum possible abs(u-v)=3109.
      This minimum in the necessary congruence calculation occurs at
      (r,s)=(7,7) or (8,17), with the appropriate sign. Its finite
      certificate checks all fourteen short intervals.

      If u!=v, factor out the smaller dyadic coefficient. With
      h=abs(u-v)>0, the remaining numerator of 2^h*x_i-x_j is odd:
      both source numerators are odd with the same odd denominator.
      Thus oddpart removes no further two-power, and a permitted seed
      z<M0 satisfies

      ```text
      2^h/q0 <= 2^h*x_i <= z+x_j < 2*M0,
      2^h < 2*q0*M0=4376342986 < 2^33.
      ```

      Hence h<33, incompatible with 3109. When u=v the same congruence
      already forbids cancellation; normalization by a power of two
      cannot remove p. All permitted pair seeds retain p and have odd
      denominator dividing q0.

      Actual odd iteration preserves this reduced denominator:
      gcd(3*n+q',q')=1 whenever gcd(n,q')=gcd(3,q')=1. Division by
      powers of two changes no odd denominator. An arbitrary transient
      therefore retains p. Any admitted target cannot have smaller
      period by the first part, and period 15 forces sum 24. Its smaller
      maximum allows repetition of the same argument. Induction proves
      the whole assertion without a time horizon or a bound on the
      number of intermediate reductions.

      ## Scope and nonempty smaller target class

      The cycle (2,2,1,2,1) has coordinates
      (557,421,319,485,367)/13 and maximum below M0. Thus smaller
      positive rational cycles exist after p is removed; the obstruction
      is the inability of this operation to remove it. An ordinary
      source has denominator one and is outside the theorem. Neither
      the parity bridge nor an integer-only seed supplier is refuted.
