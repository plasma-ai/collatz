---
name: research/g0_cycles/cyclic_lag_minors/selected_contexts/local_certificates
desc: "Exact pair and mixed-window identities, paid balanced sums, affine residue ceilings and growing CRT lifts."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/selected_contexts/local_certificates

***

## Source and norm

Use ordered odd rows 3x_i+c=2^{e_i}x_{i+1}, e_i>=1, with K odd
phases, A=sum e_i, B_t=sum_{i<t}e_i, D=2^A-3^K and
S=sum_{t=0}^{K-1}3^{K-1-t}2^{B_t}. Closure gives Dx_0=cS.
Shortcut labels z_s include every intermediate even label, with period A.
For a positive unit source put m=min z_s and q=D/gcd(D,S). The denominator
q is prime to six. Write N(z)=|z|_infinity |z|_2 |z|_3 and core_6(n)
for the positive integer left after removing every factor 2 and 3.
For a nonzero integer or Z[1/6] element, N>=1.

### Pairs and mixed windows: proved identities

For distinct shortcut phases with exactly l common forward parities,
v_2(z_i-z_j)=l: each common step multiplies the difference by an odd
number and divides by 2, while the first differing parities give an odd
2-adic difference. Matching backward odd rows supply factors of 3.
These arguments use the same cyclic source through every row and seam.
They extend to rational labels with denominator prime to six, but the
ordinary norm floor does not.

For two L-row odd windows write their affine data as (B_i,S_i),(B_j,S_j)
and H=max(B_i,B_j). Subtract the actual endpoint equations to get

    Theta = 2^H(x_(i+L)-x_(j+L))
            -c(2^(H-B_i)S_i-2^(H-B_j)S_j)
          = 3^L(2^(H-B_i)x_i-2^(H-B_j)x_j).

Thus N(Theta)=N(x_i-2^(B_i-B_j)x_j). Unequal weights do not reduce to
an actual pair. A retained (A,K)=(65,41) word has least actual-pair core
124990510596902627, whereas the L=2 odd phases (0,18), weights (2,4),
give scaled core 76347547567050083; D=420491770248316829. Inverse
dyadic normalization preserves Z[1/2] and its norm floor, not ordinary
integrality: (31-49)/4=-9/2 on the native offset-five source.

### Complete finite pair search

For labels N_i/D with D prime to six, build every 3-adic residue class
until singleton exhaustion. In each class build every 2-adic subdivision,
also to singleton exhaustion, and test consecutive labels in real order.
For any pair, at its exact (v_2,v_3) a consecutive pair in that joint class
has no larger real gap and at least those valuations. This proves the
minimum is found without fixed precision bounds. The same proof works
when excluding integral gaps: along a nonintegral endpoint difference,
at least one consecutive gap is nonintegral. Distinct values are required;
balanced-sum coincidences are removed explicitly before this algorithm.
The driver cross-checks 160 signed finite cases by brute force.

If a normalized pair value nu lies strictly between consecutive positive
integers prime to six, a<a', then a'-a is 2 or 4. Such normalized values
are odd 2-adically; both differences nu-a,nu-a' are even 2-adically.
When the gap is 2, the nearer real endpoint gives norm below 1/2. When
the gap is 4, the endpoints differ modulo 3, and one difference is
3-divisible, giving norm below 4/6. An ordinary pair has nu itself a
positive integer prime to six. For 0<nu<1 the pair itself already has strict norm. The window
0<nu<5, nu!=1 would therefore
supply a simple affine exclusion. Its uniform structural supply is false:
[[theory/g0_cycles/L2973_constant_five_pair_cover/_index|L2973]].

## Paid balanced sums

On a declared support m<=z_i<=2^w m, take differences of distinct
unordered two-label sums, permitting repeated labels. Each form
F=sum u_i z_i has sum u_i=0, support at most four, |u_i|<=2,
coefficient l1 norm at most four, and positive coefficient sum C_+<=2.
Its exact real bound is

    |F| <= C_+ (max_support z_i - min_support z_i).

These are degree-one integer row combinations; allowing their paid
coefficients enlarges an unweighted monomial-minor template. Nonzero is
checked before any norm division. At width one both long sources in L2973
have only {m,(3m+1)/2,2m}; their best nonzero form has norm one through
2z_1-z_0-z_(-1)=c. Larger support supplies these exact finite certificates:

| Source | w | Support size available | Selected F | v_2,v_3 | Norm display |
| --- | --- | --- | --- | --- | --- |
| Long word 1 | 6 | 42 | z_11-2z_13+z_(-552) | 8,7 | 0.4706872914 |
| Long word 3 | 3 | 22 | z_4-z_5-z_(-50)+z_(-3) | 1,4 | 0.3067306971 |

