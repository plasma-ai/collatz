---
name: research/spine_potential/paid_excursion/primitive_rank
desc: "A positive primitive predecessor rank reduces coefficient control to an open integer-height price."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/paid_excursion/primitive_rank

[[research/spine_potential/paid_excursion/_index|..]]

[[research/spine_potential/paid_excursion/primitive_rank/certificates|certificates]]: Repeated blocks pay their endpoint; specified local valuation and digit rank certificates fail.

[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|evidence/]]: Exact primitive-rank, full-admission, repetition, valuation and digit-collision checks, with separate discovery tools.

[[research/spine_potential/paid_excursion/primitive_rank/supplier_forms|supplier_forms]]: Clock-free and clocked source suppliers, exact bit-exhaustion thresholds, and a bidirectional census test.

***

The target remains [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
This construction gives an arithmetic recurrence and a sufficient upper-price
statement. The recurrence and its conditional consumer have author standing;
the price is open. Neither a proof of L529 nor a strictly weaker keystone
classification is asserted.

## Literal primitive records

For the positive shortcut-three map, a nonempty parity word W is primitive
if its coefficient lambda_W is greater than one and every nonempty proper
prefix has coefficient greater than lambda_W. In particular 1 and 110 are
primitive. An edge n -> z means that W is the actual word at the positive
integer n and ends at z. The complete affine map is

    T_W(n)=(P n+B)/Q,  P=3^o, Q=2^k, P>Q, B>0.

Thus n<z. Define D(z) to be the largest number of edges in a positive
integer chain ending at z, allowing the empty chain. The
[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|rank and record theorem]] proves

    D(z)=max({0} union {D(n)+1: n -> z}),  D(z)<=z-1,
    lambda_u<=(3/2)^D(x_u)  for every original-live time u.

The last inequality follows by selecting successive future minima of the
coefficient on the full interval [0,u]. Each selected interval is a literal
primitive edge. It keeps the selected endpoints and the original admission.
The rank itself maximizes over all positive predecessors, a stronger object
than the actual chain from one original. It does not reconstruct an
unrestricted phase-function optimum.

## Complete conditional proof sketch

1. Follow one fixed positive original m at all horizons, with coefficient
   lambda_u and first dip sigma. The literal record decomposition above holds
   for every u<sigma.
2. **[GAP 1]** Establish
   [[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|the uniform rank price]]:
   there is C>=1 such that (8/5)^D(z)<=C(z+1) for every positive z.
3. More generally, a price q^D(z)<=C(z+1) for any q>3/2 gives, by
   [[theory/spine_potential/paid_excursion/L9006_primitive_rank_price_consumer/_index|the exact consumer]],

       lambda_u<=(C Gamma_u)^r,
       Gamma_u=(x_u+1)/lambda_u,
       r=log(3/2)/log(q/(3/2)).

   This Gamma belongs to the same original orbit throughout.
4. On an infinite survivor, the author-recorded
   [[theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_index|L8999 consequence of L6000/L6001]]
   gives finite Gamma_infinity and lambda_u tending to infinity. The price
   would contradict this. The
   [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|stopping/divergence bridge]]
   would then exclude every divergent positive orbit. These inherited premises
   retain their stated standing; the implication does not establish its open
   antecedent.

For q=8/5 the elementary bound Gamma_u<=m+1+u alone leaves the clock
exponent r=log(3/2)/log(16/15), much too large for the calibrated clock
prices. Finite Gamma on a hypothetical survivor is the specific input used
by this consumer. The relation of the sufficient rank price to the whole
target in the reverse direction is unknown.

## The height obligation

Let a_N be the least positive endpoint of an N-edge chain, when the level is
nonempty. GAP 1 is equivalent to

    a_N+1>=(8/5)^N/C.

For a composed literal word with affine data (P,Q,B), endpoint admission is

    z = B Q^(-1) mod P,     Qz-B>=P,
    n=(Qz-B)/P.

In fact positive endpoint admission permits positive reverse iteration at
every step. Keeping the displayed positivity check makes the source cost
explicit when selecting a least representative. Full carries, the order of
composition and the least positive representative all matter. An average
over cylinders does not supply a_N.

The [[theory/spine_potential/paid_excursion/L9004_primitive_predecessor_cylinder_mass/_index|primitive mass theorem]] gives

    rho=sum_(W primitive)3^(-o_W)<=7/12,
    Haar(union of N-fold endpoint cylinders)<=rho^N.

