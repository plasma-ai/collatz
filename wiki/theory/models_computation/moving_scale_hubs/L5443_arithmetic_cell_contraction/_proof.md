---
name: theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_proof
title: "Exact quarter-power contraction on arithmetic cells \u2014 proof"
desc: "A fixed upper virtual start couples all words of an odd-spaced integer cell, giving a deterministic contraction with explicit hypotheses."
created: "2026-10-27T03:37:00Z"
updated: 2026-12-09T08:21:53Z
---

# Exact quarter-power contraction on arithmetic cells — proof

***

Put \(r=493/500\). Since \(M\) is odd, the cell is a complete residue
system modulo \(2^b\). Exact parity coding for either odd multiplier-3 map
makes its length-\(b\) parity words all distinct. (In the (3, +1) shortcut case, this is the parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Use the words of the
unmodified integer paths even when the stopped path terminates early.

For each word start a virtual real-valued walk at the same fixed value \(W\).
Apply \(x/2\) or \((3x+1)/2\) according to the bits; kill it below 2 and
absorb it at \(H\). Its states 0 and \(H\) are absorbing. For either
actual sign, the capped stopped integer path is bounded above by this virtual
path, word by word. If the virtual path falls below 2, the actual positive
integer has reached 1 and its known cycle minimum; extra actual cycle killing
only lowers the comparator. If the actual path exits, the virtual path has
exited no later. No stopping-time property of the cycle identification is used.

The virtual initial value is fixed before choosing a word. Uniform enumeration
of all words therefore permits independent fair-bit averaging for this virtual
walk. At \(2\le x<4\), the even branch is killed, giving mean potential
at most \(\tfrac12(7/4)^{1/4}x^{1/4}<r x^{1/4}\). At \(x\ge4\), the mean
potential after one step is at most

\[
\frac12\left(2^{-1/4}+(13/8)^{1/4}\right)x^{1/4}
 <\frac{1971}{2000}x^{1/4}<r x^{1/4}.
\]

Indeed \(2^{-1/4}<841/1000\) and \((13/8)^{1/4}<113/100\), by fourth
powers. Capping an exit only decreases this one-step value. At the absorbed
state \(H\) the potential is constant. Iterating gives mean terminal
potential at most \(W^{1/4}\), proving the first assertion.

Every unabsorbed virtual prefix is bounded by
\((3/2)^b(W+1)-1\). The strict upper-envelope hypothesis prevents all upper
hits during these \(b\) steps, so the factor \(r\) iterates at each step
(including zero killed mass). This proves the stronger estimate. Finally,
\(r^{4b}W\le a\) gives \(r^b W^{1/4}\le a^{1/4}\), no larger than each
initial cell potential. Multiplication by a common integer mass is exact.

The literal multiplier matters: on \(5x+1\) the one-step cell
\(\{100,101\}\) maps to \(\{50,253\}\), with strictly larger
quarter-power sum. That finite counterexample refutes a multiplier-blind
extension, without proving an unbounded quinary orbit.
