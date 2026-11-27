---
name: theory/models_computation/pair_trace/L7812_carry_only_record_guard/_proof
desc: "Proof of L7812 at author standing, with the stated hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7812_carry_only_record_guard/_proof

***

The complete trajectory segment is
\[
\begin{split}
386,193,290,145,218,109,164,82,41,62,31,47,71,107,\\
161,242,121,182,91,137,206,103,155,233,350,175,263,395.
\end{split}
\]
All proper values are at most386. Counting odd inputs and composing the
affine maps gives the stated word, clock and intercept.

For a proper prefix \(T^i(n)=(3^{o_i}n+b_i)/2^i\), its multiplier is
below one and its physical constraint is
\[
n\ge b_i/(2^i-3^{o_i}).
\]
The largest proper-prefix lower bound is \(333347498/2428309\).
The terminal multiplier is also below one, so its strict upper guard is
\(n<3167899642/5077565\).

The unique parity residue modulo \(2^{27}\) is
\(-b_{27}(3^{17})^{-1}\), namely386.
The displayed interval is strictly between0 and 134217728 and contains386,
so its congruence intersection is the singleton \(\{386\}\).
Subtracting endpoints and dividing by \(2^{27}\) gives the displayed
rational volume, below \(1/100000\). The evidence reconstructs every prefix
and pins the full word, endpoints, intercept and guard.

This is also an inherited record edge:171 has records
\(171\to 257\to 386\), then uses the segment to 395.
The intercept cannot be omitted from a source-conditioned recurrence.
The separate source 388 reaches395 in 27 steps with 17 odd inputs and
intercept2909619316. It is a distinct guarded path, not a copy of the386 word.
