---
name: theory/models_computation/L14499_coupled_mahler_count/evidence
desc: |
  Reconstruct two supports from accepted words and test the fourfold
  inequalities on 1,352,295 and 9,056,256 coordinates. Enclose the
  exponential rates with rational bounds.
tags: []
sources: []
created: 2026-12-23T07:14:28Z
updated: 2026-12-23T07:14:28Z
---

# theory/models_computation/L14499_coupled_mahler_count/evidence

[[theory/models_computation/L14499_coupled_mahler_count/_index|..]]

[[theory/models_computation/L14499_coupled_mahler_count/evidence/main.py|main.py]]: Reconstruct the word filters, verify both vectors and bound the exponent.

***

Run from the repository root with the evidence dependencies and
both Git LFS files present.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14499_coupled_mahler_count/evidence/main.py
~~~

Allow a minute and 300 MB of memory. The optional `--quick`
checks both supports, both file layouts, all equal-pair symmetries
and the scalar inequalities. It tests only rows $0,173,346,\ldots$
of the two operators, covering 8,019 and 53,248 coordinates.

A full replay tested all 1,352,295 left and 9,056,256 right
coordinates in about six seconds. It ended with
`ALL CHECKS PASS (14 checks)`. The count of checks is the same in
both modes. The operator rows covered by those checks differ.

## Inputs

The [left](assets/cert_32_left_M14_d5_k7_2.zlib) and
[right](assets/cert_32_right_2adic_M11_d12.zlib) vectors come
from the working notes on coupled counting at base $3/2$.
Their construction is unnecessary for the check. Each file is
a single zlib stream. After the eight-byte identifier, integers
are unsigned and little-endian. The parameter fields and vector
entries use four bytes. Each growth factor uses two eight-byte
fields for its numerator and denominator.

| Side | Identifier | Parameter fields | Growth factor |
|---|---|---|---|
| Left | L4CRT001 | 0, 3, 2, 14, 5, 7, 2, 5565, 243, 1081627 | $267490555/10^8$ |
| Right | Q2CRT001 | 3, 2, 11, 12, 2211, 4096, 7128704 | $261942026/10^8$ |

The final three parameter fields give the row count, row width
and number of positive entries. Only these positive entries are
stored, by row then increasing residue. The program rejects
incorrect headers, lengths and nonpositive stored entries.

## Reconstructing the coordinates

Compute the first 14 or 11 greedy digits of one by rational
arithmetic. Each zero gives a forbidden word by changing that
zero to one after the same prefix. Reverse these words on the
left. Track the longest suffix that is a proper prefix of a
forbidden word, rejecting completed words. Refine the partition
of accepting states by their two successor classes until stable.
Number the resulting states in breadth-first order from the
empty word, visiting bit zero first.

Order the unordered pairs of states lexicographically, then
the unordered pairs of these pairs lexicographically. The row
for $(P,Q)$ with $P\le Q$ stores the difference of the two
pair sums in that order. Interchanging the two pairs negates
the residue. When $P=Q$ the program checks invariance under
negation. Permuting within a pair leaves all sums unchanged.

Write $(b,a,d)=(3,2,5)$ on the left and $(2,3,12)$ on the
right. Set $W=b^d$. Enumerate all accepted words of length
$d$ from each state with place values $(b/a)^i\bmod W$
in reading order, starting at $i=0$. Form the pair sum sets
modulo $W$. To subtract the second set, mark its negated residues
as bits of an integer and take the union of its shifts by
elements of the first. One fold at $W$ suffices since every
index is below $2W$. These supports specify where the file
entries go. All other entries are zero.

## Testing the inequalities

For each permitted digit quadruple with signed sum $\sigma$,
use every $w$ with $w\equiv\sigma\bmod b$ and every $0\le c<b$.
The child index before exchanging pairs is
$$
 a(w+cW-\sigma)/b\bmod W .
$$
Sum the corresponding child entries to give $A_c$.
All digit choices contribute with their actual multiplicity.
The right test requires $10^8 A_c\le261942026 V$ for both lifts.
NumPy uses signed 64-bit sums and products here, since
$10^8\cdot16(2^{32}-1)<2^{63}$ and
$261942026(2^{32}-1)<2^{63}$.

The left test uses arbitrary precision integers. Put
$U_c=\lceil\sqrt{10^{24}A_c^7}\rceil$ using integer square roots.
Test
$$
 (10^8)^7\left(\sum_c U_c\right)^2
 \le 10^{24}(267490555 V)^7 .
$$
This rounds upward, including exact zero at $A_c=0$.
Both tests include the zero coordinates.

For $x\ge1$ put $t=(x-1)/(x+1)$. Sum $2t^j/j$ over odd
$j$ through 39 and bound the remaining tail by
$2t^{41}/(41(1-t^2))$. The scalar checks use the upper
endpoints for the logs of three and the two growth factors
and the lower endpoint for the log of two. They keep these
rational bounds through the final substitution. With $b=3500000$
blocks per group the upper bound for $\gamma$ plus $2/(3b+2)$
is below $0.485938$.

The [proof](../_proof.md) gives the extension to longer words,
the separation argument and the conversion to counts. The
program cannot determine whether any infinite survivor exists.
