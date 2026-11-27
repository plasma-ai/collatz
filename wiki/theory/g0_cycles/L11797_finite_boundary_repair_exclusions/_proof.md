---
name: theory/g0_cycles/L11797_finite_boundary_repair_exclusions/_proof
desc: "Two complete matched sources exclude two-transfer repairs, long terminal repairs and alternative denominator-retaining counts."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11797_finite_boundary_repair_exclusions/_proof

***

The two exact padding lists are retained in
`wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/assets/words.json`
under the keys in the statement. The replay reconstructs every physical row,
the full forcing-q numerator cycle and its opposite matching. Their physical
minima lie respectively in(160,161) and(1024,1025); q has652 and1927 bits.
Both have distinct physical states, v43(D)=1 and v43((C+D)/258)=0.
These input checks keep the examples inside the stated missing-43 domain.

The construction and the all-tail criterion consume
[[theory/g0_cycles/L11796_forcing_seven_boundary/_index|L11796's boundary identity and exact tail bounds]].
All further assertions here are finite exact checks, with the complete
enumeration explained below and implemented in the
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/affine_repairs/evidence/_index|re-runnable evidence]].

## All changes from at most two transfers

For w=(f_0,...,f_(k-1)), set w_j=3^(k-1-j)2^S_j and
P_u=sum_(1<=j<=u)w_j, with P_0=0. Moving one exponent unit from a later
position v to u<v changes the numerator by P_v-P_u; moving it the other
way changes it by -(P_v-P_u)/2. The donor must remain positive.

After cancellation, every nonzero net exponent change from at most two
transfers has one of16 ordered patterns: (1,-1),(-1,1),(2,-2),(-2,2),
the three permutations each of(2,-1,-1) and(-2,1,1), and the six
permutations of(1,1,-1,-1). For ordered changed cuts u_i and increments
delta_i, let h_i=sum_(j<=i)delta_j. The exact numerator change is

    Delta C = sum_i (2^h_i-1)(P_(u_(i+1))-P_(u_i)).

Clearing its power-of-two denominator gives a linear congruence in two,
three or four selected prefix sums. The code keeps all eligible earlier
one-cut or ordered two-cut residues and tests every possible later cut or
pair. Retaining one witness per residue is complete because its positions
are all earlier than the queried cuts and its positivity has already been
checked. This includes overlapping transfers and shared endpoints. The
two sources require364963 and3154523 residue queries across all16 patterns;
none gives Delta C=6*2^(e-4) mod D. The zero net change fails since this
defect is coprime to D>1. Constructed positive cases for every pattern
check that the detection code can find repairs when they exist.

## All terminal words

The strict L11796 bound holds at r=116 for the first source, with
l=301,s=481, and at r=330 for the second, with l=894,s=1409. It holds
at every later cut in each case. The replay evaluates every cut with
integers. Thus any successful same-count repair must alter one of the
first116 or first330 exponents, respectively. The evidence also compares
the exact extremal formulas and terminal-seven uniqueness with all
positive compositions of lengths1..6 and sums max(l,4)..l+6.

## Changed counts and their limit

A literal unit target of reduced denominator q needs q|2^s-3^r.
The same condition is necessary for a chart integral at all primes of q
with slope a unit there, since it preserves the negative source valuations.
Every positive unit target of minimum at least five satisfies r<s<2r.
For every1<=r<2k the replay computes all powers of two and three modulo
the full exact q, retaining every equal-power pair in this interval.
The only pairs are the half counts stated above. No primality assumption
or factorization is used. At q=1 all count pairs survive; the evidence
checks this explicitly. Hence this result says nothing against the
hypothetical integer branch. Charts that cancel part of q, more than two
transfers, earlier extensive changes, and other closed constructions remain
outside the finite exclusions.

**Verification.** Complete finite author-recorded computation using exact
integers, the retained input words and L11796. No independent review or
infinite source classification is claimed.
