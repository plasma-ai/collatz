---
name: theory/g0_cycles/unit_support/L7894_seeded_word_count/_proof
desc: |
  In every feasible nontrivial seeded parameter range, the number of positive exponent words is smaller than the conductor.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L7894_seeded_word_count/_proof

***

There are $\binom{E-1}{L-1}$ positive compositions of $E$ into $L$ parts.
The generating function $(z/(1-z))^L$ at $z=1/3$ gives
$\binom{E-1}{L-1}\le3^E/2^L$. The exact inequality
$52^8<2^{13}17^8$ and the stated upper bound imply $E/L<13/8$.
Consequently

\[
 \frac{\binom{E-1}{L-1}}{3^L}
 <(243/256)^{L/8}.
\]

For $L\ge176$ this is below $1/3$, as $3\,243^{22}<256^{22}$.
The conductor is greater than $3^L/3$ by $3\,2^E>4\,3^L$.
This proves the entire infinite tail.

For $2\le L<176$, the shared evidence tests every integer
$L<E\le\lfloor13L/8\rfloor$ satisfying the two stated inequalities.
There are 363 pairs. Every binomial coefficient is strictly smaller than
its conductor. The largest ratio is $21474180/149450423$, at $(L,E)=(18,29)$.
The case $E=L$ never satisfies the lower inequality. The finite loop uses
integer arithmetic only and is part of the proof of the finite range.

For the application, write $L=k+B,E=A+2B$ with $B\ge1$.
Source positivity gives
$2^E/3^L=(2^A/3^k)(4/3)^B>4/3$.
An integral output has mean below 2 and is nontrivial; L7892's short paths
force its minimum to be at least 17, giving the upper inequality. No ordering
assumption is needed for these two estimates.

Having fewer words than residues does not prove that zero is absent.
Conversely, having a collision would not force zero: the 20 permutations of
$(1,1,1,2,3)$ have conductor 13 and no zero numerator residue. Numerators
227 and 331 both give residue 6. This separate rational-word control refutes
only collision-to-zero reasoning; it is outside the ordinary-source claim.
