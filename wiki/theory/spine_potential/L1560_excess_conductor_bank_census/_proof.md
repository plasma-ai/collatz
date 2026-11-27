---
name: theory/spine_potential/L1560_excess_conductor_bank_census/_proof
desc: A shifted signed potential bounds banks, positivity bounds every improving source, and complete finite traces decide the retained stem comparison.
tags: []
sources: []
created: 2026-10-27T10:30:00Z
updated: 2026-10-27T10:30:00Z
---

# theory/spine_potential/L1560_excess_conductor_bank_census/_proof

***

## The signed bank and full guard

The two branch maps are \(F_0(x)=x/2\),
\(F_1(x)=(3x+1)/2\), and
\[
 F_U(x)=-5+\frac98(x+5).
\]
Negating the literal \(3x-1\) trajectory from \(M\) to 5 gives a literal
plus-three trajectory from \(-M\) to \(-5\). Its slope is
\(3^{2r}/2^{3r+d}\). Evaluating at \(-M\) and comparing slopes gives
\[
 F_a\bigl(2^d(n+5)-M\bigr)=F_{U^r}(n).             \tag{1}
\]
The right side is positive integral on the stated source cylinder.
Once \(d\geq0\) is shown below, the bank input is integral; endpoint
integrality forces all its prescribed parities, and a nonpositive
integer could not have a positive endpoint. Thus the bank is positive.

The inverse of \(h\) odd steps is
\[
 m+1=\frac{2^h(B+1)}{3^h}.                         \tag{2}
\]
The entire divisibility \(3^h\mid B+1\), not a low-order truncation, is
required. It gives an integral source and the same literal-word
argument proves positivity and all parities. Appending the remaining
\(U^{j-r}\) preserves the endpoint. The relative clock is
\(3^h/2^{h+d}\); the bank's loss \(2^d\) is included. A unit source
requires the additional check \(3\nmid m\).

## Bounds that make the census finite

Every positive minus-map ancestor of 5 is at least 5: the integers
1, 2, 3 and 4 all enter the other cycle through 1.
Put \(\Phi(M)=M-1\). An odd inverse step multiplies \(\Phi\) by
\(2/3\). An even inverse step gives \(2\Phi+1\leq(9/4)\Phi\),
since \(\Phi\geq4\). A word with \(2r\) odds and \(r+d\) evens
therefore satisfies
\[
 4\leq M-1
 \leq4(2/3)^{2r}(9/4)^{r+d}=4(9/4)^d.             \tag{3}
\]
In particular \(d\geq0\). At fixed \(d\), there are finitely many
possible \(M\). A deterministic signed path has only its first-entry
word to 5, followed by copies of \(110\); these loops do not change
\(d\). Thus for \(r\leq j\), the first-entry word has length
\(3r+d\leq3j+d\). This is a complete length bound, not a guessed
orbit stopping time.

For a source \(n\) with prefix \(U^j\), its endpoint \(y\) and clock \(A\)
satisfy
\[
 \frac yA=n+5-5(8/9)^j<n+5.
\]
Every improving head of clock \(k>A\) starts from an integer
\(m\leq y/k<n+5\), because its forward carry is nonnegative.
For the special stem (2), improvement and \(M\geq5\) give the sharper
\[
 m+1=\frac{2^{h+d}}{3^h}(n+5)
        -\frac{2^h(M-1)}{3^h}<n+5.
\]
Since \(m+1\) is a positive multiple of \(2^h\),
\[
 2^h<n+5,\qquad 2^{h+d}<3^h.                      \tag{4}
\]
Equations (3) and (4), and the first-entry length bound, make the
all-odd stem class finite and exhaustive at every fixed \(n\).

To locate this class in an arbitrary improving head, let its odd
excess over \(2j\) be \(h\). It is positive by
[[theory/spine_potential/L1554_all_length_capped_optimal_family/_index|the pure-period part of L1554]].
Cut immediately after the \(h\)-th odd step in the chronological head.
The remaining suffix has \(2j\) odd steps. Its inverse congruences
transfer to endpoint \(-5\), because the actual endpoint is
\(-5\bmod3^{2j}\). It therefore gives a signed bank, with any final
\(U\) loops removed. The preceding stem is unrestricted. It has zero
even symbols exactly when it is the all-odd stem of (2).

## Exact finite result

There are exactly 1000 unit sources \(n\leq12000\) congruent to
\(3\bmod8\). For each take the maximal \(j\geq1\) with
\(8^j\mid n+5\). The first enumeration applies (3)--(4) to all banks.
The second traces every positive unit source \(m\leq12004\), keeping
only \(m<n+5\) at each target. It requires every trace to complete
through the \(1,2\) cycle. All target endpoints lie outside that
cycle, so later cycle traversals cannot produce a missed head.
The source bound excludes every larger \(m\).

The evidence regenerates 471955 state visits. It finds 449 sources
with an all-odd improving stem and 494 with some improving head.
Exactly 45 sources separate the classes. The two enumerations
agree at every target on whether the minimum excess-stem even count
is zero. Four all-length minimum witnesses are:

| \(n\) | \(j\) | Endpoint | Minimum stem evens | A donor |
| ---: | ---: | ---: | ---: | ---: |
| 1435 | 1 | 1615 | 1 | 671 |
| 3379 | 1 | 3802 | 2 | 3163 |
| 1211 | 2 | 1534 | 4 | 671 |
| 8539 | 1 | 9607 | 7 | 6655 |

The retained fixtures include their full words and counts; the checker
replays them and compares with the complete source enumeration.
Each original source also has no improving unit head at time zero.

This finite theorem does not assert an unbounded even requirement or
coverage by unrestricted stems. The use of the negative cycle is an
exact affine identity for the native plus-three map. It is not a
convergence argument for the minus map, whose positive cycles remain
valid controls.
