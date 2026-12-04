---
name: research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/catalogue
desc: "Full mismatch-depth catalogue with minimum pins, finite counterexamples and literal coefficient costs."
tags: []
sources: []
created: 2026-10-29T17:48:34Z
updated: 2026-10-29T17:48:34Z
---

# research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/catalogue

For a complete positive source with exponent word w, write K=|w|,
A=sum(w), D=2^A-3^K>0 and x_i=rho_i/D. Keep this original D and
the whole list; cancelling a common denominator does not change the
source data used below. Let m=rho/D be the actual minimum.

## Pins, parity and height

If m>1 and 3m+1=2^e y with y>=m, then 2^e<=3+1/m<4,
so e=1. If 2^f m=3z+1 with z>=m, then 2^f>3, hence f>=2.
The shortcut binary period at the minimum therefore starts with 11
and ends with 0. Call these the strong pins; the weak pins require
only the first bit 1 and last bit 0. Terminal exponent repetitions
are (2)^j, with binary period (10)^j; the m>1 outgoing-edge conclusion
does not apply there.

For a binary comparison u of length n and positive weight k, with
one positions t_j in increasing order, put

    D_u = 2^n - 3^k,
    r_u = sum_j 3^(k-1-j) 2^t_j,
    N_u = D_u rho - D r_u.

If u starts with 1, all four factors in the last expression are odd,
so N_u is even. A nonzero raw-band hit 0<|N_u|<2D has
c=v2(N_u)>=1 and strict normalized residual R=N_u/(D2^c).
On an ordinary source N_u/D=D_u m-r_u is an even integer, so
|N_u|<2D implies N_u=0. The raw +/-1 fibres are absent with this pin.
For any comparison on an ordinary source, a nonzero normalized
residual is an odd integer. Thus its strict band is empty at every
length. The same argument covers the native odd integral controls.

Multiplying the complete source recurrence gives

    product_i (1+1/(3x_i)) = 2^A/3^K,
    (3m+1)^K >= 2^A m^K.

The inequality is strict for a nonconstant source. It yields
m<=K/(3 log(2^A/3^K)), but this relaxation is not sharp at the
terminal source. The finite counterexamples below satisfy the exact
height inequality. No logarithmic-form estimate is assumed.

## Exact raw-band failure

For each (n,k), the raw band permits at most four integral r_u in
(D_u rho/D-2,D_u rho/D+2). Enumerate these and use the exact low-bit
decoder from L12538. A broad real range for r_u only filters pairs;
it does not establish path membership. Retain D_u>0 for positive
3x+1 comparisons.

| Complete word | Minimum | Cap | Eligible pairs | Zero hits | Strict hits |
| --- | --- | ---: | ---: | ---: | ---: |
| (1,1,1,2,3) | 227/13 | 16 | 12 | 2 | 0 |
| (1,1,1,3,2) | 259/13 | 16 | 11 | 2 | 0 |
| (1,2,2) | 23/5 | 13 | 16 | 2 | 0 |
| (1,1,3) | 19/5 | 13 | 21 | 2 | 1 |
| (1,1,1,1,7), below one | 211/1805 | 19 | 81 | 1 | 9 |

These are the weak pins and cap A+8. The first three rows refute that
explicit uniform raw-band supplier. The assertion with an unspecified
absolute additive constant remains open. For (1,1,3), u=1001110 has
n=7,k=4,N=-2,c=1 and R=-1/5.

All 35 compositions at (K,A)=(5,8) give seven primitive cycles after
minimum rooting; all seven fail even the full normalized band through
16. The (12,19) cell has D=-7153 and no positive 3x+1 source.
At (17,27), D=5077565, the first 200 distinct primitive minimum-rooted
sources in lexicographic composition order, visiting 249 compositions,
have 133 raw and 76 full-normalized failures through 35. This is that
specified sample, not a density or asymptotic conclusion. Its exact
words are retained in the evidence.

The complete K15601,A24727 source in the retained near-critical word
has minimum at rotation 160, floor 90820 and a 24712-bit original D.
Both pin conventions have no raw or full-normalized positive comparison
through length 80. No assertion about its A+8 cap follows. Its separate
mass-210 full-interval witness belongs to a different literal family.

## Full normalized catalogue

For fixed n,k and c<n, compute a=D_u rho 2^(-c) modulo D in [0,D).
If a=0 there is no strict odd numerator. Otherwise the unique odd q
in (-D,D) with that residue is a for odd a and a-D for even a. The
only possible constant is

    r_u = (D_u rho - 2^c q)/D.

Decode this integer and check pins and conductor sign. The valuation
is exactly c because q is odd. To cover c>=n, test one more word:
the first n bits of the actual infinite source stream. The valuation
c is the first parity mismatch between the source and the periodic
comparison, so agreement for n steps forces precisely this word.
Evaluate its N and valuation without a cutoff. This accounts for
every normalized comparison of length n, not only prefix-reduced ones.
Through a cap L there are O(L^3) length/weight/depth candidates;
big-integer arithmetic and decoding costs are additional.

