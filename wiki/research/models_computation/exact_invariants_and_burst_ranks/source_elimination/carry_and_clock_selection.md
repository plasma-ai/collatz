---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_and_clock_selection
title: "Carry comparisons and ordinary clock selection"
desc: "Exact crossing and exponent-return consumers, native guarded constructions and complete restricted clock failures leave selection on one ordinary source and arbitrary-original coverage open."
tags: []
sources: []
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T06:36:59Z
---

# Carry comparisons and ordinary clock selection

***

The target is convergence of every positive ordinary integer, using a
literal common future with a cheaper canonical entrance. The constructions
below preserve both original clocks and the complete numerical defect.
They supply conditional consumers and guarded families. They do not select
a donor for each prescribed original.

## The complete consumer and the gaps

A canonical rank R is positive, even and 3-free, with head R-1. For odd
n, write n+1=2^i 3^v u with gcd(u,6)=1. The canonical head
2^(i+v)u-1 reaches n in v literal odd steps. Strip initial even steps
of an arbitrary positive input. Strong induction on canonical ranks then
proves convergence if every R>2 has a canonical Q<R and finite s,t with
T^s(R-1)=T^t(Q-1). Conversely convergence supplies Q=2. Thus this
unrestricted merger supplier is equivalent to the conjecture.

The full equation for two actual prefixes is

    2^s x=3^a(R-1)+beta,  2^t y=3^b(Q-1)+delta,
    2^t 3^a(R-1)-2^s 3^b(Q-1)+2^t beta-2^s delta=0.

The homogeneous and constant terms may both be nonzero. Shifted inverse
letters E(H)=2H-1 and O(H)=2H/3 encode a native donor only with full
divisibility, positive endpoint and original price. A denominator divisible
by 3 cannot be removed by later letters, so final integrality forces all
earlier O divisions. These local facts do not select a successful word.

The current proof sketch has the following standing:

1. Canonical representation and the strong-induction consumer are proved.
2. The full defect and native inverse decoding are exact.
3. The packet and several guarded payers are retained in the
   [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_conditioned_completion|source-conditioned completion account]].
4. Carry-aware real crossing and conditional exponent-return completion
   are proved below. Bounded lower odd-count excess and a sufficiently
   small relative odd-count rate characterize convergence. Their
   occurrence on each original is **open**.
5. Joint guards have ordinary priced members, but a source-dependent
   affordable representative is **open**.
6. A bridge from arbitrary canonical originals to this packet or another
   covered class is **open**. An unconditional bridge to a positive
   3^A-10 cut is false already at R=4: its head 3 has maximum iterate 8,
   while the smallest positive such cut is 17.

All new claims here have author standing only. The retained large
parameters with existing payers remain paid calibrations; a failed suffix
language does not make their originals unpaid.

## Real crossing with the additive carry included

[[theory/models_computation/source_elimination/L12453_carry_aware_crossing/_index|L12453 gives an exact crossing consumer]]:
for a positive ordinary source cut x0, integer K>=2 and actual odd count
o_t, the inequality

    2^t K^(o_t+1)>x0(3K+1)^o_t

forces a value below K by time t. The proof bounds the actual odd
multiplier by (3+1/K)/2 under the contrary assumption that every value
stays above K. It does not bound the final endpoint after an earlier
crossing. For a canonical original take K=R-1 and normalize an odd value
below K to obtain a strictly cheaper canonical donor.

The homogeneous packet threshold

    t-o_t log2(3)>B(N),
    B(N)=(2 log2(3)/3-1)N+25 log2(3)-35

is sufficient with 1<=t<=R-1, including t=N. Without that cap one must
keep the carry-aware inequality. The purported endpoint estimate that
divides the affine constant by the clock denominator twice is false:
719 has x_25=35, o_25=13 and affine constant 28086883, with
35*2^25>3^19. This defeats that estimate, not packet payment.

The 5x+1 cycles through 13 and 17 have multiplier 125/128, so an
unrestricted homogeneous drift condition can fire on nonterminating
cycles. The carry-aware control does not force them below their minima.

## Removing the finite carry restriction at a return

