---
name: theory/g0_cycles/L7919_own_denominator_signed_rectification/_refutation
desc: "A primitive changing-height D-full source need not supply a literal negative-multiplier half target at its own denominator."
tags: []
sources: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:50:00Z
---

# theory/g0_cycles/L7919_own_denominator_signed_rectification/_refutation

***

For forcing d=49, the ordinary positive cycle starting at X=25 has word

    (2,1,1,1,3,2,1,1,1,1,1,1,2,3,1,1,2,2,1,2,2,6).

Every exponent is the exact valuation of 3X+49. The word has length 22,
total 38, no proper period and nonconstant absolute half-height. Direct
unrolling gives

    D=347141, M=701435=49*14315,
    rho(w)=25*347141*14315,
    gcd(D,rho(w))=D, gcd(M,rho(w))=14315.

Thus it has all the antecedents, with least source forcing 49.

An odd-period ordinary signed cycle of -3y+d with positive odd d coprime
to 3 has a positive phase strictly below d/3. A negative value is followed
by a positive one. If positive values were always followed by negative
ones, signs would alternate, contradicting odd period. At an edge joining
two positive values, -3y+d>0, hence 0<y<d/3. Equality cannot occur since 3 does
not divide d. This argument keeps signed values throughout.

For d=49 the only possible such odd starts are 1,3,5,7,9,11,13,15.
Iterating the literal signed map eleven times gives:

| start | endpoint | sum of exact valuations |
|---|---|---|
| 1 | -5 | 30 |
| 3 | -1 | 15 |
| 5 | 13 | 14 |
| 7 | 7 | 22 |
| 9 | 1 | 32 |
| 11 | 23 | 32 |
| 13 | -1 | 13 |
| 15 | 23 | 30 |

None returns with total 19. This exhausts every periodic presentation
of length 11 and total 19, including repetitions. It refutes the target
existence asserted in the statement.

Conversely, divisibility of rho_minus(v) by gM would give the ordinary
first value d*rho_minus(v)/M. Rotated numerator formulas have odd
denominator M while forward recurrences have dyadic denominators, so
every phase would be integral. Positive exponents and odd numerator
force all phases odd and all valuations exact. The absence of a signed
cycle therefore also proves failure of the stated divisibility.
