---
name: theory/g1_tower/L3988_terminal_derivative_price_bounds/_proof
desc: "Terminal linear and quadratic Hasse derivatives of complete critical pencils lose uniformly after full primitive division."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:13:09Z
---

# theory/g1_tower/L3988_terminal_derivative_price_bounds/_proof

***

Use the complete parity word beginning with 1110 and followed, for i>=0,
by 1^(7+5i+epsilon_i)0(11010)^(5+i), where epsilon_i=popcount(i) mod 2.
Let C_t be its cylinder carry, C_0=0 and
C_(t+1)=3^(omega_t) C_t+omega_t 2^t, and let O_t count odd letters.
The two-adic source is xi=lim(-C_t 3^(-O_t)). At the end of 2k blocks put

    t_k=20k^2+57k+4, b(k)=16k^2+37k,
    alpha_k=(C_(t_k)+2^(t_k))/3^b(k), A_k(X)=27X+alpha_k,
    lambda=3^32/2^40,
    D_(N,a)(X)=det(lambda^binom(a+i+j,2) A_(a+i+j)(X)).

All coefficients are at the same original X. The full primitive part
of a nonzero rational polynomial means clearing its least denominator
and dividing the gcd of all resulting integer coefficients, up to sign.
Write ||P||_1 for the sum of absolute coefficients and v2(0)=infinity.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|The complete coefficient identity]]
gives O_(t_k)=b(k)+3, v3(alpha_k)=-b(k), alpha_k odd at two, and

    nu(k)=v2(A_k(xi))=20k^2+67k+11+epsilon_k.

The Hasse derivative of order r is
`D^[r](X)=sum_(j>=r) binom(j,r)c_j X^(j-r)`. Let Q be its full
primitive part. The formulas below prove Q(xi)!=0 and
v2(Q(xi))<log2||Q||_1. They concern terminal degrees one and two,
not all orders of differentiation.

The following statement does not depend on any bound for odd content. For every critical pencil D_(N,a), a>=1,N>=2, take
its derivative of order N-1 and make it primitive. This linear form
has strictly negative precision-minus-height. This includes moving
starts and growing N, not just the selected dyadic orders.

Write D(X)=sum c_j X^j, S=sum_(i=0)^(N-1) binom(a+2i,2),
and k2=-40S. Its evaluated derivative is

    D^[N-1](xi)=c_(N-1)+N c_N xi.

In det(G A(xi)+27Y G), the coefficient of Y^(N-1) chooses exactly one
tail entry. All Gaussian permutation costs at two are at least k2,
with equality only at the diagonal. The tail valuation nu(k) increases
strictly for k>=a. Thus the unique least term uses the first diagonal
tail and every other diagonal slope. Consequently

    v2(D^[N-1](xi))=k2+nu(a).                   (P4)

Every coefficient of this derivative has two-valuation at least k2.
After the full coefficient gcd is removed, therefore H<=nu(a).

For three, a slope entry at index k has cost

    s(k)=32 binom(k,2)+3=16k^2-16k+3,

and a constant entry has cost -53k. To minimize the cost with one
constant, place that constant in the last row and last column. Indeed
moving a constant down by delta>0 while exchanging its column with a
slope decreases the total cost by

    delta[32(a+i+v)+16delta+37]>0,

where i is its old row and v the exchanged slope column. The analogous
column exchange is also strict. The remaining slopes have a unique
reverse-permutation minimum by strict convexity. Hence, with m=a+N-1,

    v3(c_N)=3N+32N binom(m,2),
    v3(c_(N-1))=3(N-1)+32(N-1)binom(m-1,2)
                          -53(a+2N-2).

The latter is strictly smaller than v3(Nc_N), so the primitive linear
leading coefficient has exactly the three-valuation

    j1=v3(N)+3+16(a+N-2)(a+3N-3)+53(a+2N-2).  (P5)

Every odd content factor has already been removed; it cannot remove
this surviving power of three. Thus log2||Q||_1>=j1 log2(3).
For N>=2 the expression without v3(N) increases with N, and at N=2
it equals 16a^2+101a+109. Using log2(3)>3/2 gives

    j1 log2(3) > 24a^2+(303/2)a+327/2
                  >20a^2+67a+12 >= nu(a) >= H.

This proves the claimed negative gain with no residual-rank premise.

## Quadratic terminal derivatives

For every critical pencil with a>=1,N>=3, its primitive derivative of
order r=N-2 also has strictly negative gain, independently of all odd
content. The proof needs the complete two by two head determinant;
retaining that determinant is essential.

