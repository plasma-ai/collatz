---
name: theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/transport
desc: "Exact image transport and integral repairs separate primitive precision from the remaining source-height price."
tags: []
sources: []
created: 2026-10-28T06:00:00Z
updated: 2026-10-28T06:00:00Z
---

# theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/transport

***

These supporting lemmas state what repairs the finite obstruction in
the [claim](_index.md), and what remains unpaid. Use the same original
source, coefficient sequence and evaluated coordinates, allowing degree
d and cancellation width m to vary. The notation q_0 denotes a
polynomial coefficient, not an incoming source or its inverse efficiency.

## Degree transport retains a residual

Let K_(d,m)=ker_Z C_(d,m) and I_(d,m)=(E,V)(K_(d,m)). Multiplication
by X sends K_(d,m) into K_(d+1,m) and multiplies both evaluated
coordinates by 2. The kernel of the leading-coordinate map on the
new lattice consists precisely of these shifted vectors. If its
nonzero leading-coordinate ideal is aZ and q* has q_0*=a, then

    K_(d+1,m)=X K_(d,m)+Zq*,
    I_(d+1,m)=2I_(d,m)+Z(E(q*),V(q*)).                (8)

Subtract (q_0/a)q* and remove the resulting leading zero to prove (8).
If the leading-coordinate ideal is zero, only the shifted kernel
remains. No norm bound on q* is implicit.

Padding Q by a zero highest coefficient instead multiplies both
evaluations by 3, since the old coefficient of QF at degree d+1
vanishes. It retains only the overlapping cancellation rows. The
new final row must still vanish; if width grows too, two rows are new.

At source 27 the complete images are

| (d,m) | I_(d,m) |
| --- | --- |
| (20,10) | 2^39 Z x Z |
| (20,11) | 2^41 Z x Z |
| (21,10) | 2^40 Z x Z |
| (21,11) | 2^42 Z x Z |

All image equalities have saturated-kernel and integral-preimage
certificates. The greatest odd-time coefficient used is at time 44;
all the tested odd endpoints are at least the original 27.

## Integer-fiber rounding

Let q* be a rational strict-cone point with q_0*=1. Include q_0 in
the evaluated map, and let sigma be the smallest positive integer
such that sigma(E(q*),V(q*),1) belongs to its full integer image.
Let b be an integral preimage and J a basis of the saturated integer
kernel of all C,E,V,q_0 rows. Put

    ||q||_w=sum_i |q_i|(2/3)^i,
    D=1-sum_(i>0)|q_i*|(2/3)^i>0,
    R=(1/2)sum_j ||J_j||_w.                          (9)

For any positive integer k, k sigma q*-kb lies in the rational span
of J. Round each of its J-coordinates to a nearest integer. The
resulting integral q has the prescribed evaluated coordinates and
q_0=k sigma, with

    ||q-k sigma q*||_w<=R,
    q_0-tail(q)>=k sigma D-R.                        (10)

Thus k sigma D>R supplies a dominant integer point. This repairs the
false unscaled integer-feasibility implication, at an explicit price.

For the fixed-pair rational optimizers at source 27, the certificates
give

| Window | sigma | R | Sufficient k | q_0 | Full numerical content |
| --- | --- | --- | --- | --- | --- |
| (20,11) | 8 | 56959314916/1162261467 | 357 | 2856 | 2856 |
| (21,11) | 16 | 109953907540/3486784401 | 88 | 1408 | 4224 |

At degree 21 the fixed target has the additional factor 3 from
padding. Both repairs preserve primitive pair (21596477719,3126931225)
and primitive error 2^38. These are sufficient radii and scales, not
optimal integer costs.

The metric of just one row is inadequate. Holding q_0,E,V fixed,
the least correction norm in the old rational kernel produces tail
greater than one in both transitions. Optimizing the entire new fiber
instead gives exact tails

    2744029456825192/2791997280903537 < 1,
    3777525926844044/3864253219899057 < 1.

Both statements have matching rational primal and dual certificates.
Freeing the pair and minimizing only coefficient norm can worsen its
primitive quality; the degree-21 minimum-norm form has quality
8796093022208/6122644385589. A failed greedy correction therefore
does not exclude other points in the same cone.

## Primitive precision with no numerical content

Suppose a fixed-window image is eZ x Z, where e is a power of two.
Choose integral r,h with

    Cr=Ch=0, (E(r),V(r))=(e,0), (E(h),V(h))=(0,1).

Let q be an integral strict-cone point with positive U0,V0 and E0=E(q)>0.
For s large enough that e divides 2^s, set

    k=floor(2^s/E0), a=(2^s-kE0)/e,
    delta in {0,1}, chosen so kV(q)+delta is odd,
    q_s=kq+a r+delta h.                              (11)

Here 0<=a<E0/e and a is an integer. Hence

    D(q_s)>=kD(q)-(E0/e)||r||_w-||h||_w>0             (12)

eventually. Both evaluated coordinates stay positive for sufficiently
large k, because their error from k times the original pair is bounded.
All cancellations remain exact, E(q_s)=2^s, and V(q_s) is odd.
Consequently gcd(U0(q_s),V0(q_s))=gcd(E(q_s),V0(q_s))=1. Every error bit
survives full numerical content removal. Nevertheless

    quality(q_s) -> E0/max(U0(q),V0(q)).              (13)