The exact depth transfer needs only one initial division per (n,k).
Set B=D_u rho and retain B=D l_c+2^c a_c with 0<=a_c<D. Initialize
with divmod(B,D). For even a_c use (l_c,a_c/2) at the next depth;
for odd a_c use (l_c-2^c,(a_c+D)/2). The candidate constant is l_c
when a_c is odd and l_c+2^c when it is even. Zero stays zero under
this transfer, so the faster computation supplies no ordinary candidate.

The full catalogue agrees with all binary words through length 12
on eight complete subjects under both pins. Restricting to c<A or
n<A agrees with the reduced catalogue on six subjects through 30.

Source-prefix reduction preserves R but need not preserve the pins or
positive D_u. For (1,2,2), u=110 has D_u=-1,N=-48,c=4,R=-3/5.
Prefixing W=11010 gives 11010110 with n=8,k=5,D_u=13,c=9 and
the same R. This is a strong-pinned positive comparison. Its even
image 8/5 has literal vector (0,1,-1), mass 2, height 1 and support 2.

## Longer witnesses and price

The first weak-pinned raw hits on the four main calibrations are:

| Word | n | k | N | c | R | Even image | Compiled mass | Height | Support |
| --- | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: |
| (1,1,1,2,3) | 59 | 31 | 24 | 3 | 3/13 | 10/13 | 6356421678705732622 | 3842645161168796551 | 3 |
| (1,1,1,3,2) | 51 | 30 | 6 | 1 | 3/13 | 10/13 | 102924944443096292 | 62164148402175895 | 2 |
| (1,2,2) | 38 | 20 | -6 | 1 | -3/5 | 8/5 | 3256693470524 | 2008294306823 | 2 |
| (1,1,3) | 7 | 4 | -2 | 1 | -1/5 | 6/5 | 476 | 295 | 2 |

The displayed prices are also the least produced by the specified
compiler among raw hits through 160. They are not optima over all
literal vectors. The first two vectors are

    (-3842645161168796551,2513776517536936070,0,1,0),
    (-62164148402175895,40760796040920397,0,0,0).

The strong raw first hits on rows one and four have lengths 59 and 42;
rows two and three have none through 160. Their full normalized repairs
do succeed: first strong lengths are 59,59,8,12; weak lengths are
59,51,8,7. Exact bits, constants, original source numerators, literal
vectors and every retained cost are in `evidence/assets/literal_witnesses.json`.
The complete finite hit counts and least compiler prices are recomputed.

For R=(a x_s+b)/2^c, follow actual source rows to
2^E x_t=3^h x_s+S with E>=c. Choose centered u congruent to
a(3^h)^(-1) modulo 2^c and set v=(a-u3^h)/2^c,
C=(b-uS)/2^c. Then

    R=u2^(E-c)x_t+v x_s+C U.

The literal mass is at most |u|2^(E-c)+|v|+Ucost|C|, support at
most four and height at most mass. Subtract R from the literal unit U.
Its even image is 1-R in (0,2). A price-five unit uses an actual
exponent-one row; it is not asserted on arbitrary below-one sources.

## Prefix repair and an infinite calibration

Complete source closure gives N_(W^j u)=2^(jA)N_u, so c grows by jA
and R stays fixed. If u ends in zero, any j>=1 supplies the strong
initial pin at m>1. Also

    2^(jA+n)/3^(jK+k)=(2^A/3^K)^j 2^n/3^k,

so some finite j makes the conductor positive. When D_u is already
positive, one prefix suffices. Reuse the original literal vector;
mass, support and height do not increase. Recompilation may inflate
the generic price. This repairs admissibility of an existing fibre;
it does not produce a first nonzero fibre. Exact tests use j=1,2,3
on all four displayed sources, including the negative-conductor seed.

For w_t=(1,2,...,2) with t>=3 twos,
D_t=2*4^t-3^(t+1), rho_0=2*4^t-3^t and m=1+2*3^t/D_t.
The terminal comparison 10 gives R=3^t/D_t. The strong comparison
whose exponent word is w_(t-1) gives
N=-2^(2t)3^(t-1), c=2t and R=-3^(t-1)/D_t. Both are strict;
the latter is outside the raw band. Direct substitution in the source
recurrence gives R=-3x_0+x_t+x_1 and 1-R=x_1-x_t in (0,2).
The even vector therefore has mass 2, height 1 and support 2 for every
t>=3. The displayed identities give the all-t argument; replay covers
3<=t<=30. This is a rational calibration, not ordinary-source forcing.

The complete native 3x-1 cycles through 5 and 17 and 5x+1 cycles
through 13 and 17 retain respectively 3,1,2,2 raw zero words through
A+8 and no strict hit. Their eligible pair counts are 7,17,12,9.
Terminal repetitions (2)^j for 1<=j<=4 have 5,6,7,8 zeros and no
strict hit. Original signed conductors are represented by their positive
absolute denominators without cancellation. The integrality argument
protects these controls at all lengths, beyond the finite tests.
