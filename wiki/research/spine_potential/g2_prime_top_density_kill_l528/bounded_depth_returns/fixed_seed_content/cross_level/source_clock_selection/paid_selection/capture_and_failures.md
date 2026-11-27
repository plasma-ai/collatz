---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/capture_and_failures
title: Exact capture formulas and failed source-selection implications
desc: |
  The complete uncombined height identity, signed and clock repairs, native balance test, and the missing odd-coset estimate.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T21:02:07Z
---

# Exact capture formulas and failed source-selection implications

***

All results here are author-recorded. Finite counterexamples refute their
stated finite or unconditional inference; none is an infinite ordinary
binary orbit. The whole L528 target and all three block exclusions remain open.

## Exact capture for an uncombined pair

On one ordinary binary source write P=243, Q=128,
Q*X_(i+1)=P*X_i+c_i with c_i in {251,287}. For j=i+d set
K=P^d-Q^d and c=sum_(l=0..d-1)c_(i+l)*P^(d-1-l)*Q^l.
Then D=X_j-X_i>0 satisfies Q^d*D=K*X_i+c. An admissible pair
with positive literal donor centers and q=5i-r>0 has original raw form

    (A,E-z*A), A=2*K*P^i+c*3^r, E=2*Q^j*D, z=n+1.

Write D=2^v*3^w*u with gcd(u,6)=1. Since c and K are prime to
three, v3(A)=r. With G_w=gcd(c,K), the source equation gives

    gcd(D,K)=gcd(u,K)=G_w,
    G=gcd(u,2*K*3^q+c)
     =gcd(u,K*(2*3^q-X_i))
     =G_w*gcd(u/G_w,2*3^q-X_i).

The last identity follows by dividing u and K by their whole gcd.
Replacing u/G_w by u can double-count common prime powers. The full
original content is g=3^min(r,w)*G. Define

    H=A+|E-z*A|, eta=E/(z*H).

Then the exact primitive quality is

    Qquality=z*eta*3^(min(r,w)-w)*G/u.

The height factor cannot simply be dropped in a sufficient estimate.
At n=9197231643956315, ordinary cuts 56/63, r=1, the factor-free
upper bound is 3065743881318772/4840864643780473>1/2, whereas
actual Q is 590295810358705651712/2233005459839909892773<1/2.

For these positive-center pairs eta does admit a uniform lower bound
depending on the same source. If Q^i*X_i=P^i*n+C_i, then

    0<=C_i/P^i<=287*(1-(Q/P)^i)/115,
    0<c/K<=287/115,
    n*3^r<2*Q^i.

Consequently E-n*A=2*K*C_i+c*(2*Q^i-n*3^r)>0 and

    n<E/A<=n+C_i/P^i+(c/K)*(Q/P)^i<=n+287/115.

Since E/A>n, one has H/A=1+|E/A-z|<=287/115, and hence

    115*n/(287*(n+1)) <= eta <= 1.

This couples full height and content for an individual pair; it supplies
no useful capture rate. It is not an estimate for arbitrary signed rows.
[[theory/g2_divergence/L10259_signed_paid_pencil_saturation/_index|Signed paid saturation]] refutes exhaustion by these individual
conductor bounds.

## Evaluated gcd is not exhausted by word divisibility

Cyclotomic divisibility of a word polynomial yields corresponding
evaluated common factors, by homogenization. Its converse is false.
The word (251,287,287) gives

    c=28450355, K=12251755, gcd(c,K)=5.

The polynomial 251x^2+287x+287 has remainder 36x+36 modulo
x^2+x+1 and is nonzero at x=1. Neither possible cyclotomic divisor
of x^3-1 explains this evaluated gcd. The native run recurrence proves
neighboring coprimality and a common-factor divisibility two junctions
apart; it proves neither probabilistic independence nor additive gains.

## Primitive repetition survives signed selection

Inside a constant macro run, (i,r)->(i+1,r+5) multiplies A,E,beta,d
of the signed-pencil construction by 243, while its precision stays
fixed. The selection coefficients scale by 243 as well. Their primitive
pair, output direction and Q repeat exactly; paid rows at the two
anchors can have different prices.

One must check both adjacent donor phases at both anchors. For
n=187514304134603531135242843, cuts 91/98 then 98/105, the
donor-start-1 phases (1,2) then (6,7) have availability
(true,true,true,false). At n=816508163550063162840476631831643,
cuts 112/119 then 119/126, the same test has
(true,false,true,false). Single-direction witnesses do not establish
complete pencils.

The literal donor beginning at 2 is at 2 after 2r steps with r odd
steps, including r=0. Using it preserves the conductor q=5i-r,
positive numerator 2*3^q-X and zero clearing clock, while its actual
offset is now anchor-2r. On the first source, phases (0,1) then (5,6)
give two complete pencils and the identical primitive target

    (13845069,-49963157361945837342326188), precision 111.

This repairs availability, not primitive gain. The exact prices and
actual finite continuation are retained in the evidence.

## Unequal clocks and the canonical repair

For two actual paid outputs with values 2^nu1*d1,2^nu2*d2,
nu2>nu1 and odd leading coefficients, take
U=2^(nu2-nu1)*d2 and V=-d1. Cross-pay both scalars and contents
and shift their coefficient positions to the same original dictionary.
The zeroth and first outputs of the combined row are genuine zeros:
U is even, V odd, and the first values cancel. Its next output must
be computed from the actual row; the primitive inputs do not determine it.

