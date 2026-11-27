---
name: theory/g1_tower/L3465_full_content_residue_minimum/finite_examples
desc: Full-content winners at four cuts of one retained positive source, their original-source transports, a monotonicity counterexample, and cyclic controls.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# theory/g1_tower/L3465_full_content_residue_minimum/finite_examples

The input is the `burst_realization` in
`wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json`.
Its single positive original bank $M$ is retained throughout. The reset
at depth 33 has $(S,T,E)=(37,77,16809932868825737)$, so $c=3^{70}$.
All seventy layers are optimized with the full original-prefix weights
and degree $D=80$.

The table reports approximate base-two logarithms to three decimal
places. Certified gain means $2^{e+T}/(\sqrt{2D+2}\rho_e)$.
Paid gain uses the chosen row's independently checked actual precision
$t$, full odd content and exact coefficient one-norm. The underlying
comparisons use exact rational squared quantities, not these displays.

| L | Common e | Actual t | Best h | Certified bits, approximately | Paid bits, approximately |
| --- | --- | --- | --- | --- | --- |
| 86 | 102 | 103 | 69 | 70.169 | 71.772 |
| 106 | 122 | 122 | 69 | 78.863 | 79.626 |
| 118 | 134 | 134 | 69 | 72.113 | 73.622 |
| 153 | 169 | 170 | 69 | 87.065 | 90.239 |

Thus pointwise nondecrease of certified full-content gain as contacts
are added is false: from $L=106$ to $L=118$, common precision rises
by 12 but gain drops by strictly between 6 and 7 bits. Actual paid
gain also drops by strictly between 6 and 7 bits. In contrast, the
whole block from $L=86$ to $L=153$ improves the certified expression
by strictly between 16 and 17 bits. This finite successful block is
not a uniform or cofinal estimate.

At $L=118$, restricting raw $A$ to a 3-unit yields paid gain
approximately 12.451 bits. Minimizing the unnormalized Euclidean norm
in the full primitive-bank guard yields approximately 35.423 bits;
that row has odd bank content 9 and actual precision 140. The layered
minimum uses a different row. A smaller fixed-$e$ Euclidean/content
ratio does not claim to optimize extra precision.

## Return to the original source

The complete source identity has $r=67$ and $G=10$. Forward
transport preserves the bank polynomial. After dividing the transported
row and rational source lift by the common odd factor $3^{67}$,
the four winners return to the original depth-3 source, with odd bank
content 9. All original source contacts and independently warranted
precisions are checked again.

| Original D | Original L | Original precision | Paid bits, approximately |
| --- | --- | --- | --- |
| 147 | 153 | 180 | 71.772 |
| 147 | 173 | 199 | 79.626 |
| 147 | 185 | 211 | 73.622 |
| 147 | 220 | 247 | 90.239 |

The last paid ratio lies strictly between $2^{90}$ and $2^{91}$
and remains below the same $M$. The larger degree and contact window
are explicit. These are not improvements claimed at $(D,L)=(80,153)$.
The checker verifies full coefficient cost, the forward Euclidean bound,
the polynomial identity, integral evaluated rows, the primitive mod-3
guard, and the nonzero integer value at $M$.

## Calibration and controls

At the original depth-3 source the full-content Euclidean winners have
paid gains approximately 60.357 bits at burst $(80,153)$ and
78.519 bits at burst $(96,184)$. The binary calibration at $(80,153)$
has approximately 36.650 bits. The latter is a formal calibration,
not the retained burst's positive integer orbit. Its unnormalized
minimum has an extra dyadic bit and a larger actual gain; this is
consistent with the theorem's fixed-$e$ scope.

For constant-bank cycles of $3x+1$, $3x-1$ and $5x+1$, and the
bounded-digit bank-one control, the shortest unrestricted rows remain
captured by the actual bank. The guarded content optimizer has paid
ratio at most 1 in each case. The evidence recomputes the guard and
content with prime five for the multiplier-five control. None of these
finite linear-algebra statements excludes a control orbit, and the
independent identity $\Delta(s)=9(s-7)/4096$ is unchanged.
