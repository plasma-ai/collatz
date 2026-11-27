---
name: theory/g0_cycles/L8698_segment_content_consumer/_proof
desc: "An odd segment divisor consumes ordinary endpoint integrality."
created: 2026-10-28T21:41:38Z
updated: 2026-10-28T21:41:38Z
---

# theory/g0_cycles/L8698_segment_content_consumer/_proof

Subtract $2^sx$ from the composed equation:

$$
2^s(y-x)=C_P-(2^s-m^r)x.
$$

The content $g_P$ divides the right side. The integer $2^s-m^r$ is
odd and nonzero, so $g_P$ is positive odd and coprime to $2^s$.
Thus $g_P\mid y-x$. A nonzero multiple has absolute value at least
$g_P$, proving both comparisons.

If a literal unit segment returns to its starting value, it is a
closed recurrent component of those same positive values, with the
same unit forcing and at most its segment length as least odd period.
A proper segment is shorter than the displayed original traversal;
in particular, it is impossible in an original cycle whose displayed
period was already least. The globally least nontrivial source used
for descent is a sufficient choice, not an additional algebraic premise.

Canonical $R_B$ compositions have the same form with multiplier
$3^r$ and a power-of-two denominator. Apply the same calculation.
The content can equally be written

$$g_P=\gcd(C_P+2^s-3^r,\,2^s-3^r).$$

This lemma holds for transients too; it does not itself use closure.
A supplier must explain how closure and matching force a strict
comparison. All 136 segments of the ordinary 27-to-593 transient
satisfy the congruence and yield no contradiction.

If a unit rational cycle is multiplied by $q$, its literal constant
becomes $qC_P$, its endpoint difference is multiplied by $q$, and the
content is $\gcd(qC_P,2^s-3^r)$. Keeping the old content or dropping
the new forcing would not apply this lemma to the cleared source.
The native signed and changed-forcing controls obey exactly this
same divisibility with their own full constants.
