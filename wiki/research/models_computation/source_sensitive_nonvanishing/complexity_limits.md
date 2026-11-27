---
name: research/models_computation/source_sensitive_nonvanishing/complexity_limits
title: "Repetition prices and bounded-run noncollision"
desc: "The original source pays every repeated block, but bounded runs alone do not force the needed repetition at any sufficiently large scale."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Repetition prices and bounded-run noncollision

***

For one positive integral source qy_(j+1)=py_j+R epsilon_j,
let a length-h block starting at j repeat for N letters, possibly a
fractional number of periods. Put

```text
H=sum_(v<h)epsilon_(j+v)q^v p^(h-1-v),
D_h=(p^h-q^h)y_j+R H.
```

The periodic 2-adic continuation has value -R H/(p^h-q^h), with odd
denominator. The common N-letter inverse residue gives q^N|D_h.
Positivity and H<=(p^h-q^h)/R yield

```text
0<q^N<=D_h<p^h(y_j+1)<=p^h lambda^j(y_0+1).
```

This is a paid necessary bound, not a supplier of repetitions. Equal
length-n windows beginning at i<j imply q^n|(y_j-y_i). The source
grows strictly, so

```text
7n < log2(lambda)j+log2(y_0+1).
```

The inequality excludes sufficiently close repeats on a hypothetical
ordinary survivor. It does not force a repeated block elsewhere.

[[theory/models_computation/L10910_bounded_run_noncollision_words/_index|L10910]]
constructs a computable aperiodic word with runs at most2 whose length-n
windows beginning up to floor(15n/2) are all distinct, simultaneously
for every n>=64. Its exact union bound is8861/16777216<1.
Thus adding bounded runs cannot turn this necessary condition into a
word-only repetition supplier. The source-conditioned complexity question
is still open: the construction supplies no infinite ordinary source.

A separate seeded8192-letter word has3445153 distinct tested windows
at lengths64--960. The evidence realizes that entire finite word from
one57343-bit native root, with exact clock5496831 and6127 switches.
The finite test is not asserted to be a prefix of the infinite constructed
word. Its large source pays the finite lower bounds, so no infinite
integrality conclusion follows from that calibration.

The minimum-recurrence and binary Gram approaches retain their earlier
scope. L10903 refutes bounded-mass word-only selection, and L10905
refutes nonnegative fixed-width selection at every normal index. Neither
refutes the source-conditioned mixed-sign lift or the liminf statement
of L10901. The cheap signed repairs and full source prices remain in
[quotient_lifts](quotient_lifts.md) and [window_selection](window_selection.md).