[[theory/models_computation/source_elimination/L12454_global_carry_return/_index|L12454 supplies a global affine comparison]]
for the fixed physical relation Y=3^d X-C, with d transported by
the actual source-minus-donor odd count rather than reanchored. For
integer d>=D>=1,

    K_D(d,C)=[3^(D-d)(C-1)+2^(D-d)]/(3^D-1)

dominates every native affine update that stays above D. At a return to
the initial floor D this gives

    Y_t-X_t <= (3^(o_X(t))/2^t)(Y_0-X_0).

If the cheaper donor X converges and actual returns to this floor occur
arbitrarily late, integrality forces Y_t<=X_t<=2 at a late return.
This permits unbounded carries and unbounded excursions between returns.
It removes a hypothesis of the comparison, but supplies no recurrence
theorem. The finite-region theorem of
[[theory/models_computation/source_elimination/L12443_negative_carry_completion/_index|L12443 instead controls both the graph and an explicit completion clock]];
its clock cannot be kept after removing confinement.

At the packet's forced four-letter cut, the physical tracks are
X=(9*3^A-1)/16 and Y=9X-46, with complete clocks A+5 and N+40.
The donor Q0=2^(A+1)<R remains fixed. The 1600-letter exact prefix at
j_star stays above floor 2, reaches exponent 51, and returns to 2 only
at clocks 1 and 3. The early carry 109 escapes the old finite box but
does not invalidate the new comparison. This finite observation supplies
neither infinitely many returns nor their eventual failure.

An ordinary original-price test rules out a premature clock conclusion.
For H=6m+1>=7, set x=2^H, R=8(x-5)/3 and Q=2(x+1)/3. Both ranks
are canonical and Q<R. Their literal OOO and O prefixes reach 9x-46
and x. The donor then reaches 1 after H even steps, but the source
remains above R-1 throughout. Its carry stays at most 136 while its
exponent is (7/11)H+O(1), because the carry follows the complete
3x-1 cycle through 17. Each member is a fixed ordinary pair; the family
proves unbounded finite delay, not one infinite nonterminating orbit.
Source-dependent recurrence or an escape argument is the missing input.

## Exact excess criteria and the escaping branch

[[theory/models_computation/source_elimination/L12457_ordinary_odd_excess/_index|L12457 characterizes convergence by ordinary odd-count excess]].
For a fixed positive source y, let o_y(t) count its first t odd letters.
Then y reaches 1 if and only if liminf(o_y(t)-t/2)<+infinity. The proof
uses T^t(y)<=y*4^(o_y(t)-t/2), repetition in a finite set of ordinary
integers, and the exact cycle product. With a convergent donor x and
d_t=d0+o_y(t)-o_x(t), this is equivalent to liminf d_t<+infinity.

Repeated returns to the initial floor are sufficient under the return
consumer's hypotheses, but are not necessary for convergence. At
R328/Q86 the literal prefixes give Y=1106=9*128-46 and X=128. The
source and donor reach 1 at full clocks 91 and 8. The relative count
returns to its initial level 2 only at post-cut clocks 0 and 1, and
eventually alternates between 10 and 11. An eventual attained floor or
the broader excess criterion must be distinguished from the original floor.

If y never reaches 1, every state is at least 3. The odd multiplier is
then at most 5/3, giving

    3^(o_y(t)+1)*2^t <= y*10^o_y(t).

For a convergent fixed donor this implies d_t>=eta*t-C for some
constant C, where eta=log(2)/log(10/3)-1/2>0. Thus a source-dependent
estimate liminf d_t/t<eta would suffice; nonconvergence cannot produce
merely sublinear relative escape. Under donor convergence that rate
predicate is also equivalent to source convergence, not a weaker
keystone. No estimate of this kind is supplied for every packet original.

The donor Q0<R makes its convergence available within canonical induction.
For this application the source at clock N+40 is Y, so convergence of Y
is convergence of the original R-1. Equivalence identifies the unresolved
mathematics but does not itself refute an attempt to prove the criterion
using additional source structure. The original-price H-family rules
out a premature uniform clock, not every such argument.

## Numerical roots, canonical returns and joint guards

