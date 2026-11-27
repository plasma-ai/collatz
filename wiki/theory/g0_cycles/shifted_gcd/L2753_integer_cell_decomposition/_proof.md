---
name: theory/g0_cycles/shifted_gcd/L2753_integer_cell_decomposition/_proof
title: "Rational content and the exact integer-cell decomposition"
desc: "Author-recorded argument for L2753."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Rational content and the exact integer-cell decomposition

***

Put y_i=(x_i+1)/2. A common denominator gives

    gcd_Q(y_i)=gcd_i(n_i+q)/(2q).

For a failure, L2731 gives H>=2, M=2^H-1, odd 0<d<M and positive ordinary U_i satisfying

    2^e_i U_(i+1)=3U_i+d*(2^(e_i-1)-1)/M,
    e_i=1 modulo H.

Set m_i=2M U_i-d. Then m_i is positive and odd, m_i=-d modulo 2M, and
2^e_i m_(i+1)=3m_i+d. Oddness makes the valuations exact. These are one cyclic ordinary sequence, including its closing row.

Conversely, take any cell cycle at B=2^delta, M=B-1. Write
U_i=(m_i+d)/(2M), positive ordinary integers. The rational cycle x_i=m_i/d has

    (x_i+1)/2=(M/d)U_i,
    gcd_Q((x_i+1)/2)=(M/d)gcd_i U_i>1.

Also m_i>=2M-d>d, so every x_i>1. Reduce all fractions and pass to the primitive period; neither operation changes the value set or its rational content. This supplies a counterexample to the global bound. The cell values U_i need not have common gcd one when delta is a proper divisor of the exact exponent gcd.

At delta=2,d=1, an odd exponent gives 2n_(i+1)=1 modulo three, hence every image is two modulo three. Conversely a cycle entirely two modulo three forces 2^e=-1 modulo three, hence e odd. Oddness then gives n_i=-1 modulo six, exactly the cell congruence. The unit cycle has exponent two and is absent.

**Control.** For multiplier five, the cycle 13,33,83 has exponents 1,1,5. The appropriate shifted values (3x+1)/2 are 20,50,125, and U=4,10,25 satisfies 2^e U_next=5U+3*(2^(e-1)-1)/15 with d=3<15. Thus the analogous recurrence has a failure cell. This is a control on the recurrence, not on the unchanged literal gcd(n+1). Any exclusion must use multiplier three.
