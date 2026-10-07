---
name: theory/g2_divergence/L542_bounded_depth_occupancy_split
desc: |
  L542 (the bounded-depth occupancy split): proves the exact
  (B+1)-bonacci mass identity sum_j F_B(j+1)2^{-j}=2^{B+3}-6 and
  kills depth one outright; the quoted cap of F_B(j+1) odd points
  per block B_j for a distinct-values orbit with v_2(x+1)<=B, its
  reciprocal-mass bound below 2^{B+3}-6, and the SAT thin/DRS
  split stay open here. Map: T / Syracuse odd points.
tags: []
sources: []
id: L542
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, and let x_0,x_1,... be its successive odd points.
  Put t(x)=v_2(x+1), and B_j=[2^j,2^{j+1}) for j>=0.  For B>=1
  define F_B(n) to be the number of binary words of length n with
  no run 1^{B+1}; equivalently F_B(0)=1, F_B(n)=2^n for
  1<=n<=B, and
  F_B(n)=sum_{r=1}^{B+1}F_B(n-r) for n>=B+1.  Thus F_B is the
  (B+1)-bonacci word count.  Then, for every B>=1,
  sum_{j>=0}F_B(j+1)2^{-j}=2^{B+3}-6 exactly; and (c) the depth
  ceiling B=1 admits no divergent orbit: no positive T-orbit with
  t(x_i)<=1 for every i diverges, since t(x)=1 implies x==1
  (mod 4) and the next odd point is strictly below x for x>1.
  OPEN (not proved in this tree): the bounded-depth occupancy
  theorem, quoted here at author-recorded standing, which asserts
  (a) for every positive T-orbit with pairwise distinct odd points
  and t(x_i)<=B for every i, the orbit occupies B_j in at most
  F_B(j+1) odd points, for every j>=0; (b) consequently its
  reciprocal odd-point mass satisfies sum_{i>=0}1/x_i < 2^{B+3}-6,
  the constant being the exact sum above; and (d) on the SAT branch
  of L566's superseded statement the remaining occupancy
  alternative is (B+1)-bonacci-thin occupation versus the recorded
  deep-run spray stratum DRS, whose price(DRS) gap remains open;
  the re-scoped L566 carries DRS only as the (SAT-DRS) obligation
  named inside its conditional SAT hypothesis.
  [map: T; odd points in Syracuse form; depth t=v_2(x+1); blocks
  B_j and distinct-values convention as above]
status: proved
tier: 0
depends_on:
  - L325
  - L329
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T20:23:09Z
---

# theory/g2_divergence/L542_bounded_depth_occupancy_split

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L542_bounded_depth_occupancy_split/evidence/_index|evidence/]]: Exact checks for L542's (B+1)-bonacci convention,
generating-function mass identity and geometric tail,
small bounded-depth orbit prefixes, and the depth-one descent.

***

**Significance.** This files the unconditional bounded-depth occupancy theorem
quoted in the SAT branch of the superseded statement of
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] (refuted as
stated and re-scoped in place to a conditional branch template).  It converts a
uniform \(v_2(x+1)\) ceiling into subcapacity occupation at every dyadic scale
and an exact global reciprocal-mass bound.  It kills the smallest ceiling
outright and isolates the complementary DRS pricing problem; it does not solve
that problem.

**The \(F_B\) convention is pinned.** The quoted theorem calls the sequence
“\((B+1)\)-bonacci” but does not list its initial values.  The word-count
convention in the statement is compatible with both the occupancy language
and the exact mass display, and pins the otherwise missing shift.  Its
generating function is
\[
 G_B(z)=\sum_{n\ge0}F_B(n)z^n
       =\frac{1+z+\cdots+z^B}{1-z-\cdots-z^{B+1}}.
\]
At \(z=1/2\), \(G_B(1/2)=2^{B+2}-2\), and therefore
\[
 \sum_{j\ge0}F_B(j+1)2^{-j}
 =2\bigl(G_B(1/2)-1\bigr)=2^{B+3}-6.
\]
For \(B=1\), this is the shifted Fibonacci sequence
\(F_1(j+1)=F^{\rm std}_{j+3}\) and the sum is \(10\), matching the quoted
display.  This convention repair changes no substantive clause and is exposed
rather than silently guessed.

**Clause-level reconciliation.** L566's superseded statement quoted the
\((B+1)\)-bonacci-thin/DRS split and the bounded-depth cap; no filed claim
otherwise carries them.  The re-scoped L566 carries price(DRS) only as the
named (SAT-DRS) obligation inside its conditional SAT hypothesis, and its
defect record finds that L540--L542 do not warrant the universal occupancy
split or the DRS dichotomy.  The blocks come from
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]] (which
takes \(j\ge2\) and carries \(B_0,B_1\) as an exceptional prefix), while
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]] supplies
the distinct-values orbit vocabulary.  Neither claim discharges the bounded
depth hypothesis.

