---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/approximation
desc: |
  Exact scalar and simultaneous constructions with complete prefix prices and unresolved asymptotic rates.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/approximation

***

## Off-diagonal and simultaneous approximation

### Scalar off-diagonal types: tested, no cofinal result

The blanket inference that the scalar f_h Padé table has
cubic height for all h>=2 is unsupported: the displayed orders establish
only finite heights. No lower asymptotic follows from a determinant
upper bound or from the absence of an identified q-binomial cancellation.
Likewise, "every quadratic construction must dissect" is not proved.

The finite test uses exact [n/m] pairs with
n=12,20,28 and m=floor(3n/4), n, floor(5n/4), for h=1,2,4. For every
pair it scans k=0,...,floor(2 max(n,m)/h)+3. With w0=2q^(-1),
wk=w0 q^(-k), q=3/2, the complete prefix is

    f_h(w0)=S_k+A_k f_h(wk),
    S_k=sum_(j<hk) q^(-phi_h(j)) w0^j,
    A_k=q^(-phi_h(hk)) w0^(hk).

The actual bank form is

    3 B(wk) M + S_k B(wk)+A_k A(wk).

It is fully cleared and divided by its coefficient gcd. The reported
cost bounds it using the ABSOLUTE TERM SUMS of A and B with this whole
prefix, rather than only the two resulting integers. The tail precision
is proved by finite exact coefficient orders followed by a monotone
all-later-term lower bound. It is a guaranteed order, not a silently
assumed exact order or nonvanishing theorem. The sign test of the
returned affine coefficients is retained separately.

At h=4, the best margins in the scanned k range are:

| n | m=floor(3n/4) | m=n | m=floor(5n/4) |
|---|---|---|---|
| 12 | 2.49 | -30.23 | -135.24 |
| 20 | -106.62 | -321.68 | -810.60 |
| 28 | -378.34 | -957.11 | -2307.14 |

The h=1 diagonal tests have positive margins 75.85,131.62,197.29,
providing a useful normalization control. The h=2 tests do not supply
a growing positive margin in these types. This is a failed finite
repair, not an all-type or all-order impossibility theorem.

### Explicit simultaneous dissection: proved construction, size open

An explicit common-denominator construction gives a different quadratic-height upper bound. Write

    f_h(w)=sum_(s=0..h-1) (w/q)^s G_s(w^h),
    G_s(u)=sum_(l>=0) q^(-h l(l+1)/2-s l) u^l.

Choose r>=1, m=hr and n>=m-1. Set

    T(X)=product_(e=h(n+1)..h(n+r)+h-1)(X-q^e),
    B_j=q^(h j(j-1)/2) [X^j]T(X), j=0,...,m.

For every phase s and k=n+1,...,n+r,

    [u^k](B G_s)=q^(-h k(k+1)/2-sk) T(q^(hk+s))=0.

The condition n>=m-1 ensures that all indices used in this identity
are nonnegative; without it the coefficient identity would use negative indices and is not valid. Truncating each numerator at n gives
one common denominator in u. In w, its degree is hm, numerator degree
at most hn+h-1, and contact is h(n+r+1). At the next coefficient the
product is nonzero. Clearing denominators gives an actual integral pair.
All powers and coefficient counts in this formula are quadratic in n+r
for fixed h, so it has a quadratic coefficient-height upper bound.
The useful constant and fully normalized margin are the remaining issue.

The tests use h=2,4, r=2,4,6 and n=hr-1,hr,(h+1)r, with the same
full prefix and k scan as above. The balanced n=hr-1 margins are:

| h | r=2 | r=4 | r=6 |
|---|---|---|---|
| 2 | 3.81 | -12.35 | -44.56 |
| 4 | -51.22 | -271.97 | -658.24 |

At h=4,r=6, raising n to 24 or 30 worsens the tested margins to
-689.49 and -920.58. Thus the explicit product construction restores
quadratic height but has not repaired the useful rate. It already
fails the h=2 finite comparison despite the separately held h=2
exclusion, so it cannot be treated as an optimal simultaneous method.
An all-order primitive normalization bound or a better simultaneous
construction remains open, not disproved by this test.
