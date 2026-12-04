---
name: research/moving_height_block_potential/source_carry_phase/native_transport
desc: |
  Exact source-word exchanges and simultaneous signed capacity allocation, with finite native payments and an open uniform residual bound.
tags: []
sources: []
created: 2026-10-29T11:29:23Z
updated: 2026-10-29T13:30:47Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport

[[research/moving_height_block_potential/source_carry_phase/_index|..]]

[[research/moving_height_block_potential/source_carry_phase/native_transport/evidence/_index|evidence/]]: Fresh native exchange populations, exact flow certificates, retained cut replay, full carry and high-height supplier competition checks.

[[research/moving_height_block_potential/source_carry_phase/native_transport/finite_payments|finite_payments]]: Exact whole-core moment and carry flows, shared-capacity cuts, and high-height failures of pointwise zero-defect supplier sharing.

[[research/moving_height_block_potential/source_carry_phase/native_transport/paired_sources|paired_sources]]: An infinite guarded family of actual source pairs has cancelling moment increments and strictly negative full-carry drift at its first proper reveal.

[[research/moving_height_block_potential/source_carry_phase/native_transport/scope_limits|scope_limits]]: Exact scope of diagonal norm losses, count-only survivor shortcuts, primitive resonances, native controls and fixed-horizon time bounds.

[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/_index|signed_smoothing/]]: Exact center allocation and terminal cancellation reduce native moment payment to signed weighted norms; uniform arithmetic bounds remain open.

***

## Purpose and standing

The [[research/moving_height_block_potential/source_carry_phase/carry_moments|source-count moment and full-carry construction]]
pays its initial norm, but leaves signed transport over the unchanged native
population open. This construction pairs distinct original sources by exact
exchanges in their first parity words. It gives feasible simultaneous flows,
an explicit residual to estimate, exact finite payments, and an unbounded
guarded family of cancelling pairs. It supplies no uniform population bound.

A separate
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/_index|center allocation and terminal cancellation construction]]
also has an exact feasible flow. It telescopes each original before
transporting its terminal debt, and gives a uniform full-carry inequality
when its proper second-word count satisfies20w<=11H. The remaining
signed terminal norm and its slice means are open. A deterministic
Walsh coefficient hypothesis is a separately sufficient tested input.

All arguments and computations here are author-recorded. No independent review
or whole-target proof is asserted. HIGH, OH, later block estimates, TAIL, D16
and convergence remain open. A pairing of two originals is never interpreted
as consecutive blocks of one original.

[[theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_index|L12603 records the exact exchange and allocation inequalities]],
[[theory/models_computation/moving_height_blocks/L12604_finite_native_transport/_index|L12604 the finite complete-population payments and capacity failures]],
[[theory/models_computation/moving_height_blocks/L12605_paired_source_drift/_index|L12605 the infinite guarded pair class]], and
[[theory/models_computation/moving_height_blocks/L12606_zero_sharing_deficit/_index|L12606 the refuted pointwise zero-deficit assertion]].
All four have author standing, tier 0.

## Unchanged source population and increments

Let T(n)=(3n+1)/2 for odd n, and T(n)=n/2 for even n. The accelerated odd
map strips the entire valuation after an odd multiplication. For odd
x in [2^h,2^(h+1)), let its first raw block end at y after t odd operations
and A halvings, the first accumulated valuation strictly greater than h.
Let k count odd bits among the first h shortcut steps. Thus k=t or k=t-1.
Put epsilon=2^-44 and

    H=floor(log2(3^t x/2^A)).

The native core A_h retains exactly

    100k<99h,
    (1+epsilon)3^(k+1)>2^(h+1),
    (1+epsilon)3^t>=2^A,
    H>=h.

These are the same original guards as in
[[research/moving_height_block_potential/source_carry_phase/source_norms|the native source norm]].
The positive carry identity is 2^A y=3^t x+C. No survivor guard or source
representative is changed to form the exchange graph. An admitted core path
cannot have hit 1 earlier: thereafter its homogeneous part is at most its
actual endpoint 1, contrary to H>=h for h>=1.

