---
name: theory/models_computation/L9540_close_pairs_in_gap_domains/_proof
desc: "Author-recorded proof of L9540, including its hypotheses, exact scope and limitations."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9540_close_pairs_in_gap_domains/_proof

***

**Verification record.** Author-recorded proof, tier 0; no independent examination or formal verification.

## Proof

Prescribe entering difference three at each $A$ and two at each $B$.
At $A$ choose lower residue zero modulo three; the difference becomes
two. At $B$ with entering difference two, direct calculation gives output
difference two for lower residue two, and three for residue zero or one.
Choose lower residue zero if the next letter is $A$, and two otherwise.
The absence of $AA$ makes all these choices consistent, and the final
difference is two.

After $m$ letters an original class $r+3^m t$ has current lower value
$v+2^{s_m}t$. Its coefficient is invertible modulo three, so the next
ternary digit can impose the required lower residue. Lift successively
through all $k$ letters. Use the final residue $r$ if positive and $3^k$
if $r=0$; the latter translation preserves all residues and pair
differences. Thus both full paths are ordinary positive integer paths.

For $\alpha>1/2$ the rotation takes the $A$ interval into the $B$
interval, for either boundary convention. Hence critical words have no
$AA$. In particular characteristic prefixes, which begin with $B$, have
global domain spacing at most two.

The [local evidence](evidence/_index.md) implements the digit construction.
At $S_4$ it gives sources $122634,122636$ and final values $120984,120986$.
It also retains the exact constructed sources at lengths 306 and 665.

## Limitation

The constructed sources depend on the word and can be very large.
This refutes exponential separation between all domain points; it says
nothing against an exponential distance of the first positive domain point
from zero. A varying lift cannot select a prescribed Collatz endpoint.
