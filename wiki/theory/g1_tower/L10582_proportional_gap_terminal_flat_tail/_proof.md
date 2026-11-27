---
name: theory/g1_tower/L10582_proportional_gap_terminal_flat_tail/_proof
desc: "A tail confined to the last 3h possible scalar degrees forces both outputs to vanish at subquadratic input degree."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10582_proportional_gap_terminal_flat_tail/_proof

***

Write p_h=2hm-h^2 for the denominator-source degree, and Q_h for the
following upper bound on every numerator source's degree. For a window
delta, arrange its 2h node indices in decreasing order and let S_i be
the sum of the first i. Then take the maximum, over delta, i, and s, of

    S_i-i(i+1)/2,
    S_i-i(i+1)/2 + (m_s-i)(m_s-i-1)/2,  m_s-i>=0.       (QD)

This follows directly from the defining elementary-symmetric expansion
and the truncated theta sum. It is an upper bound even when leading
terms cancel. It retains both theta sources, the multiplier a, and the
offset sign; neither changes these degree bounds.

For a uniform estimate, the sum of the largest i indices is at most
i(m+h)-floor((i-1)^2/4). Put m_s=m+x, |x|<=D+1. The second expression
in (QD) is at most

    (1/2)(m+x)^2 + (h-x)^2 + O(h).

Indeed its dependence on i is a concave quadratic with leading term
-i^2/4 and linear term i(h-x), up to O(h). Maximizing over x gives

    p_h=(31/5)h^2+O(h),
    Q_h <= (4673/600)h^2+O(h),
    kappa_h=(8597/900)h^2+O(h).                         (DEG)

For input degree d, deg F0<=p_h+d and deg G0<=Q_h+d. The retained
formal identity is F0*rho-G0=0 through degree kappa_h-1.

If F0=C is a nonzero constant, let T_n=n(n-1)/2 be the largest
triangular number below kappa_h. Its rho coefficient is nonzero. Thus
G0 must have a nonzero coefficient at T_n, and necessarily

    d >= T_n-Q_h >= (127/72)h^2+O(h).                 (CONST-DEG)

This also proves that a globally constant nonzero output requires
d>=(127/72)h^2+O(h), even over rational input coefficients.


Consider a whole block of 3h tail coefficients. Set

    L=p_h+d, w=3h, g=L-w+1,
    F0=C+u^g T, deg T<=w-1, d=o(h^2).                (TB)

This block is long enough to cover the high triangular exponents:
for k>=g, choose the largest triangular T_j<=k-g; then
k-T_j lies in the block once j<=w. Near the present contact interval
j/h is at most sqrt(3017/450)+o(1)<3. The divisor-only test thus does
not rule out (TB). The full coefficient equations do.

**Claim.** For all sufficiently large h, any
rational source input satisfying the five formal descent identities
and (TB) has F0=G0=0. In particular C cannot be nonzero. This conclusion
does not require an input-height assumption.

Proof. Put q_h=Q_h+d. On q_h<k<kappa_h, the numerator vanishes, so

    [u^k](C*rho+u^g*T*rho)=0.                        (CONTACT)

Use fixed constants

    A=sqrt(953/300)=1.7823205847...,
    B=sqrt(3017/450)=2.5892941981....

They satisfy 3<2A, 3<2B-A, and 3<A+B. Fix a sufficiently small positive
epsilon, for example 1/100. For every i in [0,3h-1], degrees
k=g+T_j+i lie strictly in the contact interval when j/h belongs to
either [A+epsilon,A+2epsilon] or [B-2epsilon,B-epsilon], for all
sufficiently large h. This uses (DEG), d=o(h^2), and fixed margins of
order h^2 at both ends.

If g+T_j+i=T_n, then (n-j)(n+j-1)=2(g+i). Thus at most
tau(2(g+i)) indices j are exceptional, where tau counts positive
divisors. For every fixed epsilon'>0, tau(v)<=C_epsilon'*v^epsilon':
apply e+1<=2^e to sufficiently large primes and bound
(e+1)/p^(epsilon'*e) uniformly for each of the finitely many smaller
primes. Since g+i=O(h^2), the bound is h^o(1) uniformly in i.
For a fixed i, at most tau(2(g+i))=h^o(1) of these O(h) indices j
make g+T_j+i triangular. Choose another j. The C*rho term in
(CONTACT) is then zero. Every coefficient rho_(T_j) used below is
nonzero; the formula has the factor 1-(a/2)^(j+10), which cannot vanish
for a=3 or a=5.

First take i/h in the central interval

    [3-B+3epsilon, B-3epsilon].

For j in the upper interval, neither neighboring triangular number
can contribute: i<j prevents T_(j+1), and i+j-1>3h-1 prevents
T_(j-1). More distant triangular numbers are farther away. The
coefficient equation is just T_i*rho_(T_j)=0. Hence every central
coefficient T_i vanishes.

For i below this central interval, choose j in the lower interval.
There is no contribution from T_(j+1); the only possible other term
comes from T_(j-1) and has T-index i+j-1 in the already zero central
interval. The inequalities 3<2A and 3<2B-A exclude more distant terms
and put that index strictly inside the central interval. Choosing j
with nontriangular g+T_j+i now gives T_i=0.

For i above the central interval, the same argument uses T_(j+1):
its T-index is i-j, again central, while the previous triangular term
is outside the block. Thus all T_i vanish. Finally the contact interval
contains positive triangular exponents, so (CONTACT) forces C=0.
Then deg G0<kappa_h and the formal contact force G0=0. This proves
the theorem. Rounding interval endpoints changes O(1) indices and
does not affect any fixed margin or the O(h) choices of j.

The exact first test constructs the coefficient-support graph in
(CONTACT). A singleton equation forces its variable to zero; deleting
it can create further singleton equations. No modular rank, guessed
coefficient size, or numerical conditioning enters this proof check.

| h | d | gap g | Q_h+d | contact degrees | variables forced zero |
| --- | --- | --- | --- | --- | --- |
| 6 | 60 | 259 | 333 | 0 | 0 of 19 |
| 12 | 120 | 973 | 1245 | 129 | 37 of 37 |
| 18 | 180 | 2107 | 2668 | 376 | 55 of 55 |
| 30 | 300 | 5791 | 7341 | 1283 | 91 of 91 |
| 60 | 600 | 22741 | 28701 | 5743 | 181 of 181 |
| 120 | 1200 | 90121 | 113478 | 24188 | 361 of 361 |

The evidence checks the actual source numerator degrees against (QD)
at h=6,12 for a=3,5. It reconstructs every finite support equation in
the table. The interval argument proves the uniform claim; no finite
table is extrapolated. Both offset signs and the multiplier control have
the same nonzero triangular support. This theorem concerns this terminal
block only; the original gap h^2 with a quadratic-width tail survives.