Put p=33/32, s=33/64, q=3^s, lambda=(1+q)/(2*2^s),
a=q/(2*2^s-1), and delta=(q-1)/(q+1). After the forced odd step from y,
reveal the actual bits b_1,b_2,... starting from (3y+1)/2, with w_r their
first r odd count. Freeze all quantities at r=H. Before freezing,

    M_r=a lambda^(H-r) [3^(t+w_r)/2^(A+r)]^s,
    d_r^p=M_r-M_(r-1)=delta M_(r-1)(2b_r-1).

For the carried version retain the full original-source identity
2^AA n=3^T x+CC. Immediately after the forced odd step,

    T=t+1, AA=A+1, CC=3C+2^A,
    R=CC/3^T, Z=2^AA/3^T.

A zero bit changes (R,Z) to (R,2Z); a one bit changes it to
(R+Z/3,2Z/3). Set V=R^(1/32)+6000 Z^(1/32), Y_r=M_r V_r, and
d_r^Y=Y_r-Y_(r-1). The M exponent t+w_r is distinct from the full affine
count T=t+1+w_r. Every carry remains attached to the same x.

For either choice of increments the desired positive debt is formed only
after whole-core aggregation:

    P_p=sum_r (sum_(x in A_h) d_r^p(x))_+,
    P_Y=sum_r (sum_(x in A_h) d_r^Y(x))_+.

Their separate allowances are L_p=2^(h-1)lambda^(2h)/2 and
L_Y=18002*2^(h-1)lambda^(2h). The
[[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_index|conditional p-moment normalization]]
would give HIGH for h>=4200 from P_p<=L_p. The
[[theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm/_index|paid first-boundary carry norm]]
together with P_Y<=L_Y would give HIGH for h>=55000. Neither implication
pays its intervening finite range starting at 71 or any later-block obligation.

## Exact exchange graph

For a length-h chronological parity word w with k ones, put

    C(w)=sum_(i:w_i=1) 3^(k-1-nu_i)2^i,
    nu_i=number of ones before i.

Its unique original in [2^h,2^(h+1)) is

    x(w)=2^h+[-3^(-k) C(w) mod 2^h].                 (INV)

To justify uniqueness and realization, unwind T one step at a time. Each
prescribed bit fixes one new binary digit of x, because multiplication by
an odd integer is invertible modulo each power of 2. Induction gives
2^h T^h(x)=3^k x+C(w); its congruence is exactly (INV). Thus all length-h
words biject with source residues modulo 2^h. The condition w_0=1 picks
odd originals, and changing the representative to x(w) preserves the word.

Vertices are the words of all originals in A_h. Join two vertices if they
exchange a one and a zero at positions i,j>=1. Both endpoints must pass the
original native guards. The graph preserves k and may change t,A,H and all
subsequent bits. It is a subgraph of the full fixed-count exchange graph,
not an independent random-word law.

