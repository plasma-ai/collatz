---
name: theory/g1_tower/L3465_full_content_residue_minimum/evidence
desc: Exact residue-layer optimization, source reconstruction, original-bank transport, monotonicity counterexample, and cyclic controls.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:35:51Z
---

# theory/g1_tower/L3465_full_content_residue_minimum/evidence

[[theory/g1_tower/L3465_full_content_residue_minimum/_index|..]]

[[theory/g1_tower/L3465_full_content_residue_minimum/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L3465_full_content_residue_minimum/evidence/main.py`.
Allow several minutes. The full run reconstructs the exact quotient
metrics and all residue layers rather than reading cached winners.
It uses the original-bank input and shared exact arithmetic identified
in the [[theory/g1_tower/L3463_complete_reset_transport/evidence/_index|transport evidence]].
It writes no required output, and all checks remain active under
`python -O`.

The finite implementation tests compare the four-candidate result with
79404 eligible rows in 540 deterministically chosen prime-power cases.
Both first-row and other-row branches occur; twenty cases choose a
neighbor. An explicit orthogonal basis requires a neighbor. A separate
small grid checks 15334 eligible full-content ratios against the layered
minimum. These bounded enumerations test the implementation, not the
all-lattice theorem.

The source tests include burst $(80,153),(96,184)$ and binary
$(80,153)$, all three original-depth layers, and all seventy layers
at each moved cut $L=86,106,118,153$ with $D=80$. The selected
rows, least rational source lifts, exact source precision, complete
bank content and primitive root guard are reconstructed. The same
bank's four moved winners are returned to the original source and
their full coefficient costs checked. Exact squared inequalities
certify the loss between six and seven bits on the internal block,
the gain between sixteen and seventeen bits on the complete block,
and the transported paid ratio between $2^{90}$ and $2^{91}$.

The $3x+1$, $3x-1$ and $5x+1$ constant-bank cycles and the
bounded-digit bank-one control retain captured unrestricted first rows.
Every guarded content winner has paid gain at most the actual bank.
Prime five is used for the multiplier-five residue calculation.
The full-content Euclidean optimum is not an exact coefficient-one-norm
or extra-precision optimum. No finite output proves a cofinal H1 bound.
