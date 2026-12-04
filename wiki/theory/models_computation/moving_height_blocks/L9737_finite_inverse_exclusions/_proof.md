---
name: theory/models_computation/moving_height_blocks/L9737_finite_inverse_exclusions/_proof
desc: |
  Complete finite inverse-fibre bounds, original-clock pruning, and the reduction of the stated exclusions to exact enumeration.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/moving_height_blocks/L9737_finite_inverse_exclusions/_proof

***

**Verification record.** Author-recorded finite computational proof,
consuming L9733. The checker recomputes the finite searches from the listed
source integers; there is no imported large-range convergence premise.

## Complete fibre enumeration

Fix an odd z>1 and a source cutoff U. Put H=floor(log2 U). For any
odd 1<u<=U with B(u)=z, L9733 gives

\[
1\le t\le H+1,\qquad 3^t\ge z+2,\qquad
2^A\le\frac{32\,3^t U}{27z}.                              \tag{1}
\]

The integer bit length of the floor of the last rational bound yields an
exact finite A maximum. Enumerate each native inverse edge
p=(2^a n-1)/3, with a>=1 and p>1 an odd integer. For n not divisible
by 3, the permitted a form one parity class; for n divisible by 3 there
are none. If a_last is the first reverse valuation, retain a complete
candidate exactly when

\[
A-a_{last}\le\lfloor\log_2 u\rfloor<A.                    \tag{2}
\]

The original forward preterminal valuations are increasing, so (2)
suffices for the first-crossing clock. Positive inverse edges are exactly
native, and a source that reaches 1 early cannot end at z>1.
Every retained word is replayed forward as a separate implementation check.

At a partial reverse node n, after j edges and A_used bits, let r=t-j.
The original preterminal clock implies

\[
A_{used}+r-a_{last}\le H,\qquad
n>3^r2^{A_{used}-a_{last}}.                                \tag{3}
\]

For the second bound, if r>0 use
2^A_rest n=3^r u+C_rest with positive carry and
u>=2^(A_total-a_last). For r=0 the required strict inequality follows
from odd u>1 and u>=2^(A-a_last). Finally, every inverse step satisfies
p+1>=2(n+1)/3, so

\[
2^r(n+1)\le3^r(U+1)                                      \tag{4}
\]

is necessary. Pruning only violations of (1)-(4) preserves completeness.
The inverse routine raises if its node ceiling is reached. All searches
required here complete below the retained ceiling.

For native controls dn+c, use d^t-2, the positive carry allowance
1+(d+2)/(3d^2) or negative allowance 1, and inverse edges
(2^a n-c)/d. The analogue of (4) is
2^r((d-2)n+c)<=d^r((d-2)U+c). The positive-carry bound in (3) is
not imposed on c=-1. Direct forward enumeration of every odd source
below 256 agrees with these inverse fibres for all three native maps.

## Exclusion reductions and results

The five searches at U=z for z in Z return empty fibres. Their node
counts, in the order stated on the card, are
22,41736,42838,33217,51915. The first source is divisible by 3 and
has no odd predecessor at all.

For each z in F compute U=min(z,B(z),...,B^15(z)). Any D16
counterexample u with B(u)=z must satisfy u<=U, since precisely those
sixteen tail members would be its first sixteen boundaries. Hence the
empty fibre at cutoff U excludes all such original sources, without
resetting their threshold to z. Of the 2,902 states in F, 1,010 have
U=1, 1,819 fail the endpoint cap in (1), and the remaining 73 fibre
searches return empty using 275,700 nodes. This says nothing about a
counterexample merging into F only at a later boundary.

For the two-block statement, any u<=U=2^44-1 has
B(u)<=V=3^44-2. Enumerate all v<=V with B(v)=z, then all native
preimages u<=min(U,v) of each v. This is complete for the required
condition v>=u. The outer and inner results are:

| z | Outer nodes | Intermediate v | Total inner nodes | Inner sources |
| --- | --- | --- | --- | --- |
| 739683900832185455 | 2738393 | 39 | 121 | 0 |
| 986245201109580607 | 2458359 | 58 | 127 | 0 |
| 1479367801664370911 | 1487295 | 11 | 30 | 0 |
| 1972490402219161213 | 1992607 | 15 | 71 | 0 |

All arithmetic, exact bounds, inputs, and enumeration code are retained.
The actual data coverage, not a cached summary or a finite pattern extended
beyond its range, establishes this finite statement.
