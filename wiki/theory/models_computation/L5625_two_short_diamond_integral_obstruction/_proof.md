---
name: theory/models_computation/L5625_two_short_diamond_integral_obstruction/_proof
desc: "Finite incidence reduction with unbounded integer intervals."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# theory/models_computation/L5625_two_short_diamond_integral_obstruction/_proof

***

A rank-k short diamond uses a core I of size k-2 and four cyclically
ordered outer columns a,b,c,d. Its relation is

    p_(Iac) p_(Ibd)=p_(Iab) p_(Icd)+p_(Iad) p_(Ibc).

For a literal step 3x+1=qy, choose any side for value 3, its opposite
for x, the other two for 1, and the diagonals for q and y in either
order. The next step uses that same y-coordinate as a side. Its
opposite side is 3, the remaining sides 1, and its diagonals are the
next label z and divisor r in either order.

After contracting the common residual core, the two distinct cores are
disjoint. The cases are k=3 or k=4, with zero, one or two new columns
outside the first diamond. Fix one old column at cyclic position zero;
enumerate every order preserving the order of the first four outer
columns. The two new columns are indistinguishable until attached, so
only their increasing name order is needed. Enumerate all side and
diagonal choices. The second core is every (k-2)-subset of the first
output coordinate disjoint from the first core; its other two outer
columns may be reused old columns or the specified new ones. Require
that the old output is a side in the new cyclic order. Inconsistent
prescribed values are discarded as direct contradictions. Identical
remaining prescribed-value systems are identified.

For each of the prefixes (x,y,q,z,r)=(7,11,2,17,2) and
(11,17,2,13,4), the counts of distinct compatible systems are:

| Rank | No new columns | One new column | Two new columns |
|---|---:|---:|---:|
| 3 | 0 | 48 | 320 |
| 4 | 48 | 640 | 1120 |

This gives 4352 systems over both prefixes. The zero entry has directly
conflicting prescriptions, not an empty geometric search.

For each system, initialize every unknown maximal minor with the
unbounded integer interval [1,infinity), and fixed minors with their
singleton intervals. Repeatedly apply every short Plucker relation
u v=a b+c d. Products and sums of positive interval endpoints give
valid bounds for its two sides. Divide upper bounds by positive lower
bounds with floor, and lower bounds by finite upper bounds with ceiling.
For example u<=floor((upper(ab)+upper(cd))/lower(v)), and
a<=floor((upper(uv)-lower(cd))/lower(b)). A disjoint pair of
left/right intervals or a variable lower bound above its upper bound
is an exact contradiction.

The evidence enumerator and interval checker refute every compatible
system. A system left without a contradiction raises an error; there
is no numerical solver, timeout verdict, coordinate ceiling, or
floating-point feasibility test. This certifies the stated finite
incidence reduction even though the candidate minors are unbounded.

This is not an exclusion of arbitrary surfaces, quivers, higher
exchange relations, or all literal prefixes. The positive integral
3-by-7 matrix retained with the evidence realizes 29->11->17 and
has all 35 maximal minors positive. It checks that the local model
itself is not inconsistent. The five columns

    (1,0,0), (0,1,0), (0,0,1), (1,-5,8), (1,-2,3)

have all ten maximal minors positive and realize the arithmetic
diamonds 3*5+1=2*8 and 3*8+1=5*5. Their middle label is even and
the first divisor is not the full 2-adic valuation. This prevents
extending the obstruction by silently dropping native odd valuations.

**Verification record.** The enumeration reduction and interval
inequalities are author-recorded. The complete finite computation is
re-runnable from the shared evidence entry point. No independent
review of its enumeration coverage is claimed.
