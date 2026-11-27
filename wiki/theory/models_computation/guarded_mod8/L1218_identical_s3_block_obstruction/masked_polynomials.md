---
name: theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction/masked_polynomials
desc: "The S3 progression law also excludes group-dependent nonnegative polynomials in scattered counts."
tags: []
sources: []
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:40Z
---

# theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction/masked_polynomials

Use the shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2
for odd n. Put E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}, and
Omega_H={n>=H: 3 does not divide n and n is outside E4}. A guarded
segment has all its points in Omega_H. Words are canonical finite
binary numerals, read most significant first, unless padding is specified.

If (U,Y) is lexicographically weak on every guarded step, weakness
composes along a segment. Every segment with an increase of Y forces
a strict drop of U. If U has B+1 values there are at most B such
segments. This elementary observation is denoted PA below.

All arguments on this page are author-recorded. The finite evidence
checks the stated arithmetic and examples; it is not independent review.

### Actual S3 masks on the balanced-wall chain

For the full numeral n_j=q_j 2^S_j+r_j, the suffix r_j is fixed at
its padded length. The variable top q_j ranges uniformly over an
actual progression of modulus 6a^(Rj) in an interval of length
comparable to 6a^(Rj)2^F. By (S3-AP), its group product, and hence
the product of the full numeral, is uniform on S3 with error

    O((6a^(Rj))^alpha 2^(-delta_0 F)).

For F=224RL this tends to zero exponentially in R, uniformly over
j<=L. To check the constants without a decimal approximation,
3^5<2^8 gives delta_0>1/10, alpha<9/10, log_2(a)<104/5.
Thus the exponent is bounded above by
(9/10)(3+(104/5)RL)-(224/10)RL, which tends to minus infinity.

Consequently every nonempty terminal S3 mask accepts a fixed positive
expected fraction of endpoints. Intersect with GOOD: its probability
tends to 1, so the expected number of accepted endpoints on GOOD is
still a positive multiple of L. There is a realization with that
many accepted endpoints and simultaneous strict growth of all the
chosen subsequence counts. Independence between endpoints is not
needed. For Y=1_[g in A] P(N_v), every accepted endpoint then has
Y_j>Y_(j-1), whether or not its predecessor is accepted.

The same argument covers the more general natural value

    Y(w)=P_(g(w))((N_v(w))_v),

where the six P_g are fixed nonnegative-coefficient polynomials and
at least one has positive weighted degree, giving N_v weight |v|.
Let d be the largest degree, and let c_g be the leading coefficient
after replacing N_v by |w|^|v|/(2^|v| |v|!). Choose g* with the
largest c_g>0 among degree-d polynomials. On GOOD,

    Y(w) <= c_max |w|^d + O((E(w)+1)|w|^(d-1))

for every group class, with the corresponding lower bound when
g(w)=g*. Strict length growth beats the two errors after choosing
epsilon small and R large. Each endpoint with class g* therefore
exceeds its predecessor's value regardless of that predecessor's
class. The positive expected count of g* endpoints and PA exclude
every finite-range upper reset. This is a specified polynomial
configuration comparison with an actual noncommutative terminal mask.