First consider the evaluated binary coefficient of Y^r. Put the two
tail entries in the first two rows and columns, and the slopes in
the remaining rows and columns. For the cost with epsilon omitted,
a tail entry costs 87k+11 and a slope costs -20k^2+20k. Moving a tail
up by delta>0, exchanging it with a slope, decreases cost by

    delta[40(a+j+v)+20delta+67] >=40a+87,

where j is the smaller row and v the slope column. The same holds
for columns. Thus every term outside the first-two tail placement
lies at least 40a+87 above its minimum. The remaining slope block
has a unique diagonal minimum.

The Thue--Morse sequence has no three identical consecutive bits:
every triple contains an aligned pair epsilon_(2j),epsilon_(2j+1),
which are opposite. Therefore

    w_a=det[[3-epsilon_a,3-epsilon_(a+1)],
            [3-epsilon_(a+1),3-epsilon_(a+2)]]

is one of -3,2,5,-5, and omega=v2(w_a) is zero or one. L3981's
binary two by two tail formula applies, since omega<28+10a. The
exact cost of the first-two tail block after its cancellation is
174a+196+omega. It stays below every competing placement. Restoring
the diagonal slopes proves

    v2(D^[r](xi))=k2+h2(a),
    h2(a)=40a^2+214a+236+omega.                 (P6)

In particular the value is nonzero, and primitive H<=h2(a).

For the constant coefficient c_r of this derivative, the minimum raw
ternary placement has slopes in the first r rows and columns, and
constants in the last two. The leading two by two head mode has rank
one, so its cancellation must be paid. Put b=a+2r. The exact head
formula L3981 at size two (its residual determinant is empty) is

    v3 det(G_(2,b) alpha)=-100b-93.

Its raw permutation cost was -106b-106, so the cancellation is exactly
6b+13. Other placements cannot overtake it. If a constant occupies a
row i<r, exchange it with a slope at j>=r, and put delta=j-i. The
strict decrease is

    delta[32(a+i+v)+16delta+37].

Its minimum for delta>=r-i, 0<=i<r, v>=0 is at least
32(a+r)+21. One can see this by taking delta=r-i, writing s=r-i,
and minimizing the concave expression
s[32(a+r)+37-16s] over 1<=s<=r: either endpoint is at least the
value at s=1. The same argument handles incorrect column sets.
Hence every nonminimal placement costs at least 32(a+r)+21 more
than the raw minimum, which is strictly greater than

    6b+13=6a+12r+13.

The canonical block product therefore gives the exact coefficient face

    v3(c_r)=3r+32r binom(a+r-1,2)-100(a+2r)-93.  (P7)

Let Delta2=v3(c_N)-v3(c_r). Direct expansion gives

    Delta2=32a^2+128ar+96r^2+132a+200r+99.

The preceding linear coefficient formula shows

    v3(c_(N-1))-v3(c_r)
       =16a^2+64ar+48r^2+31a+46r-10 >0.

Thus c_r attains the minimum three-valuation even after the Hasse
binomial factors are included. The primitive quadratic leading
coefficient has exactly

    j2=Delta2+v3 binom(N,2).                    (P8)

For r>=1 its lower bound occurs at r=1. Consequently

    j2 log2(3) >(3/2)(32a^2+260a+395)
                   >40a^2+214a+237 >= h2(a) >= H.

This proves the second uniform obstruction. It does not include
r=0,N=2. The exact test at N=2,a=1 has positive gain, about 20.3965;
that finite exception is retained, not erased by the theorem.

Both terminal-degree formulas were checked with fresh full pencils
for N=2,3,4,6,10 and a=1,2,5, including their complete gcds and two
literal source cutoffs. Those are tests of the arguments (P4)--(P8),
not evidence for an unproved extension to higher remaining degrees.
They include a=5,N=6, where the full-pencil ternary residual in L3981
is singular. The new calculation uses its top two or three coefficients
directly; it does not delete L3981's residual condition or extend its
full-pencil coefficient formula across that singularity.

## Controls and integrality

Odd content is unrestricted throughout: the surviving three-power in
the primitive leading coefficient bounds its ordinary height after
all coefficient gcd factors have been removed. The formulas explicitly
use the multiplier-three complete heads and their source valuations.
They are not asserted for multiplier five or for signed-cycle words.
Those cycles have bounded depths and fail H1. The exact seed-seven
zero Delta(s)=9(s-7)/4096 is not assigned a finite nonzero valuation.
Using any supplier for L527 would require the same positive integer M
at every original prefix; independently chosen finite realizers do
not satisfy this condition. This exclusion of two derivative families
does not establish L527 or a universal primitive-image ceiling.
