---
name: theory/models_computation/L9596_all_type_cycle_minimax/_proof
title: "Proof of L9596"
desc: "Rotate after a maximum of the prefix discrepancy, then compare every position of a one with the lower mechanical word."
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T15:45:00Z
---

# Proof of L9596

For w of type (p,k), let h_j=p times the number of ones in its first
j letters, minus kj. Thus h_0=h_p=0. Extend h periodically and rotate
w just after a maximum h_r. The resulting word v satisfies

    number of ones in v[0:j] <= floor(jk/p), 0<=j<=p.

The cyclic wrap is harmless because the total discrepancy increment
vanishes. In the lower mechanical word c, the prefix count is exactly
floor(jk/p). Each successive one of v is therefore at least as far to
the right as the corresponding one of c. Comparing the positive terms
in the numerator gives S(v)>=S(c).

Every rotation of c has at least floor(jk/p) ones in a prefix of length
j, since

    floor((r+j)k/p)-floor(rk/p) >= floor(jk/p).

Its successive ones occur no later than those of c. Consequently its
numerator is at most S(c), so M(c)=S(c)/D. Since v is a rotation of w,

    D M(w) >= S(v) >= S(c) = D M(c).

If the maxima are equal, equality holds in the termwise comparison
S(v)>=S(c). Every coefficient 3^(k-1-j) is positive, so every one
position agrees and v=c. Conversely rotations of c have the same
maximum. This proves uniqueness of the necklace. The reasoning never
requires gcd(p,k)=1; when that gcd exceeds one, c is the corresponding
power of a primitive mechanical word.

These numerators are the exact fixed phases of the literal shortcut
word, because its affine map is (3^k x+S(w))/2^p. Thus the maximum
includes even shortcut phases as well as odd phases. Ordinary source
integrality is not used, and no integer-cycle exclusion follows solely
from this extremal statement.
