---
name: research/models_computation/weak_proper_interpretations/transfer_barriers/counting_failures
desc: "Polynomial state counts survive, but generic weights, planting mass and final-parity separation need stronger hypotheses."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# research/models_computation/weak_proper_interpretations/transfer_barriers/counting_failures

***

## 1. Polynomial state count and its boundary

Let Omega be the finite set of real weights, d the dimension, and start from
one finite vector p(1). Each output coordinate after L digits is one initial
coordinate plus a sum of at most L weights, or such a sum starting from a
zero floor. This follows by induction: min and max select one of their
arguments, and a floor either selects its argument or zero.

Thus at most (d+1)(L+1)^|Omega| values occur in each coordinate, and at most
[(d+1)(L+1)^|Omega|]^d vectors occur. Negative, irrational, and algebraic
weights do not invalidate this count. Arctic -infinity adds one possible
coordinate value. The proof is about additive selection maps, not arbitrary
linear maps with real entries.

**Natural-matrix qualification.** A block-sum spectral radius at most 2 does
not give a polynomial count for all words. Here is an exact four-dimensional
example. Let

    A0 = [[2,0],[0,1]],  A1 = [[2,1],[0,1]],
    F(x,y) = (A0*y,x),   T(x,y) = (A1*y,0),
    initial = ((0,1),(0,0)).

The word (0 b_1)...(0 b_r) gives state ((h,1),(0,0)), where h has binary
digits b_1...b_r. There are 2^r distinct states at length 2r. Nevertheless
(F+T)^2 is block diagonal with A0+A1 on both blocks; its eigenvalues on
each block are 4 and 2, so rho(F+T)=2. This is a counterexample to the
spectral inference alone, not to L5335 or to a full weak interpretation.

A polynomial bound for most integer states from a polynomial mean is a
different statement. It leaves exceptional words and gives no recurrence
of a transfer closure within the typical set. Extending the closure
argument through that exceptional set remains open. A uniform maximum
over words cannot be replaced by a block-sum spectral statement.


## 2. Generic partitions can be incomparable

One parameter draw per support does not settle all state partitions. Even a scalar fixed support has incomparable generic chambers.
Start at 0 and put

    G0(x)=max(0,x+1),  G1(x)=max(0,x+b).

For b=sqrt(2), p(5)=p(6)=1+sqrt(2), while p(7)=2sqrt(2).
For b=-sqrt(2), p(5)=p(7)=0, while p(6)=1. Both weight sets are rationally
independent. Neither equivalence relation refines the other.

The repair is chamber-specific: for finitely many input words, fix all
selected max/min/floor branches and then remove accidental equalities of
distinct affine forms. This yields a finite-word partition on that chamber.
It gives no globally finest parameter choice and no uniform conclusion over
unbounded word lengths.

## 3. Recurrent planting and offset complexity remain open

The counter state count and right congruence alone do not prove that an
arbitrary large class contains a growth-producing partner which lands in
another class with the same property. L5989 proves that recurrence for
its explicit reset and statistic classes. No such recurrence is proved for arbitrary supports
and real weights.

The proposed reduction from avoidance to computing all Collatz offsets is
also unproved. At one cut, a large rectangle can avoid a graph of a function
without computing the function: for equality, take disjoint half-sets on
the two sides. Avoiding at all relevant depths is a stronger condition;
no reduction from it to an offset-computing automaton is supplied here.

There are two precise faults in the suggested counting proof.

* The Cauchy--Schwarz estimate needs a distribution on the planted target,
  not just at most P states. Partition 256 high parts into a singleton and
  its complement. If all planted targets lie in the singleton, the partner
  mass is 1/256, not at least 1/2. A uniform or quantitatively controlled
  target distribution would repair this particular inference; it is not
  established for the actual counter fibres.
* First parity divergence does not imply final parity divergence. For
  s=16,i=11,r=5, high parts 87 and 183 have identical
  functions z -> T^16(32*h+z) mod 2 for every 0<=z<32. Their difference
  has valuation 5, so the first differing parity is at time r+5=10,
  independently of z. The final parities nevertheless agree for every z.
  The exact 32-value signature is retained. The proposed instruction to
  place that first divergence at time s by choosing z is false.

This does not refute an asymptotic exponential Myhill--Nerode lower bound;
that theorem remains open. A finite depth enumeration establishes only
the depths it enumerates. Even a correct lower bound would still need a
reduction from avoidance to computation and the recurrent-class bridge.

**Consequence.** Counting collisions is too weak for the required repeated
transfer. The deterministic reset and statistic pumps succeed because they
prove the same symbolic equality at every larger b. The credible repair is
to seek such identities, or explicit parameter chambers forcing them, in
the live sparse system. There is no basis here for asserting the universal
transfer barrier or abandoning all finite interpretation classes.


## 4. Fibre-conditioned excursions and tilted mass

A size-only excursion proposal using phrases such as "about K+log2|class|" needs uniform
constants, a time horizon, and precise quantifiers. No asymptotic theorem at
that scope is proved or refuted here. The arbitrary-set independence
shortcut is false, and its prescribed adversarial first test is adverse.

For fixed suffix length 4, define A to consist of the K-bit prefixes h for
which EVERY extension 16h+u, 0<=u<16, has full orbit maximum below the
stated threshold. The finite computation follows all starts to 1 or 2,
checks integer overflow bounds, and constructs this single set A for all
16 suffixes simultaneously.

| K | total prefixes | retained in A | forbidden threshold |
|---|---|---|---|
| 12 | 2048 | 1883 | 2^22 |
| 14 | 8192 | 7755 | 2^25 |
| 16 | 32768 | 31838 | 2^28 |

For the last row log2|A| lies between 14 and 15, but no orbit from an
extension of A reaches 2^28. This is an exact finite
counterexample to a size-only finite estimate at that margin. It is not an
asymptotic counterexample and does not show that A is a fibre of a fixed
counter automaton.

There is an asymptotic obstruction to the proposed use of tilted mass on
arbitrary large sets. Let o_m(u) count odd steps in the first m iterates,
and put

    A_m={u<2^m: |o_m(u)-m/2|<=m^(2/3)}.

The parity-vector bijection makes o_m binomial (m,1/2) under uniform u, so
|A_m|/2^m tends to 1. Under mu_p(u)=p^o(1-p)^(m-o), the same variable is
binomial (m,p). For p != 1/2, mu_p(A_m) tends to zero. Both limits follow
already from the respective variances and Chebyshev's inequality. The exact tests at p=3/4 and m=512,4096 both give uniform mass greater
than 999/1000 and tilted mass less than 1/10^8.

Thus even an eventual Fourier-decay theorem would not by itself transfer
large uniform cardinality to useful tilted mass on arbitrary fibres. A finite-depth FFT observation is not a proved exponential rate. Required inputs remain: an arithmetic description of
the actual fibres, correlation estimates for their excursion events, and
recurrence after a growth step. Low-residue conditioning alone does not
provide these inputs.

**Consequence.** Increasing an FFT depth would not repair this missing
conditioning theorem. The deterministic pumps are the stronger present
test. The statistical route remains conditional, not a universal barrier.


## 5. Evidence and scope

The [exact evidence](evidence/_index.md) recomputes the displayed witnesses,
the three bounded adversarial sets, the exact binomial inequalities, and
6120 affine-lift instances for the three maps 3x+1, 3x-1, 5x+1. The
bounded calculations do not prove or refute a universal asymptotic
excursion or offset-complexity statement. All deductions and counterexamples
on this page remain author-recorded.
