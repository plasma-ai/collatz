---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/carry_prices
desc: "Exact least-denominator witnesses and a complete smaller-source lifetime counterexample distinguish carry price from donor selection."
tags: []
sources: []
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T11:04:53Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/carry_prices

***

The [[theory/models_computation/L13110_complete_native_carry_intervals/_index|complete finite carry interval theorem]] proves

$$I_N=[a_N/(g_N+1),(a_N+1)/g_N],\qquad v\le r^N(G+1)$$

for its odd-denominator choice on a fixed native pair. The same theorem
gives exact near-shift horizon bounds; it does not supply the smaller pair.
All results here have author standing.

G=434769975929407, native lifetime 23;
    A=4281226692487, native lifetime 22.

Every native digit, carry, nested interval and Farey certificate is checked.
The exact minimum denominator is 18036464 through N=9, rises to
88617495 at N=10, 106653959 at N=12, 124690423 at N=15,
142726887 at N=17, and 160763351 at N=19 through N=22. At N=22
the minimizing ratio is 1583054/160763351. The separate odd choices
(OC) and their original-source bounds are also checked at every horizon.
The Stern--Brocot search is independently compared with every smaller
denominator on a small exact rational interval panel. These are finite
comparisons; A is not replaced as the horizon changes.

### The missing selector and its failed finite shortcut

On a hypothetical least positive eternal G, a supplier would have to
produce, for arbitrarily large N, an A_N in the finite set {1,...,G-1}
with N native steps. Some fixed A would then survive every finite horizon,
and hence be an eternal smaller source. The complete interval and odd-denominator construction supply
all rational prices and guards *after* that selection. They do not prove
the smaller survivor exists. Limits of the ratios can be irrational;
neither a fixed denominator nor a fixed rational comparison is forced.

The proposed finite shortcut "every source with N native steps has a
smaller source with N native steps" is FALSE. The complete residue tree
in evidence/util/selector.py proves

    lifetime(891711488)=18,
    max_{0<A<891711488} lifetime(A)=14.

The only smaller source surviving 14 steps is 5545023. The tree retains
residue zero with its least positive lift at every level. It terminates
completely after level 14, so this is not a finite search for a failed
candidate. The same example refutes fixed losses zero, one, two and three
for a universal finite-prefix selector. It does not refute a larger or
source-dependent finite loss under additional hypotheses, and does not
refute a selector confined to eternal originals.

Thus this repair pays the entire rational-carry denominator problem for
a finite fixed pair and leaves one exact input open: a smaller ordinary
survivor at unbounded horizons of the same original. That input remains
E9-equivalent when required of every least eternal original. No K claim
or impossibility theorem about source-qualified comparisons follows.

The near-shift evidence checks 19 qualified comparisons including all four
sign/equality cases. Examples (G,A,s,N,k,theta) are
(56,55,1,1,0,7/8), (63,56,0,2,1,71/81),
(63,56,0,2,1,9/10) and (71,64,0,2,1,9/10).
Neither a real limit of the ratios nor a succession of different positive
CRT lifts supplies an ordinary infinite donor.

The same complete tree, including the least positive zero representative
at every level, checks all G<=2^54. Its maximum lifetime is 27, first
attained at 7117523306622919. The maximum of L(G)-(1/2)log2 G is attained
at G=891711488 with L=18; the checker compares the exact quantities
4^L/G instead of floating logarithms. These are bounded facts, not an
all-source lifetime estimate.