Its elementary first-passage proof retains the tail. Exact finite dynamic
programming through 256 symbols bounds rho between 0.5171603941 and
0.5171606099. Although (8/5)rho<=14/15<1, counting integer points in
each class still has the lattice boundary term. Passing from this mass to
a least-positive-representative bound is **open**, not a consequence of the
geometric series. The union of all live endpoint cylinders also misses at
least 1/12 of ternary-unit Haar measure. Full unit coverage is false.

A live predecessor of a coefficient survivor is a smaller positive
survivor: concatenate its actual live word with the survivor's orbit.
Thus a least positive survivor would avoid all these cylinders. This
descent reduction leaves an unpaid set of primitive roots. For example,
1 and 7 have no smaller live predecessor. For 7, the full live paths
from possible smaller sources end at their first dips as
1,2,1; 2,1; 3,5,8,4,2; 4,2; 5,8,4; and 6,3. None has
endpoint 7 before a dip. Divisibility by three is therefore not the
only obstruction to finding an incoming live edge. No finite stopping
argument for every root of this kind is established.

## Finite tests and their scope

The [[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|retained exact checker]]
constructs the complete finite graph through 2^24. It has 8,676,589 edges,
maximum rank 21, no stopped or overflowing path, and no violation of
8^D(z)<=5^D(z)(z+1). Independent exact reconstruction agrees through
4096. This is a finite pass of the constant-one price, not a uniform proof.

The [[theory/spine_potential/paid_excursion/L9007_primitive_rank_stronger_price_counterexample/_index|sixteen-edge chain ending at 2308]]
refutes D(z)<=2 log(z+1) and (13/8)^D(z)<=z+1. It does not
refute either bound with an arbitrary constant, nor the 8/5 candidate.
All eleven prescribed finite original optima are decomposed without changing
their originals, and the original selected-mass corrections and repeated-core
controls remain checked. Native five has a finite six-edge failure of the
analogous constant-one price with base 8/3, above its own coefficient cap
5/2. The three-map base 8/5 is below that cap and would not supply a
five-map consumer.

## Repairs and the next link

The [[research/spine_potential/paid_excursion/primitive_rank/certificates|certificate tests]]
prove the endpoint price for any repeated primitive block at least twice.
They also refute specified global one-edge valuation and digit potentials.
A computable native 2-adic control avoids the amount of repetition required
by that repair. It is not an ordinary positive source.

The live next attempt is to bound least positive endpoints of **arbitrary
ordered** primitive compositions, using their full carry and ordinary
positivity. Its first test enumerates every composition of the four
primitive words of length at most six through seven edges. Their minimum
endpoints are 2, 8, 20, 80, 103, 155 and 175, all satisfying the price.
This finite alphabet does not define the full a_N. The repeated-block
theorem pays one subset; nonrepeating compositions remain the exact gap.
An invariant with growing ordered history or a recursive arithmetic bound
on admitted least representatives falls outside the refuted local classes.
No such bound is proved here.

The [[research/spine_potential/paid_excursion/arithmetic/least_starts|least-start formulation]]
isolates the exact original admission and the necessary two-branch
positive-integer avoidance instance. The
[[research/spine_potential/paid_excursion/arithmetic/_index|arithmetic repairs]]
extend the certificate obstructions to summable rational banks and every
fixed-width additive binary reading, while keeping the uniform price open.
They also retain the exact cofactor-constant witness and the rank price's
conditional period-free cycle envelope.

The [[research/spine_potential/paid_excursion/primitive_rank/supplier_forms|clock-free supplier]]
is another sufficient form. Its bounded-coefficient consumer
[[theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion/_index|L9001]]
is proved without L6000; the step from there to L529 uses L6001, which rests
on L6000. The supplier's all-source upper price remains open. The rank price
L9005 implies it, by
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 (tier 0)]],
which bounds the coefficient, up to a constant factor, by a fixed power of
the source. Neither route needs an assertion that randomness,
equidistribution or any one representation is necessary for a proof.

## Integrality and native controls

Positive ordinary integer order makes D well founded. At the native negative
cycle -5 -> -7 -> -10 -> -5, the word 110 has multiplier 9/8 but returns
to its source; this order and the positive terminal-divisibility payment
fail. The map five has its own coefficient cap and first-passage weights.
No reflection or multiplier substitution is used silently. The actual
original in the consumer remains fixed, while finite positive realizers of
2-adic controls are explicitly moving originals.