The ordinary merger T^2(319)=T^10(111)=719 retains a nonzero homogeneous
defect canceled by its constant. Solving its suffix equation gives
Q=4(64*3^(A-6)-1) and a literal eight-letter merger for every A>=7,
but the packet's original price fails. Arbitrary repetitions of the
inverse OOE cycle followed by full odd normalization have best canonical
endpoint

    Qstar=64(2^N-1)/81>R.

This is exactly four inverse O letters at the old low cut. Halving Qstar
is priced, but reaches the orbit of 2^(N-1)-1; the source-to-that-orbit
merger remains open.

[[theory/models_computation/source_elimination/L12455_canonical_return_guard/_index|L12455 proves an inhabited ordinary guard after this return]]:
r0=774840977 and q0=1549681954 admit a unique parameter class modulo
3^1549681934. Every ordinary member has a positive canonical Q<R and
full clocks 34 and 2324522935+v after complete final normalization.
The proof uses the exact 20-trit similarity of Qstar(j), not a
materialized billion-trit sample. Short guard prefixes alone do not pay.

The same account gives complete restricted failures. A one-wait suffix
E^r O^q at Qstar needs r<q<N; monotone least-root lifts close every
remaining clock at depths 25,28,189,189,756 on the five declared sources.
At the unchanged large source, u=4 with either s=1 or s=r in
E^r O^u E^s O^v fails every original-priced clock, with total-clock
cutoffs at q=189 and q=190. These are exact full-divisor closures,
not a finite word-depth census.