At the principal binary source, donor-start-2 rows at cuts 119/126 and
126/133 have precisions 129 and 136. Their exact cancelling pair is

    U=2050140450060471520352740934449712475874944,
    V=-8436791975557495968529798084155195373971.

The actual delay-two primitive quality is less than 10^-172. This is
a poor composed witness, not a lower bound for all double-zero sections.
The circuit (3,-1) at offsets e-2,e-1 has cost four and two polynomial
zeros. Its next value is 2^(T+e)*(2*3^e*b-1), with odd normalized
factor. Adding a multiple selects arbitrary precision at least T+e;
allowing an odd multiple of the original seed as well gives the adjugate
identity of [[theory/g2_divergence/L10261_ordinary_head_paid_sections/_index|the head-section theorem]].
The much cheaper canonical seed is c0=1+3^e*b,c_(e+1)=-b.

## Triple-zero section and a universal clock failure

The canonical binary seed in [[theory/g2_divergence/L10260_two_block_binary_four_zero_sections/_index|the four-zero proof]] already
has three genuine zeros. For e=3 use the circuit (3,-1) at 0,1 and
f=T+3; for e=2 use it at 3,4 and f=T+6. Its first three polynomial
outputs vanish. With R=F3(seed), Delta=F3(circuit), H=R(z)/2^f,
M=Delta(z)/2^f, the complete formulas are

    e=3: R_A=27a(1+18b), H=2b(5+243b),
         Delta_A=54a, M=54b-1, J=27a(16b-1);
    e=2: R_A=9a(1-18b), H=(1-18b)*b', b'=(9b+1)/16,
         Delta_A=486a, M=54b'-1, J=9a(18b-1).

Here J=R_A*M-Delta_A*H is odd. The adjugate row
(M*p-Delta_A*u)*seed+(R_A*u-H*p)*circuit represents every
primitive target of nonzero value 2^f*u with three earlier genuine zeros.
The output content is |J|. In this two-row span the row gcd is gcd(s,t)
for its two multipliers: the circuit has a unit entry disjoint from the
seed's unit-content pair, so no further row factor is hidden.

At the principal source and T=133, no delay-three row at nonnegative
offsets can have primitive precision 136. The actual state at 136
has depth 3, so every prefix value from that clock onward is divisible
by 2^139. The quantity t+v2(z_t) is nondecreasing: it is constant
across E and increases across C. A genuine row has odd output content,
which cannot remove that floor. Precision 140 is admissible at both
T=126 and T=133. This obstruction is universal for the stated anchor,
unlike the sufficient floors of particular paid constructions.

## Native arcs do not force local balance

After a binary macro, X=31 modulo 36. Put Y=(X+5)/36 and write
c=251+36e, e in {0,1}. The native recurrence is

    128Y'=243Y-(9-e).

For an infinite real normalized tail, the error
xi*(243/128)^i-Y_i lies in [-9/115,-8/115], so its fractional
parts lie in [106/115,107/115]. For w_i=Y_(i+1)-Y_i and
eta=(115/128)*xi, the nearest-integer error has absolute value at
most 1/243, with opposite signs on the two symbols and residues
w=17 or 79 modulo 115. The corresponding normalized arcs are

    [17/115,17/115+1/(243*115)],
    [79/115-1/(243*115),79/115].

The ordinary finite source n=768769621159 has actual code 00110,
containing all four factors 00,01,10,11, while meeting these exact
native recurrences and compatible arc errors. A periodic real error
tape 0011 satisfies the arc geometry indefinitely without providing an
integer orbit. Every finite code also has a positive ordinary cylinder,
by the inverse of 243 modulo the required power of 128. Thus a local
forbidden-word or balance inference fails. An infinite ordinary
integrality-to-complexity theorem remains unknown. No interval-exclusion
theorem or unread external source is a premise.

## Why generic lattice size misses the odd class

The lattice Z^(d-1) direct_sum MZ has determinant M and d-1 unit
vectors, but its class with last coordinate an odd multiple of M has
minimum l1 norm M. Taking d=8,M=2^20 already disproves the putative
M^(1/d) price estimate with unit constant; allowing any fixed constant
fails as M grows. Homogeneous short vectors do not cover a specified
odd affine class. The full integer kernel and the actual odd congruence
in [[theory/g2_divergence/L10262_ordinary_block_odd_coset_price/_index|the price problem]] cannot be replaced by rank alone.

At original-output level, the congruence lattice
{(p,q): p*z+q=0 mod 2^N} contains (1,-z). If 2^N>z(z+1), any
member with nonzero evaluation has height at least 2^N/z>z+1.
A shortest-vector argument then chooses the vanishing line. Conversely,
choosing odd p nearest to 2^N/z gives the primitive nonzero form
(p,2^N-z*p) and

    z/[1+z*(z+1)/2^N] <= Qquality <= z.

This approaches the same finite ceiling, not unbounded quality.
The remaining repair must use actual infinite-source dynamics to
control the specified nonzero odd coset across levels. None of these
obstructions forbids a contradiction based on those added hypotheses.