**Sign-site.** The bounded quantity is exactly
\(t(x)=v_2(x+1)\), so the \(+1\) enters at the theorem's hypothesis rather than
through a sign-blind occupancy estimate.  At \(B=1\), write \(x=4k+1\).  Then
\[
 3x+1=4(3k+1),
\]
and the next odd point is at most \(3k+1<4k+1=x\) for \(k\ge1\).
This is the explicit \(+1\)-bearing pinch that kills uniform depth one.

**In-tree assembly route.** The universal occupancy proof this claim still
owes (the roadmap's first move) has both assembly halves already filed at
tier 0: [[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348]] supplies
Lemma T's choice-free pinning — two odd points sharing a length-\(m\) letter
word of letter sum \(E\) are congruent mod \(2^E\) — with the per-word
arithmetic-progression cover \(\lfloor 2P/3^m\rfloor+1\), and the letter
dichotomy at the cut, window-uniform on every \([P,2P)\).  Summing those
per-word covers over the no-run-\(1^{B+1}\) word language — whose count is
exactly the \(F_B\) quoted here — would reproduce the occupancy cap here on
every window rather than only dyadic blocks, converting this quoted theorem
into an owned one.  Nothing upgrades until that reconstruction is
written and survives audit.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter lists this
bounded-depth occupancy split among the results relocated at recorded
standing with tier-0 claim folders in the area]].

**Standing and provenance.** Recorded by its author; tier 0.  The orbit-level
occupancy theorem and its SAT split are quoted from the
[[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/saturation_occupancy_route/_index|saturation_occupancy_route]]
door and from L566's superseded statement, which recorded them at
author-recorded standing; no proof of the universal occupancy theorem is filed
in this repository.  L566's batch fresh-context verification, which refuted
that statement as written, found that L540--L542 do not warrant the universal
occupancy split or the DRS dichotomy; the superseded statement stays citable,
never relied on, so clause (d) has no live warrant on L566.  The \(F_B\)
convention, generating-function arithmetic, and depth-one corollary are
independently pinned here, but no whole-statement adversarial pass has
occurred.  L325 and L329 stand at tier 1.  The statement text was reworded to
remove predecessor identifiers and stale standing glosses; its mathematical
content is unchanged; there is no verification record to update because the
claim has had no independent verification.  On 2026-10-07 the card body was
corrected to cite L566's superseded statement, not its re-scoped one, as the
source of the quoted split.  On 2026-10-07 the statement's clause (d) was
corrected from "on L566's SAT branch" to "on the SAT branch of L566's
superseded statement", adding that the re-scoped L566 carries DRS only as the
(SAT-DRS) obligation inside its conditional SAT hypothesis (L566's statement and
its defect record, row "SAT imported structure").  On 2026-10-07 the
statement was re-scoped to what the tree proves, the exact mass identity and
the depth-one clause (c), with the occupancy cap (a), the reciprocal-mass bound
(b) and the SAT thin/DRS split (d) moved to an open part marked as not proved in
this tree.

**How to verify.** Run `python3 evidence/main.py --quick` (the default run and
`--quick` execute the same checks).  It brute-counts the avoidance words and
checks their recurrence, evaluates \(G_B(1/2)\) and the exact mass identity for
\(1\le B\le8\), and
certifies each infinite sum with a geometric tail: extending a valid word by
\(B+1\) bits has at most \(2^{B+1}-1\) choices, giving weighted block ratio
\(1-2^{-(B+1)}<1\).  It also scans every odd seed below \(2^{14}\) through
bounded-depth distinct prefixes for \(1\le B\le5\), and checks the depth-one
descent on \(x=4k+1\) for \(1\le k<2^{16}\).  The scans corroborate but do not
prove the all-orbit occupancy theorem.

**What this claim does NOT assert.** The finite orbit scans are not substituted
for a proof of the universal occupancy theorem, which this repository does not
hold.  The mass bound applies under one
fixed uniform depth ceiling \(B\); it gives no diagonal statement with
\(B\) growing along the orbit.  “Thin” is the explicit \(F_B\) cap, not a
density-zero assertion uniform in \(B\).  DRS is the complementary named
stratum, and its mass is not priced here.

## Roadmap

- [x] The \(F_B\) convention, exact mass identity, depth-one kill, SAT split,
  and sign-site are stated with fresh finite checks.
- [ ] The universal occupancy proof and the DRS dichotomy remain unproved in
  this repository and need an independent adversarial pass.
- [ ] price(DRS) remains an open gap on L566; this claim does not close it.

**Next:**

1. Reconstruct the residue-pinning proof of the universal occupancy cap and
   audit the distinct-values and block-boundary quantifiers, assembling from
   [[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348's tier-0,
   window-uniform Lemma T pinning, per-word cover, and cut dichotomy]].
2. Use the resulting exact thin-side theorem only as one arm of the split
   that L566's conditional SAT hypothesis names; attack the DRS arm
   separately rather than treating it as already priced.
