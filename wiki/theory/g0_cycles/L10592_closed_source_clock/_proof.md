---
name: theory/g0_cycles/L10592_closed_source_clock/_proof
desc: "Odd-part decoding, closure, dyadic normalization, and all-prime admission for the source clock."
created: 2026-10-28T18:42:29Z
updated: 2026-10-28T18:42:29Z
---

# theory/g0_cycles/L10592_closed_source_clock/_proof

***

This proves [[theory/g0_cycles/L10592_closed_source_clock/_index|the stated conditional clock construction]].
All indices are cyclic. A positive dyadic rational has a unique form
r_i=2^h_i z_i with h_i an integer and z_i a positive odd integer.
The defining recurrence is

    2^e_i 2^h_(i+1) z_(i+1) = 2^h_i (m z_i+bQ).

The right parenthesis is a positive even integer: positivity follows from
the next positive state, and evenness from odd m,z_i,b,Q. Taking its exact
2-adic valuation gives

    v_i = e_i+h_(i+1)-h_i = v2(m z_i+bQ) >= 1.

Dividing the row by Q and its appropriate power of two proves
2^v_i y_(i+1)=m y_i+b. The seam r_K=r_0 gives both h_K=h_0 and z_K=z_0,
so the last edge is included and sum v_i=A. The primitive deterministic
cycle period divides K. Every reduced denominator divides Q.

Conversely, let y be a positive odd rational target with denominator
dividing Q, and let v be its anchored positive word of counts (K,A).
Then z_i=Qy_i are positive odd integers. Integrating
h_(i+1)-h_i=v_i-e_i gives integer heights because the differences sum to
zero. Set r_i=2^h_i z_i. Its odd-part valuation is exactly h_i, and the
target row gives the required clock recurrence, including the seam.
Adding a constant to every height rescales the entire clock by a power
of two; it changes neither the target nor its primitive rank.

For an arbitrary positive clock put B=max(0,-min h_i). Then
N_i=2^B r_i=2^(h_i+B)z_i is integral, and multiplying its recurrence by
2^B gives

    (LN)_i = 2^e_i N_(i+1)-mN_i = bQ 2^(h_i+B).

For an ordinary positive unit source, m=3, b=Q=1 and Lx=1.
Subtracting the actual source row proves L(N-x)=2^(h+B)-1, with integer
Z=N-x. This is where ordinary source integrality enters; the construction
of rational returns alone does not provide it.

For completeness, fix any normalized h>=0 with min h=0 and positive
v=e+Delta h. The unique rational cycle of v has all denominators dividing
the odd nonzero determinant D=2^A-3^K. Direct substitution gives

    Z_i=2^h_i y_i-x_i,       LZ=2^h-1.

If y is integral, Z is integral. If Z is integral, y=(Z+x)/2^h is dyadic
and also has odd denominator dividing D; hence y is integral. Conversely
every same-count anchored word determines exactly one normalized h by
integration. A word of primitive length k has k distinct rotations,
including when it is presented at a longer length K.

Iterating the forcing equation through the whole word yields

    D Z_0 = R,
    R = sum_i 3^(K-1-i)2^s_i(2^h_i-1).

Thus integral Z requires D|R. If D|R, Z_0 is integral. Every later Z_i
is obtained from it by divisions by powers of two and integer additions,
so is dyadic. The unique cyclic solution also has denominator dividing D,
by the adjugate formula for L. Hence every Z_i is integral. This proves
the full-determinant equivalence without separating or discarding primes.

The converse shows that the unrestricted clock expresses the same-count
target problem operationally. It is not an existence or descent theorem.
