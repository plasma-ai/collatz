---
name: research/g0_cycles/shared_integer_values/coupled_pencils/critical_cells
desc: >-
  Exact cell calibration, a high-valued literal source with planted
  false roots, its actual carries, and bounded prime-offset tests.
tags: []
sources: []
created: 2026-10-27T23:05:00Z
updated: 2026-10-27T23:05:00Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/critical_cells

These are calibration and first tests of the
[[research/g0_cycles/shared_integer_values/coupled_pencils/_index|strict-divisor construction]].
They do not prove its uniform supplier. The exact checks are retained in
the [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence entry point]].

## Which cells need a uniform argument

For any closed positive literal unit source, multiplication of its rows gives

```text
Lambda=E log 2-K log 3=sum_i log(1+1/(3y_i))<K/(3 y_min).
```

Thus y_min<K/(3 Lambda). Exact shortcut iteration verifies that every
odd integer 3<=n<1200000 falls below itself: 599999 starts, with maximum
224 steps. Induction then brings every such integer to one. Integrality
enters here: a minimum positive integer cycle value cannot fall below
itself. Consequently a cell with K/(3 Lambda)<=1200000 has no
nontrivial positive integer cycle.

For the entire (17m,27m) lane family, log(1+t)>t/(1+t) gives

```text
K/(3 Lambda)<17*2^27/(3*(2^27-3^17))
             =2281701376/15232695<150.
```

The strict divisor conclusion in that family is therefore also available
from this calibration. Its actual carry and coefficient-content theorem
still supplies more specific algebra. Neither conclusion decomposes all
possible sources.

Critical cells are not absent from the retained source constructions.
The word in `adaptive_arity/evidence/assets/word.json` has
K=15601,E=24727. Since log(1+t)<t,

```text
K/(3 Lambda)>K*3^(K-1)/(2^E-3^K)>285814986.
```

The all-cell estimate alone therefore cannot close this cell.

## A compact adversarial critical source

Set

```text
K=47468, E=75235, D=2^E-3^K,
T_i=ceil(Ei/K), eps_i=T_(i+1)-T_i,
r_i=1 at i in {1,5,6,11}, and zero elsewhere,
f_i=2^r_i, e_i=eps_i+r_(i+1)-r_i.
```

Every marked phase has eps_i=2, so all e_i are positive and f is already
stable. Since r_0=0 and gcd(K,E)=1, the minimum-discrepancy cut is uniquely
zero and the literal word is primitive. The actual shared values obey
Mx=f and y_i=x_i/f_i, with full unit forcing in the e rows.

Every rotated balanced prefix of length j has sum at least Ej/K-1.
Hence its power of two is at least 3^j/2. Positivity of the inverse of M
and 1<=f_i<=2 give

```text
y_i>=K*3^(K-1)/(4D)>361918580
```

at every phase. The last comparison is checked with integers. This source
is therefore above the finite calibration throughout its actual cycle.

Seven divides D. The marks plant P_f(4)=P_f(5)=0 modulo seven, with
P_f(3)=4. Four is a false neutral root and five a false upper root.
The first two actual legal stabilizations give:

| State | P(3) | P(4) | P(5) | P(6) | neutral alias degree | upper alias degree |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| h_0=f | 4 | 0 | 0 | 3 | 3 | 1 |
| h_1=sigma(2h_0) | 1 | 2 | 0 | 4 | 0 | 1 |
| h_2=sigma(2h_1) | 2 | 5 | 4 | 6 | 0 | 0 |

All residues are modulo seven. The degrees are gcd degrees with
(X^n-3^n)/(X-3), for n=K,K+1, so extension-field roots and ramification
are included. The two legal sweeps use 401987 and 398322 rounds; the
maximum odometers are 2062824779 and 2113303175. Every terminal row,
including closure, is replayed exactly. The compiled legal order is also
compared with the retained Python order on six small stabilizations.

The first carry destroys the neutral obstruction and the second destroys
the surviving upper obstruction. B(h_1) is a seven-adic unit, so this
source has gcd(D,C_2)<D. The upper two-state pencil still has a false
seven; the upper three-state pencil has none. These conclusions follow
from full finite-field polynomial gcds, without high-degree integer norms.

For an actual odometer u the closed identity is

```text
P_(Mu)=(X-3)P_u-u_0*(X^K-Q).
```

Persistence at a false neutral root alpha requires P_u(alpha)=0.
At a false upper root it requires alpha*P_u(alpha)+Q*u_0=0. The states
above test these actual restrictions, not arbitrary relation coefficients.

The [[research/g0_cycles/shared_integer_values/coupled_pencils/adjacent_firing|single-firing repair]]
uses h=4f and one firing of column K-1. At seven the two observations
have no common root with either anchor. Exact numerator transport also
gives gcd(D,N_0)=1, so L2529 proves that its full paired content is one.
Its nonintegrality was already known from P_f(3) modulo seven. This is
a successful critical-cell construction, not an exclusion of an unknown
integer source or a new lower bound on all integer cycles.

## Bounded completion test

For primes 5<=p<=1000, odd seeds below 10001, at most 2000 odd steps per
path, and a height cutoff 2^64, exact discovery finds 103 distinct actual
3x+p cycles with minimum at least 3p and gcd(p,y_0)=1. Previously visited
paths are not repeated. This is a bounded discovery procedure, not a
complete classification of cycles for those maps. Every found word is
replayed with its physical forcing and then divided by p to give a
rational unit source of reduced denominator p.

For such a source, the missing valuation at p is exactly one. The
coefficient decomposition in
[[research/g0_cycles/shared_integer_values/coupled_pencils/content_split|L2528's argument]]
therefore tests completion using alias gcds over the algebraic closure
of the finite field. Ninety-eight sources have no entry upper alias.
The remaining five, with (p,K)=(5,3), twice (13,5), and twice (29,41),
lose an alias in a separate later state. No C_2 or Jhat_3 completion is
found in this finite attempt. The strict supplier remains unknown.

## Other exact limitations

A denominator-preserving literal return can genuinely lower the maximum.
For e=(2,5,1,1,1,1,1,1) and e'=(2,1,2,1,2,1,2,2), D=1631,
the common-cut forcing exponents and integer odometer are

```text
r=(2,2,1,2,1,1,1,1), u=(13,9,6,12,10,8,12,9).
```

All returned rows close, f'=f-Mu=2^r, and the maximum falls from
12889/233 to 4201/233. The numerator relation is
4*17255=90223-13*1631. Preservation of the true divisor is compatible
with descent; it is not an impossibility theorem for the integer-only
supplier in the
[[research/g0_cycles/shared_integer_values/balanced_returns/_index|literal-return sketch]].

A claimed universal square-root lower bound on counting error is also
false. The six positive compositions with K=3,E=5 have D=5 and no zero
numerator modulo five. Their discrepancy from the uniform count is 6/5,
whose square is less than six. A square-root upper estimate may be too
weak to prove a count zero; it is not a necessary lower bound on that
error. No sufficient uniform counting estimate is asserted here.