The joint exponent contraction of
[[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/_index|L12446]]
does not order ordinary least representatives. With u=4 and w=2^r,
the two fixed-point choices above have limiting equations
32Xw-49=0 and 16Xw^2-65w+81=0, X=2^(N+2)-5. Neither has a
nonnegative ordinary exponent solution. Finite lifts must therefore
be evaluated for their own admission and price. Fixing either relation
between the waits does not exclude free r,s, another u or a changed
actual source prefix. The positive deep guard and
[[theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/_index|L12447's positive thin envelope]]
preclude treating a small guard measure as a nonexistence theorem.

## Rational exceptional clocks and ordinary scope

[[theory/models_computation/source_elimination/L12456_independent_cycle_lap_obstruction/_index|L12456 excludes arbitrary independent cycle laps after two rational numerical hits]].
The source companion z=425/49 meets its k=-4,h=10 donor at clocks
2 and 15; z=5265/601 meets its k=-7,h=10 donor at clocks 0 and 9.
The complete defect after independent laps stays a nonzero multiple of
z-z_a. Its only root is the same nonordinary rational point. The
prescribed k=-12,h=10 donors instead enter disjoint cycles at those
points. Different entrances or parity branches are not classified.

The real separator of
[[theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/_index|the Cantor source language]]
also excludes an affine identity with any fixed positive centered donor
lambda*z-1: at its positive real companion this donor stays above -1
under both affine letters, while the source stays below -1. This does
not exclude a nonidentity numerical equation at an ordinary z. No
positive ordinary exponential is placed in the Cantor exception set.

## Component minima and finite head covers

The union of inverse trees of all forward iterates of R-1 is its
common-future component. A member m<R-1 supplies a cheaper canonical
head: take its odd part u, then normalize u+1 to a canonical rank at
most u+1<=m+1<R. Conversely, a cheaper canonical donor is a smaller
component member. Thus the universal merger supplier is equivalent to
every component having minimum 1, and to convergence.

A component minimum m has every forward iterate at least m and every
ancestor of every such iterate at least m. These are useful constraints,
but no strict separation of them on positive ordinary 3x+1 inputs is
established here. A witness satisfying the forward condition but failing
the ancestor condition would have m>1 and never reach 1; it would itself
be a counterexample to the conjecture.

For the explicit initial word (OOE)^10 EOOO, no finite bank of complete
incoming words across its source clocks 0 through 34 pays every ordinary
packet parameter. Indeed, set H_c=T^c(R-1)+1. For any c<=34, first
invert the fixed remaining source suffix from H_34=H0 to H_c, then
apply the proposed incoming word there. This is a native word at H0
with exactly the same endpoint and original price. Both clocks increase
by 34-c, preserving the merger. A finite bank across these cuts becomes
a finite bank at H0.

[[theory/models_computation/source_elimination/L12438_conditioned_packet_measure/_index|L12438 excludes every such finite low-cut bank]].
The union of slope<1 admission cylinders has measure at most

    M0=513863131552140610994774192658288469 /
       2008387814976000000000000000000000000 < 0.256.

For finitely many words its complement contains an entire ternary
parameter class and arbitrarily large ordinary members. A remaining
slope>1 word has endpoint lambda*R plus a fixed constant and eventually
fails price on that class. The unique slope=1 word returns R. This
proves noncoverage with the full original price, not merely a residue
failure. It excludes a finite cover modulo 3^B certified by finitely
many fixed complete head words. A row using an unbounded word depending
on the parameter has a separate acquisition obligation; a finite table
does not certify it. The obstruction does not name any specified
ordinary parameter as unpaid, or exclude unbounded guards or later cuts.

The formal inverse-tree expression

    m(theta)=2^theta+(1/3)*(2/3)^theta

satisfies m(-1)=m(-2)=1. This is not a deterministic ancestor count
for one input. The physical inverse tree of 3 has only 3*2^k: odd
inversion is forbidden at every node. At H0, moreover, the first 24
trits are fixed, so unconditional O admission frequency 1/3 cannot be
used before conditioning on those digits.

[[theory/models_computation/source_elimination/L12437_inverse_price_measure/_index|L12437 gives the valid stopped squared-weight bound]]:
for Haar input, the expected child weight of lambda^-2 is preserved by
1/4+(1/3)*(9/4)=1. Stopping at the first slope below 1/K bounds the
union measure by K^-2. It gives no lower bound selecting a donor and
does not count distinct ancestors of a prescribed original. L12438
applies it after the actual forced-trit frontier.

Nor is the sum of (R/T^s(R-1))^2 over all source clocks necessarily
bounded. At R4, the head trajectory is 3,5,8,4,2,1,2,1,...; the sum
gains 20 on each two-cycle. A geometric estimate on the explicitly
rising packet segment therefore gives no bound on unrestricted later
meetings or on the full infinite shadow tail. Such a bound needs its
own stopping condition and exact scope.

## Probability and the precise remaining supplier

For A0=121033243190 and w=3^(4*3^22), the binary valuation identity
v2(w^m-1)=4+v2(m) makes j -> 3^A0 w^j a similarity onto 9+16 Z_2.
For a fixed horizon N, a Haar input z in that cylinder has four forced
O letters, then N-4 fair parity letters. Thus o_N=4+Binomial(N-4,1/2).
This is a fixed-horizon proxy; a Haar j has no ordinary real height N(j).
It is not a probability assertion about the one power prescribed by
the original integer.

If m_N is the ceiling of (N-B(N))/log2(3), the homogeneous test's
failure probability at that fixed horizon is the binomial upper tail
from m_N-4. The corresponding odd-fraction threshold at t=alpha*N
has limit [1-(2 log2(3)/3-1)/alpha]/log2(3); changing the clock
changes the threshold. The arithmetic pointwise inference is still
missing. Deep binary cylinders contain infinitely many ordinary
parameters, and a small open 3-adic set may contain every ordinary
integer. Neither sparsity nor apparently fair finite digits proves
that every arithmetic counting approach must fail.

An actually priced affine identity or the exact crossing test suffices
to pay a source. Their union is not proved to characterize every paid
source without convergence of its cheaper donor. Under the induction
premise that donor converges, real crossing eventually follows. Even a
universal packet statement would leave the arbitrary-original bridge.

The next numerical construction needs actual returns or a source-specific
upper rate that beats the positive linear escape bound. Its first tests
are the unchanged packet prefix and the fully priced escape family above;
neither supplies that upper rate. A later actual merger is also possible:
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 pays the unchanged source beyond the low-cut bank]],
with canonical Q=2^(A+63)<R and complete clocks N+1201 and A+1228.
Its guarded family does not select a successful cut for every original. The
joint-guard alternative needs a source-dependent ordinary height bound
as both guards vary, not another fixed relation between waits. Both
interfaces remain open. Their missing input is ordinary selection on
one fixed original, with positivity, full divisors, original price and
both finite clocks retained throughout.