The carry of a neighbor can be computed without replaying the prefix. Write
c_i=3^(k-1-nu_i)2^i at a one position i, and exchange it with a zero at j.
Changing the ranks of the intermediate ones gives

    i<j: C(w')=C(w)-c_i+2 sum_(i<a<j,w_a=1)c_a+3^(k-nu_j)2^j;
    j<i: C(w')=C(w)-c_i-(2/3)sum_(j<a<i,w_a=1)c_a+3^(k-1-nu_j)2^j.

In the second expression every divided summand is a multiple of 3. The
source from (INV) then gives the integer n_h=(3^k x+C(w'))/2^h.
If n_h is even, the first raw block has t=k and A=h+v2(n_h).
If n_h is odd, it has t=k+1 and A=h+v2(3n_h+1). Strip exactly these
powers to get y and recompute H. This supplies both first families with
their full carries and original height guards.

## Simultaneous supplier allocation

Fix a reveal depth and either increment. For positive vertices use demand
D_u=d_r(u)>0; for negative vertices use supply S_v=-d_r(v)>0. Frozen
vertices have zero capacity. Define

    L_v=sum_(z positive,z~v) D_z,
    rho_u=sum_(v negative,v~u) S_v/L_v.

Every used L_v is positive, since u contributes to it. An empty rho sum
is zero. Offer q_uv=D_u S_v/L_v, then cap all offers to a recipient by

    f_uv=q_uv min(1,1/rho_u),

with multiplier one for rho_u=0. The offered column sum is at most S_v;
capping decreases it. The received row sum is D_u min(1,rho_u).
Therefore this is a simultaneous feasible flow, with remaining demand

    R_r^split=sum_(u positive) D_u(1-rho_u)_+,
    (sum_(x in A_h) d_r(x))_+ <= R_r^split.          (SS)

The last inequality follows because the total transferred supply cannot
exceed total supply. Different reveal depths use distinct increments;
no capacity is spent twice at one depth. The formula uses every positive
competitor of every supplier. Restricting L_v to a selected panel would
not justify (SS) for the whole population.

The concrete sufficient inputs are

    sum_r R_r^split <= L_p  for the p increments,     [OPEN]
    sum_r R_r^split <= L_Y  for the Y increments.     [OPEN]

Both remain open for all h>=71. The allocation resolves bookkeeping of
overlapping suppliers. It does not bound the native arithmetic size of
the set where rho_u<1 or its weighted cost. The
[[research/moving_height_block_potential/source_carry_phase/native_transport/finite_payments|exact finite payments and counterexamples]]
show that the pointwise shortcut rho_u>=1 is false even at target heights.

## Hall deficiency and restricted graphs

For a positive set S let Gamma(S) be all adjacent negative vertices. Every
feasible flow leaves at least D(S)-S(Gamma(S)) unpaid. In fact the optimal
residual is

    max_(S subset positive) [D(S)-S(Gamma(S))],       (HD)

including the empty set. To see equality, take a maximizing feasible flow;
one exists by compactness of its bounded finite flow polytope. In its
residual network no positive-capacity path can join an unpaid demand to
an unused supplier, since augmenting along it would increase the flow.
Reachability therefore supplies a cut with no positive-capacity crossing.
Summing its saturated capacities gives exactly the displayed deficiency.
This argument permits real capacities; it does not assume rational weights.

In finite evidence, positive demands are enclosed from above and supplies
from below. Feasible integer flows certify upper residual bounds. A cut
with equality certifies optimality for that outward model. Subtracting the
sum of all capacity enclosure widths gives a lower bound for the true
optimal residual. These certificates distinguish a bad matching order
from inadequate edges; they give no asymptotic expansion theorem.

## Signed edge-energy alternative

Set N_u=sum_(v negative,v~u)S_v. On each positive-negative edge define
mu_uv=D_u S_v/N_u and nu_uv=D_u S_v/L_v. Then min(mu_uv,nu_uv) is feasible:
mu has row sums D_u and nu has column sums S_v. Let I be isolated positive
demand, A=sum mu, B=sum nu and J=sum sqrt(mu nu). Its residual is

    I+(A-B+sum|mu-nu|)/2
      <= I+(A-B+sqrt((A+B)^2-4J^2))/2.              (HE)

Indeed |mu-nu|=|sqrt(mu)-sqrt(nu)|(sqrt(mu)+sqrt(nu)); Cauchy-Schwarz
gives the radical. This is an estimate on actual exchange incidences,
with the signed A-B retained. A uniform sum of (HE) below the appropriate
allowance is another open sufficient input. The finite evidence includes
a failure of the particular simplification that discards A-B and bounds
the whole sum only by its unsigned scalar energy. That failure does not
rule out other energy estimates.

## Controls, evidence, and remaining obligations

The allocation inequalities are map-independent algebra. They imply no
arithmetic estimate for another map's native graph. The
[[research/moving_height_block_potential/source_carry_phase/native_transport/paired_sources|guarded infinite pair construction]]
uses the plus-map affine action on 110 words and its exact terminal
residues; it is not asserted for a control map. Native 3x-1 cycles 5,17
and 5x+1 cycles 13,17,27 remain unpaid. The minus-map finite convergence
base fails, and the 5x+1 initial moment rate does not decay.

The [[research/moving_height_block_potential/source_carry_phase/native_transport/evidence/_index|replay evidence]]
retains exact original carries, native word membership, both first
families, changing H, and all freezes. Finite flows are finite statements.
The infinite paired class is sparse and pays one reveal only. Neither
constructs an all-height source cover or the later multiblock AW and
pointwise TAIL estimates. The remaining local task is the weighted
exception sum in (SS), with all native competitors retained. Its
mathematical truth is unknown.
