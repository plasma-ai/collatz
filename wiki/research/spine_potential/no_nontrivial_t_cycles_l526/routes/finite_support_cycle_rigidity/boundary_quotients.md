---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/boundary_quotients
desc: >-
  Fixed-flow quotients and monotone diagonal weights fail the Fredholm
  repair. A positive cyclic-observation quotient has kernel one but merges
  all normalized cycle sums; complex-span faithfulness remains essential.
tags: []
sources: []
status: open
created: 2026-10-24T13:06:49Z
updated: 2026-10-24T13:06:49Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/boundary_quotients

***

These are author-recorded arguments without independent verification.
The target is L526. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/_index|finite-support argument]]
proves that positive cycle-polynomial rigidity is equivalent to that target.
The results here test possible analytic suppliers, and prove no cycle exclusion.

Let H=ell^2(N_{>=1}), L e_n=e_{T(n)}, A=I-L, and F=L*. A bounded quotient
means a bounded surjection Q:H->X onto a complex Banach space and a bounded
operator B with QL=BQ. For a Hilbert quotient, X can be identified with the
orthogonal complement of a closed invariant subspace N=ker Q.

Preserving each individual cycle polynomial is weaker than injectivity on
the complex span of all cycle polynomials. Only the latter permits a complex
kernel dimension to bound the number of cycles. Even injectivity on the
integer cycle lattice is insufficient, as Section 3 explains.

## 1. The finite-depth quotient obstruction and the range boundary

[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_index|L1131 proves
that every quotient by a closed invariant N contained in ker(A^r), for fixed
finite r, retains infinite kernel and dense nonclosed range]]. Its proof gives
an explicit bounded right inverse U for A on H_E, where E={n:3 does not divide n}.
For each y in E, the two distinct predecessors p(y)=16y and
q(y)=2^(4-a)(2^a y-1)/3 have the same four-step image y. Choose a from
{1,3} if y=2 mod 3 or {2,4} if y=1 mod 3, avoiding 2^a y=1 mod 9.
The map R e_y=(e_p(y)+e_q(y))/2 has norm 1/sqrt(2), and

    U=-(I+L_E+L_E^2+L_E^3)R(I-R)^(-1),
    A_E U=I,     ||U||<=9+6sqrt(2).

Writing D={n:3 divides n}, the proof also gives

    ran A = H_E direct sum ran(I-S),

where S is the direct sum of backward shifts on chains s*2^j for odd
s divisible by three. Hence any closed invariant quotient by N contained
in H_E retains nonclosed range, even when N is not contained in one
finite generalized kernel. The closure of all finite generalized kernels
lies in H_E and is covered by this range obstruction.

The same conclusion holds when P_D N is finite dimensional. Closedness
of the dense quotient range would require

    H_D = ran(I-S) + P_D N.

The algebraic cokernel of I-S is infinite dimensional: harmonic sequences
1/(j+1) on distinct chains have linearly independent cosets. Any nonzero
finite combination has a nonzero harmonic sequence on one chain, and its
partial sums contradict the decay required of a square-summable preimage.
A finite-dimensional P_D N therefore cannot fill this cokernel. A successful
closed-range quotient must remove substantial directions on D, although
actual fixed vectors vanish on D.

## 2. Every cycle-preserving quotient must have exponential norm growth

The two-predecessor construction in Section 1 can be iterated at the common
time four. From each y in E it yields 2^d distinct E-predecessors at time 4d.
Distinctness at each level follows from uniqueness of the T^4-image. Let V_d
be this set and put

    v_d=2^(-d/2) sum_{x in V_d} e_x.

Then ||v_d||=1 and L^(4d)v_d=2^(d/2)e_y. For any bounded intertwiner Q,
provided Qe_y is nonzero,

    ||B^(4d)|| >= 2^(d/2) ||Qe_y||/||Q||,
    r(B) >= 2^(1/8).                                     (3)

The spectral-radius conclusion follows from the spectral-radius formula;
the formula applies on the Banach target space. A surviving cycle polynomial
has a nonzero image of at least one of its coordinate vectors. Every periodic
positive integer is in E: an odd step has image 2 modulo three, and a positive
cycle must contain an odd step. Thus (3) applies to any quotient preserving
even the trivial cycle polynomial.

This excludes every power-bounded or spectral-radius-at-most-one repair. It
does not exclude a Fredholm quotient whose operator has exponential growth.

For completeness, F=L* has no eigenvectors at any complex eigenvalue. For
lambda=0, b(Tn)=0 and the predecessor 2n give b=0. If 0<|lambda|<=1,
b(2^j n)=lambda^(-j)b(n) contradicts square summability unless b(n)=0.
If |lambda|>1, a nonrepeating forward orbit gives exponentially growing values
lambda^j b(n), while an eventually periodic orbit gives b=0 on its cycle and
then along its incoming orbit. Consequently there is no nonzero bounded
finite-dimensional L-quotient: its adjoint would supply an eigenvector of F.
This is another restricted obstruction, not a prohibition of all
infinite-dimensional Fredholm quotients.