Their direct support-span bounds exceed one, so the affine cancellation
below is essential. On the original, modified, third, B_165+2 and
929-cancelling 306-odd-state sources the same declared family has finite
strict values approximately 0.978911, 0.019435, 0.021649, 0.978914 and
0.978523. These are finite results, not a uniform selector.

## Affine context ceiling: complete local argument

Unroll the actual parity word about m and write z_t=a_t m+c b_t.
Start (a_0,b_0)=(1,0). Forward odd rows send (a,b) to
(3a/2,(3b+1)/2), even rows to (a/2,b/2); backward odd rows send them
to (2a/3,(2b-1)/3), even rows to (2a,2b). Thus a_t,b_t are in Z[1/6].
For F above, F=alpha*m+c*beta. If alpha=0, a nonzero unit-source value
is beta in Z[1/6] and cannot have strict norm; cancelling the starting
coordinate alone is insufficient.

Put Q_0=lcm(den(alpha),den(beta))=2^u3^v and
Q_0 F=A_0 m+B_0 at c=1. To force 2^p3^r | F on an ordinary source,
it suffices to know m modulo 2^(u+p) and 3^(v+r), with
A_0 m+B_0=0 in both moduli. The forward prefix fixes the first residue;
the preceding v+r actual odd rows fix the second. No residue of a
separate orbit is substituted. If 0<alpha*m+beta<2^p3^r throughout a
justified source interval, the ordinary source is excluded.

For the table's first form, (u,v)=(12,345), precision (20,352), actual
row window [-565,20], modulus 559872 and integer exclusion interval
33<=m<=198955 are checked exactly. Alpha>0 and its zero is below 33.
For the second, (u,v)=(5,30), precision (6,34), window [-57,6], modulus
162 and interval 33<=m<=493880 are checked exactly. The zero is negative.
The large rational source minima lie within those intervals, but no
uniform theorem puts every hypothetical ordinary minimum within such an
interval. Literal clearing multiplies degree-one F by q and restores the
ordinary floor; the forcing simultaneously becomes q.

## Least residue compression and growing contexts

For the first h shortcut parities, let r be the least starting lift and
y its integer image after j rows; let a=3^(number of preceding odd rows).
Start r=y=0,a=1. For next parity epsilon set

    delta=(epsilon-y) mod 2,
    r'=r+2^j delta, y'=y+a delta,
    y_new=(3y'+1)/2, a_new=3a  if epsilon=1,
    y_new=y'/2,       a_new=a   if epsilon=0.

This is an exact lift recurrence, not a monotone real-height law. Combine
the resulting m=r_2 mod2^h with the preceding z odd-row residue
m=r_3 mod3^z to obtain 0<=R<Q=2^h3^z. The homogeneous polynomial
Theta=m+(Q-R)c has degree one and coefficient Q-R. At c=1, Q divides
Theta, while 0<Theta<Q for 0<m<R. This excludes precisely that interval
with automatic nonvanishing. It pays the full modulus and coefficient;
it does not remove the least-residue barrier on the whole arithmetic class.
For R>0 the class contains R itself, which no valid whole-class certificate
can exclude. Additional source constraints may exclude that representative.
The construction is a specialization of the local basis principle in
[[theory/g0_cycles/L2964_paid_affine_column_basis/_index|L2964]].

On the same two windows, CRT ceilings R-1 have 578 and 60 bits and
coefficients Q-R have 575 and 58 bits. They exceed the sparse affine
ceilings but still require an independent upper bound on the same m.
Growing the forward context alone, both long words first satisfy

    27 R_h^3 > 2^55299 K^17

at h=18511, before their period 24727. This is exactly R_h greater than
H=(2^18433/3)K^(17/3); the preceding prefix fails. Coefficients have
18506 and 18510 bits. Thus these are fully paid *finite* certificates
conditional on that ordinary-source height premise. There is no theorem
that a suitable context always crosses H.

## Controls and standing

All native 3x-1 cycles through 5,17, negative 3x+1 cycles, positive 5x+1
cycles through 13,17, and offset-five/seven clearings preserve the ordinary
floor. For multiplier five the norm uses primes 2 and 5. The native
c=5077565 source gives least balanced-sum norm 127, from
z_6-z_14-z_19+z_22 with valuations (18,1); its span estimate is about
319.09. All eighteen short interleavings retain primitive clearing
content one. The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/_index|exact replay]]
reconstructs these sources without normalizing away their forcing.
The local formulas are proved; their uniform successful selection is open.
