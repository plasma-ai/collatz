---
name: theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion/_proof
desc: "Complete author argument with original-unit integrality and exact limits."
tags: []
sources: []
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:05:00Z
---

# theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion/_proof

***

Let alpha=[a_0;a_1,...]=log_2(3), with a_0=1. Use the ordinary
zero-based convention p_-2=0, p_-1=1, q_-2=1, q_-1=0 and
p_n=a_n p_(n-1)+p_(n-2), q_n=a_n q_(n-1)+q_(n-2).
The endpoint in the statement is the finite integer Q=q_35227.
It is defined mathematically by this convention, not by a stored digest.

The reduction uses
[[theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_index|the prefix-language and height bounds]]
and the full band representation it consumes. The executable arithmetic
is in `util/band_audit.py`, `util/band_language.py` and
`util/ordinary_cylinders.py` under the
[[research/models_computation/ordered_phase_cover/evidence/_index|evidence owner]].
No discovery transcript, cached success or unverified floating enclosure
is an input to the check.

## Certified logarithms and every finite period

For b=2,3 use 2 atanh(1/b)=2 sum_(j>=0)1/((2j+1)b^(2j+1)).
These are ln(3) and ln(2). At scale S=2^P, set u_0=floor(S/b),
u_(j+1)=floor(u_j/b^2), and sum floor(u_j/(2j+1)) until u_j=0.
The geometric-term truncation is less than 2 at each step; each divided
summand errs by less than 3 and the remaining doubled tail is less than
6. Hence 2*sum and 2*sum+6N+6 are lower and upper scaled bounds.
Enclose their ratio with 64 guard bits; the program requires a single
certified binary bin for alpha and fails if that condition is not met.

For r<=2^37, take 256-bit bounds X_lo/S<alpha<X_hi/S. On each
dyadic block l<=r<=u, choose an integer n whose uniform upper language
count is below l. If delta>u/2^floor(n X_lo/S), the height estimate
and ln(2)>2/3 make this n separating for the whole block. Therefore
all exceptions occur among the hits

    floor((X_lo*r+T)/S)-floor(X_lo*r/S)=1,

where T is the threshold rounded upward, plus u+1 for enclosure error.
The Euclidean floor-sum algorithm counts these hits exactly. Recursive
bisection lists all of them; small r<1024 are listed directly. The
algorithm reduces both the multiplier and offset modulo the denominator,
adds their polynomial quotient sums, and exchanges multiplier and modulus;
it is the lattice-point count of the same floor sum. It terminates by
the Euclidean algorithm and is checked against direct small sums.

Each surviving r gets its unique A=ceil(r alpha), whose ceiling is
required to agree at both enclosure endpoints. Noncoprime pairs are
excluded by the band theorem. Integer rational arithmetic tests
H=(4t+5r)/(27 delta ln 2), h>=r-1 and the separating-factor count.
The signature automaton then counts a relaxation of complete common-J
words; repeated ranks can carry independent levels in this relaxation,
which only enlarges the allowed language. No claim of exact realizability
of every counted prefix is needed.

The complete check obtains 5715 candidate periods, 964 coarse surviving
coprime cells, and 46 cells after the automaton. Except for
(190537,301994), their upper integer minima are at most 5885012211.
For that exceptional cell use also log(1+x)>x/(1+x), which gives

    delta > r/((9h+4) ln 2).

The certified remaining odd minima are
328190936995<=h<=802957416613. All these bounds are checked as
integer inequalities, without floating prefilters.

## One integer in every native cylinder

A tree node retains a native prefix of total V, its affine form
x_n=(P h+C)/2^V, P=3^n, one interval of minima, and one residue
h=d modulo 2^(V+1). For a next letter a, set

    P'=3P, C'=3C+2^V, V'=V+a,
    P'h+C'=2^V' modulo 2^(V'+1).

As P' is odd, this gives the unique extending residue for that letter.
First test the exact return h=C'/(2^V'-P'), checking the full odd
integer orbit and original unit forcing if it lies in the same interval
and residue. Then intersect the remaining cylinder with
h+2<=x_next<=3h+1. Both are affine inequalities in this same h.
An empty intersection deletes every completion of that node. A live
leaf at the depth cap is an unresolved result, never a success.

Native letters a<=3 follow from h>=3, x<=3h+1 and x_next>=h.
They are not a general all-height assumption. The checker also supports
exact rational K and native maps m*x+c, deriving its exponent bound
from 2^a<=m*K+(m*B+c)/h on its actual finite h interval.

The trees for h in [3,10^10] and [328190936991,802957416616]
empty with respectively 13232 and 55471 nodes, maximum live prefix
lengths 33 and 38, and no returns or unresolved leaves. The period
checker reruns these cylinders and verifies that they cover every
one of the 46 residual cells. They cover all possible periods at those
heights, not merely a prescribed depth of the desired period.

## Every convergent through the stated endpoint

At 120000 bits the enclosing rational endpoints share the required
continued-fraction prefix. After discarding two terminal terms there
are 35256 terms. Iterate its convergent recurrence, testing upper
convergents whose enclosed delta is positive and whose denominator
has at least the stipulated 80 spare bits. Every upper convergent
from index 1 through 35227 is included, apart from denominator one,
which is irrelevant to nonterminal primitive cycles. The checker
requires 17613 tested upper convergents and endpoint index 35227.
The final denominator has 18048 decimal digits; a_35228=11.
Every tested convergent not excluded by the coarse count lies below
2^37 and has already been discharged by the finite-period and height
checks. No integer larger than the stated finite endpoint is covered
by this computation.

For a hypothetical r<=Q, either r<=2^37, or the nonconvergent
exclusion forces A/r to be one of the just-tested upper convergents.
Both possibilities are excluded. This closes the stated finite band
claim at author level; the mathematical bridge and the code have no
independent verification warrant.

## Controls and the remaining link

The cylinder construction agrees with literal native orbits for odd
minima through 1001 for 3x+1, 3x-1 and 5x+1 in the declared bands.
It retains the cycles through 5 and 17 for 3x-1, and through 13 and
17 for 5x+1. Positive 3x+1 is used in the height bound and in its
actual native equations. The evidence separately retains the terminal
unit cycle and all proper-denominator profiles.

An unbounded continued-fraction tail remains. If a is the next partial
quotient of an upper convergent A/r, then delta>1/(r(a+2)). Put
H_bar=(4t+5r)r(a+2)/(27 ln 2), and take the least n with
2^floor(nA/r)>2H_bar. A remaining band source must satisfy
r<=(2n+3)2^ceil((n+1)t/r). Asymptotically this requires

    a+2 >= constant * r^(alpha/rho-2)/(log r)^(alpha/rho).

No uniform theorem excludes those candidates. An irrationality exponent
below alpha/rho would only give eventual exclusion; an effective cutoff
and coverage of its finite remainder would still be needed for the full
band. No such external premise is used by the finite claim, and the
cycle target is not replaced by that number-theoretic hypothesis.
