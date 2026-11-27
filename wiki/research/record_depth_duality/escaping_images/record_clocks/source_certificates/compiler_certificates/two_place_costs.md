---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/two_place_costs
desc: "Direct periodic approximants and centered repetitions retain their original height bill; no superlinear complexity conclusion follows."
tags: []
sources: []
created: 2026-10-28T20:20:39Z
updated: 2026-10-28T20:20:39Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/two_place_costs

***

Use p=243, q=128, s=q/p, R=115 and one fixed positive normalized
source g, whose 2-adic identity is

    g=-106/115-(1/243) sum epsilon_t s^t.

## The ordinary-integer restriction

Let K' be the 2-adic set of sums of binary digits in powers of s.
Its two defining similarities have disjoint first-digit cylinders and
2-adic contraction factor 2^(-7), so its Hausdorff dimension is 1/7.
This dimension statement supplies no exclusion of a prescribed integer.
The binary source exclusion is equivalent to K' containing no value
-243y/115 with y a positive integer congruent to106 modulo115.
Indeed y=115g+106 in the displayed identity. Conversely, a positive y
in that coset gives an integer g>=0; g=0 violates the first guard,
so any such coded source has g>0. Iterating the identity supplies every
integer guard at that same g. Every finite code has positive CRT
realizers, which does not settle this infinite diagonal intersection.

If every rational point of K' had eventually periodic coding, the
positive-source exclusion would follow from the fixed-numerator
periodic-code argument. This is a sufficient unproved premise, a
restriction of the rational 2-adic periodicity conjecture described in
[[../library/bernstein_lagarias_1996_conjugacy_map/_index|the Collatz
conjugacy-map source]]. No converse or unconditional periodicity
assertion is used here.

## Eventually periodic approximants

Suppose the code begins U V^w. Put u=|U|, v=|V|, let N be the number
of digits matching U V^infinity, and define

    A_UV(s)=(1-s^v) sum_(t<u) epsilon_t s^t
                    +s^u sum_(t<v) epsilon_(u+t) s^t,
    z_UV=A_UV(s)/(1-s^v).

Its 2-adic distance from z=sum epsilon_t s^t is at most q^(-N).
The eventually periodic g-source is

    g_UV=-106/115-z_UV/243.

It is negative as a real number, hence differs from the proposed positive
integer g. Clearing denominators in g-g_UV gives a nonzero integer
numerator, and therefore

    q^N <= C_g p^(u+v).                           (5.1)

The bounded geometric sums bound the real numerator. A denominator divides
a fixed constant times p^u(p^v-q^v) and is odd, so it consumes no q-adic
divisibility. This is the existing repetition price in another form.

In the direct Subspace-Theorem attempt use (s^v,1,A_UV(s)) at infinity,
2,3, the small linear form z(1-s^v)-A_UV(s) at 2, and coordinate
forms elsewhere. The product formula cancels the s^v factors. The
remaining unnormalized product is bounded by a constant times

    p^(u+v-1) q^(-N).                             (5.2)

The p^(u+v-1) is the possible 3-adic size of A_UV(s), not a unit.
It is attained for U all zero and V with only its last digit one.
Its real value stays bounded. Exponential saving from these data needs
N log q > (u+v) log p with a positive linear margin, or

    (w-1) > (log(p)/log(q)-1)(1+u/v).

The multiplier log(p)/log(q)-1=0.1321160719... is not zero.

Adamczewski--Bugeaud (2007), Sections 4 and 6, require distinct interfaces.
Theorem 1B concerns irrational algebraic numbers in actual Hensel digits;
neither interface is available here. Its integer/Pisot/Salem argument
cannot discard the extra 3-adic cost. Its non-Pisot remark likewise calls
for a weaker repetition condition depending on base height. No new
application of that theorem is established. Equation (5.2) alone supplies
no superlinear-complexity conclusion. This is a missing estimate, not an
impossibility theorem about all Subspace-Theorem applications.

## Equal ternary pasts and equal binary futures

If g_i,g_j share b-symbol pasts and m-symbol futures, i<j and i>=b,

    p^b q^m divides g_j-g_i,
    q^b(g_j-g_i)=p^b(g_(j-b)-g_(i-b)).             (5.3)

Thus q^(b+m) divides the earlier difference; no exact valuation is asserted. A centered context
found among P(b+m)+1 positions has j<=b+P(b+m). From g_j<=C r^j,

    q^(b+m)<=C r^P(b+m).

The resulting complexity slope is again log(q)/log(r). Real growth of
the center cancels the apparent extra past precision. This proves an
accounting identity; treating the two moduli as independent source bills
is false.

Exact tests cover 450 periodic approximants and 516 repeated centered
contexts, with the complete top-denominator fixtures. They retain native
sources and guards, and do not assert that one fixed source has infinitely
many such prefixes.

**Failure point:** an estimate improving (5.2) at the fixed integer, or a
new reason the real completion is algebraic, is unproved here. Even
superlinear complexity alone would leave positive-entropy codes available.

The [[../library/adamczewski_bugeaud_2007_digit_complexity/_index|digit-complexity
source]] is used here to identify the missing hypotheses, not as a
convergence theorem. The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|finite
checks]] reconstruct 450 approximants and 516 repeated contexts.
The nonzero difference uses distinct actual positive orbit values;
on a control cycle it may vanish and gives no contradiction.
