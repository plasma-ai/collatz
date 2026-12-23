---
name: theory/g0_cycles/L10346_sparse_pair_selector_classes/_proof
desc: Subunit pair certificates for bounded descents and sparse comparisons with large displacement gcd.
tags: []
sources: []
created: '2026-10-29T23:48:52Z'
updated: 2026-12-22T23:17:52Z
---

# theory/g0_cycles/L10346_sparse_pair_selector_classes/_proof

***

## At most three descent letters

**Statement, proved at author level with the published premise below.**
Let a primitive positive exponent word have K>=2, D=2^E-3^K>0,
and all its literal-unit rational vertices y_i>1. If at most three of
its exponents are >=2, some pair i!=j has

    0 < core_6(y_i-y_j) < 1.

This is the pair-certificate assertion, not merely exclusion of an
integer cycle. It proves the subunit pair conclusion of L10345 on
this subdomain. No claim of priority over the known literature on
bounded ascent counts is made.

**Reduction by a failed certificate.** Suppose all pair cores are >=1.
Let m be the number of descent letters; m is positive since D>0, and
m<=3 by hypothesis. Write the cyclic word as

    1^a_0 e_0 ... 1^a_(m-1) e_(m-1),  a_i>=0, e_i>=2.

The global minimum is at a run boundary; choose it as n_0. Put

    n_i+1 = 2^(a_i+1) r_i,
    w_i = log_2(n_i+1)-1,   L=log_2(3).

The exact run length gives nu_2(n_i+1)=a_i+1. For a_i>0 the first
ascent has difference (n_i+1)/2, whose core is
r_i/3^nu_3(r_i)<=r_i. The inequality uses the common denominator
being prime to six, so nu_3(r_i)>=0. Failed pair detection therefore
forces r_i>=1 and a_i<=w_i. If a_i=0, the latter inequality already
follows from n_i>1.

After this whole ascent and the following descent, let
M=(3/2)^a_i*(n_i+1)>2. The actual row gives

    n_(i+1)+1 = 3M/2^e_i + 1-2/2^e_i < M.

The strict inequality follows from
(2^e_i-2)/(2^e_i-3)<=2<M. Consequently

    w_(i+1) < w_i+(L-1)a_i <= L*w_i.

Starting at the minimum and following at most three actual runs gives

    K-m=sum a_i <= (1+L+L^2)w_0 < (129/25)w_0,

where 3^5<2^8 supplies L<8/5. The product of the literal rows gives
n_0<H=K/[3(1-3^K/2^E)]: indeed
log(1/rho)=sum log(1+1/(3y_i))<K/(3n_0), while
log(1/rho)>1-rho. Thus a necessary condition for failed pair detection is

    K < 3+(129/25)*log_2((H+1)/2),
    2^[25(K-3)] < ((H+1)/2)^129.                    (P1)

The second expression is an exact rational comparison. Notice that
the propagation variable here is the actual run-boundary height, and
there are at most three runs. It is not an arbitrary-run theorem.

**Infinite tail and complete remainder.** This argument consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective measure]], with its filed published-source scope:

    E-K*L > 1/(360*K^(133/10)) > 1/(360*K^14).

The primary Rhin statement is consumed as published, with its filed
source qualification; the theorem itself is not re-derived here.
For 0<x<=1, 1-2^(-x)>=x/2 (concavity), while x>=1 gives a bound of
one half. In particular the deliberately weaker uniform estimate

    1-rho > 1/(1440*K^14),
    H+1 < 512*K^15

holds. Therefore (P1) would require

    25K < 1107+1935*log_2(K).

For 2^j<=K<2^(j+1), j>=10, the right side is less than
1107+1935(j+1), whereas the left side is at least 25*2^j.
The base comparison is 25*1024>1107+1935*11, and doubling on the
left exceeds the fixed increment 1935 forever. Thus K<1024.

Every y_i>1 also gives K*L<E<2K by multiplying 3+1/y_i, and K=2
has no such integer E. For each 3<=K<1024, compute (P1) at successive
integer E beginning with ceil(K*L). H decreases as E increases, so
the first failure discards all later E. This leaves the 33 exact cells
listed by evidence/util/classes.py: cell (3,5) and the 32 nonempty
three-descent cells. The largest K is 41. The
three-descent class has no word in cell (3,5).

For m=3 enumerate every a,b,c>=0 with a+b+c=K-3 and every e,f,g>=2
with e+f+g=E-K+3. A proper power must repeat its single descent block
three times, so it is exactly the equal-a/e case removed by the code.
The exact counts are:

    419291 rooted tuples;
    2 proper powers;
    4056 words with a vertex <=1;
    415233 qualifying primitive positive rational words.

Of the qualifying words, 415212 have an ascending adjacent pair
certificate. The remaining 21 rooted words have another pair; the
largest minimum core among those 21 is 5/13, attained at word
(2,2,1,1,2). Every pair is checked on these exceptional words, so this
step does not assume that the first adjacent pair succeeds.

For m=1 and m=2 the same cells and (P1) apply. Their elementary
compositions yield 4459 rooted candidates, including eight proper
powers. Among the remaining 4451, 469 fail the vertex>1 condition;
22 one-descent and 3960 two-descent words qualify, and all have a
subunit pair. In the two-descent case a proper power is exactly the
equal-ascent/equal-descent square. All affine numerators, closing rows,
distinct vertices and pair cores are reconstructed using integers.

This closes the finite remainder of a proved infinite reduction. It is
not an extrapolation from a sample. The executable is
wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes/evidence/util/classes.py; its JSON is disposable output.
The theorem's external premise is L328's stated measure, not a general
claim that the repository gate proves logarithm estimates.

