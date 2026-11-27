---
name: research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/transported_forms
desc: Exact shifted-pair identities, original-bank window costs, and finite content and bilateral-completion tests.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-26T23:45:00Z
updated: 2026-10-26T23:45:00Z
---

# research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/transported_forms

***

These are tests of repairs to the
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/coefficient_suppliers|coefficient-dependent supplier link]].
They do not establish a supplier for all H1 tapes. All ordinary estimates
and dyadic forms refer to the same original bank.

## Common Gaussian shifts

Put h=(2/3)^8, z=6h^3, c=(8/9)h and

    F(z,c)=sum_(k>=0)z^k h^(k(k-1))(1+c h^k).

Splitting this series at any integer s gives F(z,c)=P_s+A_s F(z_s,c_s),
where z_s=z h^(2s), c_s=c h^s, A_s=z^s h^(s(s-1)) and P_s is the
signed finite prefix. For N>=3, m,m+s>=N+3,
[[theory/g1_tower/L3445_gaussian_shift_transport/_index|L3445 proves]]
that a shifted raw pairing (a',b') satisfies

    (P_s b'+A_s a',b')=h^(-2s)(a,b),

where (a,b) is the original raw pairing at window m+s. This includes all
three pairings and both coordinates; full primitive normalization makes
them identical. Shifts proportional to N add no new pairs in this range.
The first test covers N=3,4,6, m=3N, s=-N,N,2N.

At fixed effective ratio mu=(m+s)/N>=1, the leading exponent before
additional odd content is

    (8-8alpha)mu^2+(32-16alpha)mu+16-24alpha,
    alpha=log2 3.

Since alpha>3/2, it is less than -4(mu-1)^2-16. This gives a quadratic
content requirement for that individual generator. It is not a negative
margin theorem after unknown full content, nor a barrier to combinations
or to the distinct parameter-polynomial family.

## Local windows with full prefix cost

At reset s the tail bank is rho_s=(3^S_s rho+E_s)/2^T_s. An integral
local form a-b rho_s of finite exact valuation e pulls back to

    (2^T_s a-bE_s)-b3^S_s rho,

with exact valuation e+T_s and coefficient norm at most
(2^T_s+|E_s|+3^S_s)(|a|+|b|). Consequently a sufficient original margin
is the local margin minus

    log2(1+(|E_s|+3^S_s)/2^T_s).                     (1)

This is a sufficient cost, not a necessary one: cancellation and primitive
division may improve it. If a reference tail differs from the actual tail
by valuation greater than e-v2(b), its local error remains exact. Agreement
of symbols must be converted to this precision using actual clocks; an
unrestricted next depth can change the first omitted clock.

For local affine depths d_(s+j)=Aj+D and constant gap G, L3432's m=2n
construction has

    q=(2/3)^A, z=2^(A+D+G)/3^(A+D),
    J=A n(5n-1)/2+(2n-1)D,
    e=4An^2+(A+3D+3G)n.

Multiply its numerator by -(2^G-1) and denominator by 3^D to approximate
rho_s. The local height is bounded by

    3^J (1+z)^n [3^D+(2^G-1)f_q(z)_real].            (2)

The real series in (2) supplies only an ordinary bound. It is not the
dyadic bank value. The varying D,G and prefix cost in (1) must all be paid.

Prefix clock o(window length squared) is not a necessary gain condition.
On an entire affine tape d_j=Aj+D_0, g_j=G, start at s and take n=10s,
so D=As+D_0. The leading prefix loss is (alpha-1)As^2/2. Combining
(1)--(2) gives a positive leading net gain

    A[(4-5alpha/2)100+(3-2alpha)10-(alpha-1)/2]s^2
       =A(861-541alpha)s^2/2.

Positivity follows from 3^17<2^27 and 27/17<861/541. Yet
T_s/(30s)^2 tends to A/1800, not zero. Exact original-bank checks for
A=4,D_0=5,G=1 give:

| s | n | T_s | original exact error | norm bits | margin |
| --- | --- | --- | --- | --- | --- |
| 1 | 10 | 10 | 1950 | 1847 | 103 |
| 2 | 20 | 24 | 7344 | 7123 | 221 |
| 4 | 40 | 64 | 28464 | 27966 | 498 |

The remaining selector is not supplied by H1 alone. Define
epsilon_0=0, epsilon_(2j)=epsilon_j, epsilon_(2j+1)=1-epsilon_j and
d_j=4j+5+epsilon_j, g_j=1. Every three consecutive bits contain an
opposite pair at indices 2j,2j+1. Zero second difference in three binary
values would require all three equal, so no three consecutive depths are
an arithmetic progression. Their increments lie between three and five;
L1454 gives a positional H1 word with growing multiplier. No positive
integer realizer is asserted.

Thus positional H1 does not force long contiguous affine windows.
Nonconsecutive convex sampling does not preserve the one-term toll or
one-function Gaussian identity. Even-index sampling in the alternating
tape leaves the second ladder from intervening tolls. An actual-orbit
selector, or a method retaining those tolls at controlled cost, is open.

## Full index product is not common content

Let A_j=3^(8j)-2^(8j). The prime-to-six contents of the raw evaluated
pairings U_01,U_02,U_12 at m=2N have the following exact first tests:

| N | three content bit lengths | common content divided by A_(2N+1) | bits in product_(j<=2N) A_j |
| --- | --- | --- | --- |
| 3 | 96,109,96 | 125 | 267 |
| 4 | 124,137,127 | 625 | 457 |
| 6 | 182,194,182 | 78125 | 989 |
| 8 | 237,250,237 | 1953125 | 1725 |

The full index product is not a common content divisor on these actual
inputs. A proposal to divide each generator by that product is false.
This does not bound extra content in a special linear combination. Such a
combination remains part of the actual-image problem.

## Bilateral completion retains two reverse values

Set Psi(y)=sum_(k>=0)h^(k^2)y^k and
Theta(y)=sum_(k in Z)h^(k^2)y^k. With y=z/h=6h^2,

    f=Psi(y)+c Psi(hy),
    Theta(y)=Psi(y)+Psi(1/y)-1,
    f=Theta(y)+cTheta(hy)-Psi(1/y)-cPsi(1/(hy))+1+c.

These are exact dyadically convergent identities. The reverse partial
theta values cannot be dropped. They are not common functional shifts of
the two forward arguments: v2(argument)+v3(argument) is unchanged under
multiplication by h, equals 2 at either forward argument and -2 at either
reverse argument. Completing the series therefore leaves two uncontrolled
values outside those shift orbits. A simultaneous arithmetic estimate for
them is open; no product formula alone supplies the required nonvanishing.

The [[theory/g1_tower/L3443_gaussian_short_row_bound/evidence/_index|exact
evidence]] rebuilds these content, bilateral and original-bank tests.
The written transport and prefix formulas hold at the stated generality;
the finite grids and failed substitutes do not refute the other live
coefficient-dependent repairs.