## 3. A concrete quotient with kernel one that cannot count cycles

Choose any strictly positive phi in H, for example phi(n)=2^(-n). Set

    M = closure span{F^j phi:j>=0},
    Q=P_M,
    B=P_M L restricted to M.

The space M is F-invariant, so M-perp is L-invariant and QL=BQ. Moreover
B*=F restricted to M. If f in M is B-fixed, then

    <f,F^j phi>=<f,phi> for every j.

Thus a B-fixed vector with <f,phi>=0 vanishes; hence dim ker(I-B)<=1.
For a cycle C let c_C=sum_{n in C}e_n and mu_C=<c_C,phi> >0. Its image
Qc_C is nonzero and fixed, so the dimension is exactly one. But for all
cycles C,D,

    Q(c_C/mu_C)=Q(c_D/mu_D),

because their pairings with every F^j phi are equal to one. The construction
merges every cycle into the same one-dimensional fixed direction.

This is an explicit bounded quotient satisfying the superficially attractive
conditions "each positive cycle polynomial survives" and "kernel dimension
one," independently of whether nontrivial cycles exist. Those conditions hold without a cycle census. The affine controls below
refute the corresponding general cycle-count inference; no refutation of
L526 or Fredholm assertion for this quotient is made.

The scalar field matters. With phi(n)=t^n for a transcendental real t in
(0,1), the scalar mu_C values are linearly independent over Q for distinct
cycles: a rational relation would be a nonzero polynomial vanishing at t,
and the cycles have disjoint supports. Therefore this same quotient can be
injective on the integer cycle lattice while collapsing its complex linear
span to one dimension. Integer-polynomial faithfulness alone does not repair
a complex-dimension argument.

## 4. Monotone weighted Hilbert norms also fail the Fredholm test

Let w(n)>0 and let H_w have squared norm sum_n w(n)|a(n)|^2. Assume the
same transfer L is bounded on H_w. Suppose first that w has uniform local
comparison: for all sufficiently large integers x<=y<=6x,

    C^(-1) <= w(y)/w(x) <= C                              (4)

for one constant C. Then I-L is not Fredholm on H_w.

Put theta=log(2)/log(3). For a length M choose the binary word whose first
j entries sum to O_j=floor(j theta), 0<=j<=M. Every binary word is
realized by an entire residue class of positive integers modulo 2^M. One
direct induction proves this: once the first j parities are fixed,

    T^j(n)=(3^(O_j)n+c_j)/2^j,

and the odd coefficient 3^(O_j) selects exactly one of the two lifts of
n modulo 2^(j+1) for the next prescribed parity.

For any start n_0 in that class, its first M iterates have the form

    n_j = gamma_j n_0 + beta_j,
    gamma_j = 3^(floor(j theta))/2^j in (1/3,1],
    0 <= beta_j <= 3j/2.

The last bound follows by summing the additive contributions 1/2 at the odd
steps: each is subsequently multiplied by gamma_j/gamma_(i+1)<=3. By
choosing n_0 arbitrarily large in its residue class, all n_j lie in
[n_0/3,2n_0]. They can also all be made distinct. For i!=j the slopes
gamma_i and gamma_j are distinct, by multiplicative independence of two and
three; their affine equality excludes at most one starting value. Only
finitely many such equalities must be avoided for a given M.

Set v_M=sum_{j=0}^{M-1}e_{n_j}. The exact telescoping identity is

    (I-L)v_M=e_{n_0}-e_{n_M}.

All M+1 weights are comparable with ratio at most C by (4), so

    ||(I-L)v_M||_w^2 / ||v_M||_w^2 <= 2C/M.               (5)

Choose the starts so that their whole supports escape to infinity. The
normalized v_M are then weakly null unit vectors. If I-L had closed range
and finite-dimensional kernel K, it would satisfy

    ||(I-L)x|| >= c dist(x,K).

Weak convergence and finite dimensionality give dist(v_M/||v_M||,K)->1,
contradicting (5). This proves the assertion. The construction uses actual
positive integers and their exact finite orbits, not rational or 2-adic
points; it asserts no infinite realization of the balanced word.

Condition (4) is automatic for every monotone positive weight for which L
is bounded. Write K=||L||^2. Applying L to e_n yields

    w(Tn)<=K w(n).                                       (6)

If w is decreasing, (6) at 2n gives w(n)<=K w(2n).
For x<=y<=6x, three iterations and monotonicity give

    K^(-3)w(x)<=w(y)<=w(x).

If w is increasing and n>=4, take the largest odd m<=n. Then
T(m)>=(5/4)n, and (6) gives w(Tm)<=K w(n). Iterating this growth
nine times reaches at least 6n, since (5/4)^9>6. Hence for x>=4 and
x<=y<=6x,

    w(x)<=w(y)<=K^9 w(x).