## Adjacent redistribution of a common block

**Statement, proved at author level.** Let d>=2 and let a closed word
be a nonconstant concatenation of d-letter blocks. Every block is the
same except at one pair of adjacent exponent positions, where it has
(a_j,S-a_j), both positive. Suppose the total E_0 of each block obeys
2^E_0>3^d. Then two distinct block-boundary vertices of the literal
unit rational cycle have a subunit core. No bound on the number of
blocks, their order, or their number of ascent runs is required.

Here is the exact weighted cut construction. Let A=3^d, B=2^E_0,
D_0=B-A, a_min=min a_j, and R=max a_j-a_min. The affine numerator
of a block changes at just its one interior prefix cut, so it has form

    C_j = C_* + c*2^(a_j-a_min),

where C_* is the sum of the unchanged terms and c is a positive
product of powers of two and three. At the same actual boundary
values z_j the closed rows are

    B*z_(j+1)=A*z_j+C_*+c*2^(a_j-a_min).

Set

    u_j=(z_j-C_*/D_0)/c.

These shared values obey the closed integral-forcing system

    B*u_(j+1)=A*u_j+2^(a_j-a_min).                   (P2)

Solving the cyclic affine equations shows that each u_j has an integer
numerator over B^n-A^n, which is prime to six. At the cyclic minimum
and maximum of (P2),

    1/D_0 <= u_j <= 2^R/D_0.                        (P3)

The positive-exponent budget gives R<=S-2<=E_0-d. The one-site gap
estimate proved below gives

    D_0 > 2^(E_0-d) >= 2^R.                         (P4)

For clarity, (P4)'s retained premise can be reproduced directly from
L328: if D_0<=2^(E_0-d), then 0<E_0-dL<2^(2-d), contradicting
the L328 bound once d>=128 since 360*d^14<2^(d-2). Check the base
d=128 and use (1+1/d)^14<=1/(1-14/d)<2 for the tail ratio. For
2<=d<128 test E_0=(3^d).bit_length() exactly; larger E_0 only raises
D_0/2^E_0. The executable reruns this entire finite leg and the
tail base, rather than trusting a cached inequality.

The forcing sequence in (P2) is nonconstant, so its boundary values
cannot all coincide. For any unequal pair, (P3), (P4) and integrality
at two and three imply

    core_6(z_i-z_j) = core_6(u_i-u_j)
                    <= |u_i-u_j|
                    <= (2^R-1)/D_0 < 1.             (P5)

The equality removes precisely the smooth scale c. This is a cyclic
interval bound for the coupled rescaled boundary values, not a
pointwise potential on all ordinary edges. Both incidences of each
actual boundary vertex were retained throughout.

**Unit and controls.** At offset q the affine constants are q*C_j.
The corresponding scale is q*c. For q=5 or 59 its extra prime factor
cannot be removed by core_6, so the first equality in (P5) acquires that
factor. An integer offset clearing therefore does not inherit the
unit conclusion. At negative unit, a contracting positive-block cycle
would have negative vertices; the positive 3x-1 controls instead have
negative D. Multiplier five changes the smooth multiplier, its primes
and the effective gap estimate. The trivial unit cycle supplies no
nonconstant pair. None of the required native controls is excluded.

evidence/util/folded.py checks 273 exact block families, with block
lengths 4 through 31, spans up to 19 and full periods up to 630.
There are 251 in the all-vertices>1 domain. The test reconstructs the
common block numerator, the u_j denominators and interval, every
unequal boundary-pair certificate, and the literal integer offset-q
clearing. All pass; the clearing's nonzero integer pair cores remain
at least one. These are interface tests for the preceding symbolic
proof, not its source of uniformity.

## Comparisons with large displacement gcd

**Statement, proved at author level.** Suppose two rotations differ at
at most three proper prefix cuts and have rotation displacement h.
If d=gcd(K,h)>3, the preceding adjacent-redistribution theorem supplies
a subunit pair (possibly a different pair). This holds regardless of
the total number of descent letters.

Rotate the original word so the first comparison starts at zero, and
write

    delta_l=P_0(l)-P_h(l),  delta_0=delta_K=0.

Then e_l-e_(l+h)=delta_(l+1)-delta_l. Summing over one residue
class l mod d annihilates the left side. Hence the d quantities

    S_r=sum_(l=r mod d) delta_l

are all equal. There are at most three nonzero delta_l and d>3, so
an empty class makes all S_r zero. Each occupied class needs at least
two nonzero entries to have sum zero. With at most three entries in
total, they must therefore all lie in one class r mod d.

For every exponent position outside classes r-1 and r, the equation
now says e_l=e_(l+h). Since h/d is coprime to K/d, every such column
is constant throughout the d-letter blocks. In the two remaining
adjacent columns, their sum is constant, because

    (e_l+e_(l+1))-(e_(l+h)+e_(l+h+1))
       = delta_(l+2)-delta_l = 0,   l=r-1 mod d.

Choose block boundaries just before that adjacent pair. The word has
exactly the structure of the adjacent-redistribution lemma, with E=(K/d)E_0. Positivity of the
whole D makes D_0>0, and nonzero prefix difference makes the blocks
nonconstant. The conclusion follows from (P5).

This proves the subunit pair conclusion of L10345 for a class with
unboundedly many descent letters. The proof does not assume that a
sparse prefix comparison means few descent letters. That assumption
would have discarded precisely the new case.


The evidence paths are relative to `wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes`. The nonlinear local cost U is not a premise.