The evaluated height and coefficient size grow with the precision.
Thus content loss is not necessary for bounded quality. The construction
does not assert a lower bound on the best possible coefficient height.

There is also a rational version requiring only full rational image
rank. Choose h with Ch=0,E(h)=0,V(h)=1. For alpha=2^s/E(q), choose
the largest odd integer v_s<=alpha V(q), and put
q_s=alpha q+(v_s-alpha V(q))h. Its dominance margin is at least
alpha D(q)-2||h||_w. Clearing coefficient denominators by b_s gives
raw pair b_s(2^s-3n v_s,v_s), whose full numerical content is exactly
b_s. Its primitive quality has the same limit (13). This weaker
construction also supplies no growing-width height estimate.

## Sharp fixed-cone quality bounds

For a positive pair with error E>0 and numerical content g,

    primitive quality
      =2^v2(E) oddpart(g)/max(U0,V0)
      <=E/max(U0,V0).                               (14)

The inequality holds because oddpart(g) divides oddpart(E). Equation
(11) approaches the right side of (14) along every rational strict
cone direction after integer scaling.

At source 27, both width-11 windows above have E/V>82 throughout
their nonzero closed coefficient cones, so U0>V0>0. Normalize
E/3^(d+1)=1 and optimize V/3^d on the closed cone. This is a finite
linear program with exact rational primal and dual certificates.
The normalization is legitimate: E_i/z^i equals 3^(d+1) times the
completion at odd time a_(d+1-i); this is strictly smaller than E_0
for i>0. Thus E>0 on every nonzero point of the closed cone.

The resulting primitive-quality suprema are

    (20,11): 63531690291550486528/4942301414893425997,
    (21,11): 299436241212277784576/22595391793740705767. (15)

They are approximately 12.8546774 and 13.2520933. The upper bounds
follow from (14). For sharpness, mix a rational maximizing boundary
point with a rational strict-cone point, let the mixing proportion
tend to zero, and apply (11) to each mixture. A supremum, not an
attaining integral optimizer, is asserted.

Explicit strict mixtures are checked at precisions (468,492,532) and
(524,548,588), all with numerical content one. Their limits are about
12.8466802 and 13.2180699. These particular exponents reflect the
chosen integral directions and are not claimed necessary.

## Raw source height and the lowbit guard

For original orbit rows R_t=2^t x_t=3^O_t L_t, a nonzero integral sum
Y=sum_i k_i 2^w_i R_(t_i), with nonnegative integer w_i, satisfies

    2^v2(Y) / sum_i |k_i|2^w_i 3^O_(t_i)
       <= max_i L_(t_i).                            (16)

This is the triangle inequality and 2^v2(Y)<=|Y|. It is a coefficient
price, not a bound after replacing the denominator by primitive
evaluated height. At actual 27, d=12,m=6, the integral cancelled form

    (-2330,9563,-13980,14223,-14466,8834,-28446,38252,0,0,0,0,0)

has numerical content 3888, primitive pair (12829,12787), and
primitive error 2^20. Its quality 1048576/12829 exceeds the raw row
cap 45875200/1594323, whereas its correctly weighted raw price
4194304/11116342395 obeys that cap. This is an exact counterexample
to the primitive-norm substitution, not a dominant coefficient form.
Nor does (16) prevent a contradiction argument from proving an
incompatible upper price under additional divergent-orbit hypotheses.

The original lowbit condition can be recovered from an infinite nested
integral carry sequence. Suppose 2g_j=3g_(j-1)+2^e_j, all g are
positive integers and the nonnegative e_j are nondecreasing. If
e_j differs from v=v2(g_(j-1)), then the new valuation is
min(e_j,v)-1<e_j, unless integrality already fails. Every later
correction exponent is at least e_j, so that valuation falls by one
at each step. Integrality fails at index j+min(e_j,v). Therefore an
infinite such sequence must have e_j=v2(g_(j-1)) at every index.
The finite delay is sharp: g_-1=2^K with constant wrong correction
2^(K+1) first becomes nonintegral at index K.

This rigidity does not make a signed combination of original carries
the lowbit trajectory of a new source. All incoming divisibility and
positivity conditions remain separate.

For a strict-cone form whose original completion rows are at most L_*,

    0<E(q)<2*3^(d+1)*q_0*L_*.                        (17)

The saturated error period gives a lower bound on nonzero E. A useful
growing-width construction must provide an upper coefficient price
which beats that period after every numerical content and extra error
bit is counted. Formula (10) supplies a finite upper price but no
suitable uniform bounds on sigma, R or 1/D. Fixed-width eventual
positivity does not supply the required coupled degree/width choice.

## Controls and remaining source selection

At (d,m)=(20,11), the 3x-1 orbit of 5 and the 5x+1 orbit of 13 have
error row in the cancelled row span and augmented rank one. In
particular, (11)'s full two-coordinate image hypothesis fails. The
minus-three cycle 5,7,10 has A_(3k)=(9/8)^k and
L_(3k)=5(8/9)^k tending to zero, so it must not be described as having
infinite completion. Formula (16) alone is valid for these signed
rows too and cannot distinguish the conjecture.

The missing input is a same-source, maximal-lowbit bound on the complete
affine-cone price while degree and width grow. The finite integer hole
requires keeping the full conductor-weighted metric, but does not
refute that possible bound. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/positive_forms|source-selection sketch]] keeps this gap open, alongside signed discrepancy
and fully guarded incoming-head constructions.
