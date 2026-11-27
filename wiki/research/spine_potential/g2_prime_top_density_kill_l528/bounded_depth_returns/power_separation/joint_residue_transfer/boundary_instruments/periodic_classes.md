---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/periodic_classes
title: "Complete canonical lists for short periodic pasts"
desc: "The canonical coefficient leaves one 23 progression and three 223 progressions after uniform residue and literal-past exclusions."
tags: []
sources: []
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T14:50:51Z
---

# Complete canonical lists for short periodic pasts

***

**Standing.** Author-recorded exact finite-cycle reductions. The infinite
surviving progressions are open. All definitions and the canonical
coefficient are those of [[theory/g2_divergence/L4758_canonical_boundary_coefficient/_index|L4758]].
[[theory/g2_divergence/L4759_literal_233_boundary_exclusion/_index|L4759 excludes the entire literal 233 family]].

For 23, (t,o,E,Q)=(7,5,172,115). The coefficient cycle has length 44;
only eight entries are multiples of four. Two are outside D and five have
future zero. The only unresolved progression is

```text
C=68,       n=14+44j, j>=0.                            (11)
```

Thus this is the entire unresolved literal (23)^n stratum, not just one
chosen family. It remains open as n tends to infinity.

For 223, (t,o,E,Q)=(10,7,2348,1163). The coefficient cycle has length
83 and contains 22 multiples of four. Splitting parity gives 44 progressions
of step 166. Stable dyadic residues put eleven outside D, give future
zero or three on 26, and leave seven. Four of the latter cannot have the
claimed greedy past:

* C=164,332,548 have R=0 modulo three for all relevant n. Their first
  depth-two inverse loses to the admissible depth-three predecessor 2R/3.
* C=288 has R=5 modulo nine, so (8R-4)/9 is a further admissible predecessor;
  R is not the greedy root.

After these exact literal-past exclusions, the complete unresolved list is

```text
C=268, n=151+166j;
C=352, n=149+166j;
C=940, n=47+166j.                                   (12)
```

The C=940 row is a real surviving family. At n=213 its ordinary past is
literally (223)^213, its first-boundary guard is (0,3,0,0,3), and its
accepted future is 3, time four. It cannot be deleted by a phase convention
or a guess from the C=268 and C=352 fixtures.

The evidence includes all 6,767 parameter replays (101 parameters in each
of the 67 coefficient/parity progressions) against the stable-ball claims,
as well as the six literal comparison fixtures and the C=940 fixture. A complete
finite parameter cover of the C=940 row through n=10^18 has no failure or
unresolved leaf. It visits 81,732 nodes and 19,212 singleton leaves. The
maximum accepted future is 73 at n=913035873735388421, with word
333323322232322332222. This finite bound does not settle (12) at infinity.

Every resolved row with positive accepted future has Y>16 at its least
positive n, hence throughout its progression. Thus the resolved times
zero or three are smaller than b(Y)+1. The complete lists above are
necessary containers for full hits, not assertions that every listed
parameter has the claimed complete greedy past or first-crossing guard.

For the four discarded 223 progressions, Q=1163 and E=2348.
When C is 164,332 or 548, reduction of QR+E=C2^(10n) modulo three gives
R=0 modulo three. The roots are at least twelve, so the competing
depth-three predecessor is admissible. For C=288, the same equation
modulo nine gives R=5 modulo nine for every n, and (8R-4)/9>=4.
These are uniform literal-past exclusions, not finite extrapolations.

## The original power and moving periods

For u=3^a2 and n=1, with k=3a+2, the exact data are

```text
Q=3^k-2^(4a+3), E=(72*27^a-28*16^a)/11,
R=(28*16^a-8)/11, Y=7(3^k-1)/22,
C=Y-R=(7Q+9)/22.
```

Thus 22C=7Q+9. Treating C as independent of the same past's Q would
discard power information. The canonical formula retains this relation,
but does not bound the future of Y. For arbitrary n=1 primitive pasts,
C has the same leading logarithmic height as Q, so fixed small periods
do not cover the full boundary problem.

The next joint estimate must retain C=[E2^(-nt)]_Q as a function of the
same past word and repetition count inside the coupled past/future
operator. Its first tests are the complete 23,223,233 cycles, including
C=940. A signed estimate uniform over growing words, or a marked
power-sensitive product saving, remains missing. Unrestricted H2
coverage is a separate open input.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/_index|evidence]] recomputes the cycles, low-residue
guards, literal exclusions and the complete finite C=940 cover. The
finite maximum 73 is not an all-n bound.
