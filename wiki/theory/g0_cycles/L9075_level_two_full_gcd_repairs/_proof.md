---
name: theory/g0_cycles/L9075_level_two_full_gcd_repairs/_proof
desc: "Level-two carries repair the fixed level-one rational failure and all eight additional retained calibration words."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9075_level_two_full_gcd_repairs/_proof

***

The word and both targets use their original $K=21,A=34$ and
$D=6719515981$. Exact numerator recursion gives
$G=200063,\delta=33587,X_0=\min X=151685$.
[[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|L9073 turns every accepted carry into a complete target]],
and [[theory/g0_cycles/L9074_complete_height_target_language/_index|L9074 supplies the original rank charge]].

| Target | Initial carry | Target minimum | Blocks | Full gcd |
| --- | ---: | ---: | ---: | ---: |
| 111111112221132141232 | 177888 | 107213 | 9 | 200063 |
| 111111212111314113322 | 151776 | 113741 | 8 | 200063 |

For the first target, the heights, including the closing height, are

    2,2,2,1,1,1,1,1,0,1,1,2,1,0,1,1,0,2,1,1,2,2.

The asset `carry_inputs.json` retains both full height and carry arrays.
The checker reconstructs every source and target rotation, verifies every
literal row, and computes the full gcd directly. Since $\gcd(21,34)=1$,
every word in this cell is primitive. Thus the block changes $13\to9$
and $13\to8$ are charges on the original primitive source.

## Complete finite domains

At $h_0=2$, the initial target is $Y_0=X_0-C_0/4$.
Every possible smaller positive odd $Y_0$ is one of the 75842 odd
integers from one through $X_0-2$. Exact deterministic carry
iteration on this whole interval finds exactly the two targets above.
At levels one through six the corresponding full scans find respectively
$0,2,2,12,13,16$ targets. These latter counts are finite comparisons,
not a monotonic existence theorem for different sources.

A second enumeration visits all heights $0\le h_i\le2$, with
$h_0=2$ and $e_i+h_{i+1}-h_i\ge1$. It splits the word into two
halves and matches the exact weighted sum $P$ modulo the complete
$G$, retaining the heights at the join. The final-to-initial inequality
is automatic because $h_0=2\ge h_{K-1}$ and $e_{K-1}\ge1$.
Every proper match is replayed through the deterministic carry, and
the two enumerations agree on the first source.

The nine exact input words, rather than only their cell labels, are
retained in the asset. The exhaustive height counts are:

| K | A | G | Targets | Exact-G targets | Least target blocks |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 21 | 34 | 200063 | 2 | 2 | 8 |
| 23 | 37 | 272927 | 18 | 15 | 9 |
| 25 | 40 | 404701 | 31 | 29 | 9 |
| 18 | 30 | 91595 | 5 | 5 | 8 |
| 30 | 48 | 16998163 | 20 | 16 | 10 |
| 30 | 48 | 2428309 | 383 | 300 | 10 |
| 30 | 48 | 118987141 | 3 | 3 | 13 |
| 36 | 58 | 84026491 | 627 | 544 | 12 |
| 39 | 63 | 7337783597 | 126 | 126 | 13 |

All listed targets strictly lower blocks. A target whose gcd gains the
factor $\gcd(Y_0,\delta)$ is not counted as exact-G. All nine sources
fail the weak normalized ordinary quotient screen; they are not ordinary
samples or evidence of uniform coverage.

For a repeat count $s\ge1$, put

\[
R_s=\frac{2^{sA}-3^{sK}}{2^A-3^K}
=\sum_{j=0}^{s-1}2^{A(s-1-j)}3^{Kj}.
\]

Then $D(e^s)=R_sD(e)$, $N(e^s)=R_sN(e)$, and the same formula
holds for every same-cell target. Hence an exact-G target preserves
the entire enlarged gcd $R_sG$, not only a primitive factor. The
evidence checks $s=2,3,5$ for an exact-G target of each source and
checks that their primitive ranks remain the original ranks. Repetition
does not itself create a new rank decrease.

The [[theory/g0_cycles/L9072_unrestricted_rational_carry_supplier/_index|level-one universal rational supplier remains refuted]]:
the target language used here is larger. These repairs do not turn
any rational source into an ordinary one.
