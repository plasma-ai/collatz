---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/boundaries
desc: Full boundary cancellation, actual image constraints and the open price.
tags: []
sources: []
created: 2026-10-29T15:12:09Z
updated: 2026-10-29T17:37:48Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/boundaries

***

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/geometry|complete
cross-coordinate construction]] retains every allowed polynomial direction
around the boundary output, with exact integral congruences and cancellation.
Its joint-metric and odd-ray selections improve finite prices and coefficient
costs. Complete fixed-ray continuation still has index jumps and ray loss;
the next source-conditioned construction must allow changing directions.

The direct-output route has an explicit independent contact with a coefficient
norm bounded uniformly in run depth. Its guaranteed primitive price is still
negative at the first independent grade. This separates two open tasks:
building an output after cancellation, and paying its complete original image.
All claims below are author-recorded, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/_index|whole-L527
sketch]] still needs a construction at the same cofinal cuts of one arbitrary
actual H1 source.

## Exact source and image interfaces

Fix one original positive integer x0, C=x0+1 and w=2/3. If E'_k,x'_k
are the even count and state immediately after k odd steps, set
u_k=2^E'_k(x'_k+1). The complete literal source has coefficients
c_k=2^E'_k(2^r_k-1), where r_k is the next complete even block. The
full grade-n, order-N contact lattice is

    K_(n,N)={(Q,R) integral: deg Q<=n, deg R<n, QF-R=0 modulo z^N}.

[[theory/g1_tower/L12378_literal_orbit_floor/_index|The exact orbit moment
identity]] gives, for Q=sum q_i z^i and psi_m=sum q_i u_(m-i),

    3^n(CQ(w)+R(w))=2^n psi_n,
    2psi_(m+1)=3psi_m for n<=m<N,
    v2(3^n(CQ(w)+R(w)))>=N+E'_(N-n)

when the value is nonzero. This is a common guaranteed floor; a selected
pair can have additional actual precision. Complete coefficient gcd,
complete image gcd and this value valuation are different quantities.

A zero source coefficient does not imply a zero convolution row. The
same claim shows that on distinct-state prefixes, a fully zero row in
n<=m<=2n-1 requires

    (1-log2(3/2))n<=log2(8x0/3)-1-log2(3/2)+log2(n)/6.

It is impossible for sufficiently large n at fixed x0. This says nothing
about dependencies among nonzero rows, or zero rows beyond that band.
Those are the cancellations a successful repair would have to use.

The complete odd-saturated image is also not determined by the common
floor. [[theory/g1_tower/L12377_strict_contact_image/_index|The full seed-62
counterexample]] at n=8,N=15 has maximal common precision 20 but image

    S={(a,b):b+63a=2^20 a modulo 2^21},

strictly smaller than the residue lattice at precision 20. Pricing by
the actual S, as in
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/pricing|the
odd-content pricing formula]], survives. Replacing S by the residue
lattice loses a genuine binary image condition.

## Two complete deep runs and the original head

[[theory/g1_tower/L12379_two_pulse_contact_lattice/_index|The two-pulse
elimination]] computes the full contact lattice across both next border
rows. It retains the following pulse C1, which cannot be omitted when
the next run has depth one. Its disjoint Q supports give an exact global
weighted minimum. That weighted minimum is not an optimum primitive
image price.

For the d=10,g=1 source x0=5453822, the weighted minimum divided by its
orbit floor is 7989 at N=20, 81350655/512 at N=21 and 309155325/1024
at N=22. The corresponding primitive bit-margins are 9,6,8. A different
combination can have a better image price because its content is different.

Split a source just after a odd steps and E even steps. Let
F_orig=P+2^E z^a F_local and H=3^a P(w). Then

    3^a C_orig+H=2^(a+E) C_local,
    (Q,R) -> (Q,QP+2^E z^a R),
    (A,B) -> (3^a A,HA+2^(a+E)B).

[[theory/g1_tower/L12381_prefix_ternary_strata/_index|The complete-prefix
transport theorem]] proves these identities and the exact support of
new image content: only 2 and 3, with at most a new ternary factors after
local primitivization. The original seed is never replaced by the local bank.

Four retained positive prefixes of lengths 0,20,40,60 give selected
joint-class actual margins 19,29,33,43. The exhaustive coefficient box
[-32,32]^2 gave only 12,18,16,15. These are finite comparisons, not
proofs of global optimality or of an infinite fixed-integer supplier.

## A full plateau and an independent constant-norm output

Consider the complete parity word

    E O^d (E O E E) O^(d+2) (E O O E O E E) O^(d+4) E E O.

For d>=13 let a(z)=1+6z, B(z)=1+2z^2+12z^3, b(z)=8z^3 B(z), and

    F_d=1+2a z^d+2b z^(2d)+768z^(3d+10), N=3d+11,
    q=a-bz^d, r=a+(2a^2-b)z^d.

[[theory/g1_tower/L12380_constant_norm_boundary/_index|The full plateau
and boundary theorem]] proves

    K_(n,N)=z^5(q,r) Z[z]_(<=n-d-12) for n<2d.

Every specialization in this band has the same primitive image direction.
The theorem then constructs an integral primitive pair V_d at grade 2d
whose cross with (q,r) is a nonzero monomial and whose complete l1 norm
is exactly 167966530432 for d>=17. The whole rational denominator is
the constant 2^7*3^11. Its proof uses six fixed coefficient clusters,
so the uniform statement does not rest on extrapolating finite tests.

For a fixed complete original prefix, the same output has guaranteed
primitive margin (3-2log2(3))d+O(1). Its grade costs more than its
common contact precision supplies; the image content is eventually
constant. This particular new direction therefore does not automatically
pay, despite the uniform coefficient norm. No lower bound on other
selected contacts follows.