In either monotone case K>=1 and (4) follows. Thus no increasing or
decreasing diagonal weight that keeps L bounded makes I-L Fredholm. This
includes every power weight n^s, for any real s, and the usual monotone
logarithmic variants. Rapid monotone weights cannot evade the theorem while
keeping the same transfer bounded.

The same singular-sequence proof applies after a bounded intertwining quotient
if the quotient norms of these normalized balanced packets stay bounded below.
A Fredholm quotient must therefore collapse all such candidate singular
sequences that it does not move into a finite-dimensional kernel. Since their
images are weakly null, a finite-dimensional kernel cannot absorb a subsequence
whose quotient norms stay bounded below.

## 5. Controls, exact remaining gap, and next attempt

None of these results excludes an actual cycle. The two-predecessor, four-step
inverse branching, fixed-flow quotient obstruction, and weighted approximate-cycle
construction address analytic suppliers. They do not claim to distinguish
3n+1 from 3n-1 or 5n+1. In particular, the cyclic-observation quotient works
for a bounded deterministic transfer with several genuine cycles and merges
them exactly as calculated; those controls expose why survival is insufficient.

The finite-prefix weighted obstruction extends by the same reasoning to an
odd affine multiplier a>2 and offset plus or minus one: balanced slope
log(2)/log(a), large positive parity-realizing starts, and bounded additive
errors supply approximate cycles. This is appropriate for an obstruction to
Fredholm reasoning; it is not a cycle-exclusion argument. Integrality is used
explicitly in the residue realization and inverse branches, while no supplied
bound treats an arbitrary rational cycle as an integer cycle.

The full proof sketch has the following exact disposition:

* Finite fixed polynomials are linear combinations of genuine cycle
  indicators (the retained finite-support cycle argument).
* [GAP 1: false supplier.] Quotient only the incoming fixed flows, or any
  bounded depth of generalized fixed flows, and obtain a finite Fredholm
  kernel. L1131 refutes this supplier.
* [GAP 2: false supplier.] Keep the same transfer on a monotone weighted
  Hilbert space and obtain Fredholmness. Section 4 refutes this supplier.
* [GAP 3: false general inference.] Count cycles from individual survival
  and a one-dimensional quotient fixed space. The affine controls refute
  this dimension inference; Section 3 constructs the quotient without
  assuming a cycle count for the positive multiplier-three map.
* [GAP 4: open replacement.] Construct an explicit quotient, with no prior
  cycle census, that is faithful on the complex cycle span, kills the
  nonclosed-range directions on D and the balanced finite-orbit packets,
  and admits a one-dimensional kernel computation. It must also have
  spectral radius at least 2^(1/8). No such construction is supplied.

For the concrete quotient in Section 3, the remaining faithfulness condition
is exactly equivalent to L526: with only the trivial cycle the cycle span is
one dimensional and Q is nonzero there; with a second cycle, the two independent
cycle sums have dependent images. Its kernel computation is already complete
and provides no tool for proving that faithfulness. For a different quotient,
the combined faithfulness and kernel bound would be sufficient for L526; no
strict weakening or converse construction is claimed here. The proposed tool
would be a Fredholm or other exact kernel computation, but the ordinary
fixed-flow and monotone-weight implementations are now excluded.

The strongest justified next direction is to change the operator or its
non-diagonal topology, and explicitly test faithfulness before any index
calculation. A mere quotient of incoming fixed flows, finite iterations of
that construction, monotone diagonal reweighting, or a cyclic positive
observation cannot be the repair. An actual candidate would have to explain
arithmetically why it collapses the arbitrarily long balanced finite packets
while retaining linearly independent genuine cycle sums. No concrete
proof-producing candidate with that property is presently constructed, so
this analysis supports returning to the arithmetic cycle equation rather
than spending further on those ruled-out analytic suppliers.

## 6. An exact integer-polynomial control for the observation quotient

For the positive 3x-1 shortcut map, {1} and {5,7,10} are distinct cycles.
At phi(n)=2^(-n), their moments are 1/2 and 41/1024. Therefore

    h=512*(e_5+e_7+e_10)-41*e_1

is a nonzero finite integer-coefficient fixed vector with
<h,F^j phi>=0 for every j>=0. The cyclic-observation quotient kills h,
even though it preserves each cycle polynomial separately. This is an
explicit control against the dimension-count inference, not a disproof
of L526. The same general construction merges the positive 5x+1 cycles
{1,3,8,4,2}, {13,33,83,208,104,52,26}, and
{17,43,108,54,27,68,34}. Their different affine operator is used in
each case. Negative 3x+1 cycles are outside the positive-index space.

The proof-producing replacement would have to retain complex linear
independence of all actual cycle sums while removing the specified
nonclosed-range directions. No such replacement has been constructed.

## Exact diagnostics

The
[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/evidence/_index|finite diagnostic]]
checks the inverse construction for every y<=2000 prime to three, literal
balanced parity prefixes of five specified lengths, six affine cycles, and
the observation-kernel witness. These are finite author checks. All universal
operator assertions rely on the displayed arguments and the L1131 proof.
