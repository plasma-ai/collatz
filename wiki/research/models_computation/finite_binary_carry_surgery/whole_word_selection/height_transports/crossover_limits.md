---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/crossover_limits
title: "What exact source-row cancellation does and does not transfer"
desc: "Balanced crossover carries the literal source divisor but leaves a quotient cofactor; shared primes, primitive-period rigidity and conditional single-block bounds limit the route."
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# What exact source-row cancellation does and does not transfer

Let Q=2^p, A=3^k, D=Q-A for a native offset-s source. A binary row of
type (p,k) has numerator S(w)=sum_j 3^(k-1-j)2^t_j. View rows as paths
in the layered graph (time,prefix odd count). Exchanging tails at a
meeting of two rows preserves the multiset of layered edges. Each odd
edge has its fixed numerator weight, so the sum of row numerators is
preserved. Pairwise meetings suffice; common meetings of every row
are not required.

## Full divisor and the remaining quotient

For q reassembled rows u_j, concatenation gives

    N=sum_(j=0..q-1) A^(q-1-j) Q^j S(u_j),
    Sigma_q=(Q^q-A^q)/D.

Modulo D all weights agree, so D divides sN. The remaining native test
is exactly Sigma_q dividing the **integer quotient** sN/D.
Since Sigma_q=qA^(q-1) modulo D,

    gcd(D,Sigma_q)=gcd(D,q).

Separate divisibility by D and Sigma_q is insufficient when they share
primes. For source row 11100, D=5, q=5 and s=Sigma_5=3841105,
take four rows 11100 and one rotation 11001. Their concatenated
numerator is 85563907. Both D and Sigma_5 divide sN, but the fixed
input is 85563907/5, not an integer. The exact quotient test rejects it.

For q=2 the two moduli are coprime. Thus the familiar pair condition
Sigma_2/gcd(Sigma_2,s) dividing S(u)-S(v) is correct. It supplies no
existence theorem for a cap-valid output.

## Interval telescoping and a same-word block bound

For two source rotations Arow,Brow, let P(z) be their common prefix
odd count at a balanced cut and let Delta_z be their source-label
difference there. Set Phi(z)=2^z 3^(k-P(z)) Delta_z. If x is the
whole-word numerator lost by replacing one balanced interval of Arow
by Brow's interval, substitution of the two endpoint recurrences gives

    s x=Phi(end)-Phi(start).

Consequently two balanced switch points with equal Phi modulo D are
exactly a single contiguous replacement test for one output word of
type (p,k). This is not a new source of cofactor cancellation.

At unit offset, a nonzero replacement block of length ell requires
D dividing B_A-B_B and 0<|B_A-B_B|<3^ell. A strict smaller native
output also shares this block with a source rotation, forcing
ell<log_2 M by ordinary parity spacing. With the qualified size
estimate D>3^k/(540k^14), M<540k^14 2^(p-k) from
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]],
and X>=5, the two necessary bounds contradict one another for k>=728.
Indeed p<k(log 3+1/15)/log 2, and the contradiction is

    [2-(log 3+1/15)/log 2] k
      > (1/log 2+1/log 3) log(540k^14).

The retained rational log enclosure proves this at 728 and proves its
derivative positive thereafter. This bound applies to the single-word,
single-block replacement, not all period-doubled crossovers. It inherits
L9583's explicit qualification on L328; no new verification of that
external input is asserted.

## An all-windings primitive-period obstruction

Suppose q source rotations are reassembled by these tail exchanges and
their q output rows are concatenated. If the resulting native cycle
has primitive period P dividing p, every length-p output row is the
same word. At each time column the output bits are therefore all
identical. Tail exchanges preserve the column's number of odd edges,
so every original source row must have that same bit. Every input row
equals the output row, whose unique fixed point is the source cycle.
Strict maximum descent is impossible.

At offset 13, source 131 has type (24,15) and maximum 2786. The
complete smaller compatible target list consists of seven cycles of
type (8,5). This rules out reaching any of them by the edge-preserving
construction at any number of rows. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/certificates|signed height certificate]]
does reach the cycle through 319 because it does not preserve this
multiset of row edges.

## Scope of two tempting classifications

Cyclic affine intertwiners with nonzero slopes force equality of total
source and output types: compare their multipliers around the cycle,
then use unique factorization of powers of 2 and 3. This is a theorem
under the affine-intertwining hypothesis. It does not classify all
arithmetic congruence transfers, such as the full-modulus height repair.

Likewise, the union of unrestricted paid-prefix seeds is every integer
below the source maximum: write a nonzero difference as 2^h times an
odd integer. This explains why unrestricted seed existence restates the
smaller-cycle consumer. It does not refute a special highest-bit seed
rule coupled to full unit-source closure. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/bounded_quotients|bounded quotient analysis]]
retains its exact successes, failures and open continuation input.

Exact numerator cancellation remains useful, but neither a count of
available switches nor the finite failures imply universal cofactor
supply or its impossibility. The height construction replaces the
edge-preserving step rather than treating these observations as a
classification of every proof route.