A fixed 20-step original head, with a=12,E=8, gives the exact table:

| d | old direction guaranteed margin | new direction guaranteed margin | new actual margin |
|---:|---:|---:|---:|
| 17 | 20 | -18 | -9 |
| 24 | 30 | -19 | -6 |
| 32 | 41 | -21 | -8 |
| 64 | 86 | -26 | -13 |
| 128 | 177 | -37 | -22 |
| 256 | 358 | -59 | -45 |
| 512 | 720 | -102 | -88 |

The new original pair norm has bit length 46 throughout this table and
its full image has content valuations (v2,v3)=(7,1). The old direction
is the plateau's single direction. Its growing finite margins remain
below the varying original integer ceilings; the inputs are not one
infinite orbit. Native prescribed initial-pair acquisition is also open.

## Ternary strata and a complete selected correction

Divide the images of a complete local basis by their common gcd g0 and
write the resulting rank-two lattice as L, with s*=v3([Z^2:L]). For
normalized images (a_i,b_i), set f_i=H a_i+2^(a+E)b_i and
nu_i=(a_i C_local+b_i)/delta, where delta is the value gcd. The joint
class with binary level j, ternary stratum s, and prefix exponent r is

    f.t=0 modulo 3^(s+r),
    nu.t=2^j modulo 2^(j+1),
    a.t=3^s modulo 3^(s+1),  0<=r<=a.

Searching only s=0 is incomplete: span{(3,0),(0,1)} has no unit slope
although its common gcd is one. L12381 proves that s=s* always gives
a solution, by a lattice-index lift followed by coefficientwise CRT.
It gives the bound

    |t_i|<=3^(s*+max(r,1))*2^(j+1)/2.

The generic bound spends the additional precision and odd content it
obtains. It does not rule out cheaper representatives in the specific
source-dependent classes. The retained exact tests cover 555 deterministic
lattices, plus literal original-source selections.

At the first independent borders d=16,24,32 of the fixed shallow pattern,
the normalized ternary image index is s*=10. Testing strata
0,floor(s*/2),s* restores classes missed by a unit-only selector. At
r=a the selected actual/guaranteed margins are 31/12,36/9,43/16.
Discovery used exact affine HNF, complete original coefficient norms,
and nearby translates of a reduced basis. Above rank six it tested only
axis neighbors. No shortest-vector or optimum-price conclusion is claimed.

## Growing boundary polynomials

For F=1+A(z)t+B(z)t^2+C(z)t^3, t=z^d, the natural pair is
q=A-Bt, r=A+(A^2-B)t. If A(0)!=0 and gcd(A,B)=1, then
[[theory/g1_tower/L12382_coprime_boundary_jet/_index|the inverse-square
and residual-jet construction]] gives an explicit independent integral
contact at its actual grade. It pays all Bezout denominators and all
low residual coefficients. No cheapness follows from coprimality alone.

The first varying-complexity test replaces the two shallow stretches by
(E O)^floor(d/4) E E and (E O O)^floor(d/4) E E. The full selected
lattice witnesses give:

| d | selected grade, contact order | complete original norm bits | selected actual / guaranteed margin at r=a |
|---:|---|---:|---:|
| 10 | 23,43 | 36 | 37 / 9 |
| 16 | 35,67 | 52 | 39 / 9 |
| 24 | 50,97 | 73 | 39 / 7 |

The initial matrices have no one-entry or two-entry row pivots, so the
simple sparse elimination does not begin on these examples. The explicit
inverse-square construction on the very same sources gives:

| d | deg A,B,C | actual output grade | complete original norm bits | actual / guaranteed margin |
|---:|---|---:|---:|---:|
| 10 | 2,8,12 | 23 | 39 | -6 / -11 |
| 16 | 4,14,18 | 37 | 79 | -35 / -43 |
| 24 | 6,20,24 | 53 | 115 | -62 / -72 |

Its denominator bit lengths are 27,68,107; residual jet lengths are
5,7,9; and primitive local norm bit lengths are 31,71,110. The full
old contacts have grades 24,38,54, each one above the respective new
output. These are actual unsuccessful output prices, not just a loose
bound for a large scalar relation. The first table prevents treating
them as a lower obstruction to all complete contact selections.

On the fixed shallow pattern the general construction gives grades
33,65,129 at d=16,32,64, with denominator bit length 30 and local norm
bit length 44 throughout. Growing boundary data, rather than run depth
alone, is visible in this construction's cost.

## Remaining link and next construction

The open input is a source-conditioned bound for a selected correction
combining these explicit boundary contacts with the rest of the complete
contact lattice, while paying the entire original prefix and image gcd.
It must apply at the same cofinal cuts of every actual H1 source.
The full supplier remains target-equivalent by the integer contradiction
and converse vacuity, not an independently established weaker keystone.

[[theory/g1_tower/L12383_complete_cross_section/_index|The complete cross
section]] parameterizes every direction around the explicit inverse-square
output. Exact integral congruences recover the inexpensive witnesses in all
three growing-boundary examples. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/geometry|selected
geometry account]] imposes complete binary and ternary conditions, prices
the coefficient and image rows jointly, and permits odd-ray corrections.
Its finite bounds are for specified classes and rays. The next construction
tracks changing directions and growing grade through complete boundaries.
A source-conditioned quantitative theorem for these classes and acquisition
from arbitrary H1 both remain open.

The signed and quinary cycle controls, the inflated-relation control and
Delta(M)=9(M-7)/4096 remain intact. The multiplier-five pre-lattice margin
is negative. Formal elimination alone cannot supply the positive-integer,
ternary-specific estimate missing from the whole argument.
