---
name: research/g0_cycles/base_six_boundary/digit_table
desc: "Derivation of the signed base-six carry table, its units and leading boundaries, and exact affine cycle controls."
tags: []
sources: []
created: 2026-10-24T20:57:23Z
updated: 2026-10-24T22:09:58Z
---

# research/g0_cycles/base_six_boundary/digit_table

***

For an odd multiplier \(m\) and odd forcing \(c\), use the literal shortcut
map \(T_{m,c}(x)=x/2\) on even integers and \((mx+c)/2\) on odd
integers. Set \(p=x\bmod2\), \(q=T_{m,c}(x)\bmod2\), and
\(m_p=1+(m-1)p\). For nonnegative integers \(x,y=T_{m,c}(x)\),
write their base-six digits as \(a_j,b_j\). The equation
\(2y=m_px+cp\) gives

\[
k_0=cp,\qquad m_pa_j+k_j=2b_j+6k_{j+1}.           \tag{D}
\]

Equivalently, with \(A_h=\sum_{j<h}6^ja_j\) and
\(B_h=\sum_{j<h}6^jb_j\),

\[
m_pA_h+cp-2B_h=6^h k_h.                          \tag{P}
\]

This derives the sign of the carry rather than taking a multiplication
algorithm on faith. A tile stores \((p,q,a,b,k,l)\), its two digits and its
incoming and outgoing carries. The parity labels \(p,q\) are constant along
each transition row and match across time. Only the units column requires
\(a\bmod2=p\) and \(b\bmod2=q\); imposing those conditions on every
digit would give the wrong table.

## Literal unit table

For \(m=3,c=1\), take \(C_0=\{-1,0\}\) and
\(C_1=\{-1,0,1,2\}\). At every tile \(a+k\) is even. A compact
complete parametrization is as follows.

| Branch | Incoming carry and input digit | Output digit and outgoing carry |
| --- | --- | --- |
| \(p=0\) | \(k\in C_0,\ a\in\{0,\ldots,5\},\ a+k\) even | \(b=(a+k)/2+3\epsilon,\ l=-\epsilon\) |
| \(p=1\) | \(k\in C_1,\ a\in\{0,\ldots,5\},\ a+k\) even | \(r=[3a+k]_6/2,\ h=\lfloor(3a+k)/6\rfloor,\ b=r+3\epsilon,\ l=h-\epsilon\) |

Here \(\epsilon\in\{0,1\}\) and \([z]_6\) is the least residue
modulo six. There are 12 even and 24 odd tiles, each labelled by either
output parity in a non-units column, hence 72 labelled bulk tiles.
The units column selects \(k=p\) and the actual two parities.
For example \(3\cdot1+1=2\cdot5+6(-1)\) is a legal odd tile:
excluding signed carries would delete genuine integer transitions.

[[theory/g0_cycles/L1120_base_six_boundary_law_obstruction/_proof|L1120 proves
closure of these alphabets and constructs a positive integer realization of
every labelled bulk tile]]. It then classifies the additive laws on this exact
table. The construction realizes one tile at a time, not arbitrary tiled
arrays or multisets of tiles as cycles.

[[theory/g0_cycles/L1121_base_six_two_column_law_obstruction/_index|L1121
retains the shared carry in all 432 adjacent tile pairs and realizes each on
a finite positive integer transition]]. It classifies the corresponding
two-column density and whole-tile flux laws, separately from the single digit
class.

## The two boundaries

Choose a common height \(H\) containing every positive integer row's digits.
Then \(k_H=0\), and appending zero digits keeps all subsequent
carries zero. Conversely finite digit rows satisfying (D), the literal units
condition and zero terminal carry recover \(2y=m_px+cp\) by (P).
Matching the output row to the next input row, including its parity label,
therefore gives actual integer iteration. Positivity additionally excludes
the all-zero row. It cannot be replaced by arbitrary local tile choices.

Negative integers use their canonical residues modulo \(6^h\), with digits
eventually five. For \(x,y<0\), once \(6^h>|x|,|y|\), their residues are
\(x+6^h,y+6^h\). Equation (P) gives

\[
k_h=m_p-2.                                      \tag{N}
\]

For \(3x+1\), these terminal carries are \(-1\) on even rows and 1 on
odd rows. Thus negative cycles satisfy the same local table as positive ones,
but their high boundary is different.

For rational rows with denominator coprime to six, use the same canonical
residues to define digits and (P). They still satisfy every local equation and
the literal units rule. A nonintegral rational does not have an eventually
zero digit expansion. The
[carry-extinction argument](./_index.md) states exactly how simultaneous zero
terminal carries recover integrality for a globally matched temporal cycle.

## Exact controls

The following primitive cycles are replayed directly, including every digit
and signed carry through the displayed common width. \(N\) is shortcut
length, \(K\) the number of odd steps, and \(H\) the chosen width.

| Multiplier and forcing | Start | \(N,K\) | \(H\) | Terminal carries |
| --- | ---: | --- | ---: | --- |
| \(3x+1\) | 1 | \(2,1\) | 1 | 0 |
| \(3x+1\) | \(-1\) | \(1,1\) | 1 | 1 |
| \(3x+1\) | \(-5\) | \(3,2\) | 2 | \(-1,1\) |
| \(3x+1\) | \(-17\) | \(11,7\) | 3 | \(-1,1\) |
| \(3x-1\) | 5 | \(3,2\) | 2 | 0 |
| \(3x-1\) | 17 | \(11,7\) | 3 | 0 |
| \(5x+1\) | 13 | \(7,3\) | 3 | 0 |
| \(5x+1\) | 17 | \(7,3\) | 3 | 0 |
| \(3x+5\) | 187 | \(27,17\) | 5 | 0 |
| \(3x+5\) | 347 | \(27,17\) | 5 | 0 |

For \(3x-1\), only the odd units carry changes from 1 to \(-1\);
the literal table and zero upper boundary are unchanged. Negation carries the
negative \(3x+1\) controls to these positive signed-forcing controls.

For \(3x+5\), the odd units carry is 5, outside the unit table. The
closed reachable odd carry alphabet is \(\{-1,0,1,2,3,5\}\): the first
output carry is in \(\{0,1,2,3\}\), and later steps may also reach
\(-1\). Carry 3 can persist, so discarding it after the units column is
incorrect. Both retained cycles actually use all six carries.

For \(5x+1\), the odd digit coefficient becomes five and the odd carry
alphabet is \(\{-1,0,1,2,3,4\}\). The units carry remains one and
the positive upper boundary remains zero. The even table is unchanged in all
these controls.

Dividing the two \(3x+5\) cycles by five gives positive rational
\(3x+1\) cycles through \(187/5\) and \(347/5\). Parity is preserved
because five is odd; the literal forcing becomes \(+1\). Their canonical
base-six residues and carry vectors are replayed through eight columns.
They use the literal table, and each terminal carry vector is nonzero.
They are a direct control for confusing a valid local table with finite
integer support.

The
[evidence entry point](../../../theory/g0_cycles/L1120_base_six_boundary_law_obstruction/evidence/_index.md)
uses only the fixed seeds and exact recurrences. These are checked instances,
not a census of cycles for any of the maps. The classification's scope is the
explicit law class in L1120, not all quantities one could compute from these
controls.
