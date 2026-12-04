---
name: theory/models_computation/pair_trace/L6046_negative_boundary_offset
desc: "A fully tight actual prefix has the negative boundary 4n-1; retaining it gives a restricted unequal-count early-head family."
tags: []
sources: []
id: L6046
statement: |
  Proposed extension: on an actual positive prefix with no relative
  incoming clock above one, every equal-count boundary at length
  excess delta>=0 has nonnegative offset h in z=2^delta*n+h.
  This is false: n=51327 is tight through time 20, while at time 15
  the displayed 17-symbol word of count 10 starts at 4n-1 and joins
  the original 15-symbol word of count 10. Its first strict gain is
  at time 21, before its first descent at 32. On the original binary
  cylinder and n=0 mod 81, prepending four odd steps pays this
  negative boundary with relative clock 81/64.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T19:46:00Z
updated: 2026-10-27T19:52:58Z
---

# theory/models_computation/pair_trace/L6046_negative_boundary_offset

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6046_negative_boundary_offset/_refutation|_refutation]]: A complete finite donor pool certifies negative offset before first gain, and a whole-conductor lift pays one ternary subfamily.

[[theory/models_computation/pair_trace/L6046_negative_boundary_offset/evidence/_index|evidence/]]: A complete 51330-source certificate for the signed boundary and a whole-conductor check of its paid family.

***

Use the actual shortcut words

\[
 w=111111101001100,\qquad v=11011011000101101.
\]

They have $(|w|,|w|_1,C_w)=(15,10,68137)$ and
$(|v|,|v|_1,C_v)=(17,10,331597)$, with

\[
 C_v=4C_w+3^{10},\qquad F_v(4n-1)=F_w(n).           \tag{1}
\]

The actual original binary cylinder is $n=18559\pmod{32768}$.
At $n=51327$, the odd source $205307=4n-1$ follows $v$ and
joins $w$ at $92495$. The exposed price is four and the offset is
$h=-1$. The [refutation](_refutation.md) and
[complete source-pool evidence](evidence/_index.md) show that there
is no strict incoming gain at any time through 20. At time 21,
the sources $30831$ and $46247$ first gain at $117065$.
The original first descends below $51327$ at time 32.

This refutes the stated extension even when all incoming counts are
allowed. It does not refute the nonnegative-offset theorem for dense
words: $w$ has zero gaps outside that theorem's hypotheses. It also
does not refute a conditional statement about an infinite tight
minimum-completion representative.

The signed boundary is usable. For any positive

\[
 n=18559\pmod{32768},\qquad n=0\pmod{81},
\]

the complete incoming word $1111v$ starts at

\[
 m=\frac{64n}{81}-1<n
\]

and joins the original word with relative clock $81/64>1$.
For example $1820799$ and $1438655$ meet in this way.
All fourteen incoming odd guards are retained. This restricted family
does not cover the counterexample $51327$, for which $v_3(n)=3$.
The next supplier must retain signed offsets and force a paid one;
the unsigned extension cannot supply that implication.

## Standing

Author-recorded refutation, tier 0. Exact source-pool closure proves
the finite tightness and first-gain assertions.

## Roadmap

The all-start JOIN
construction remains open.
