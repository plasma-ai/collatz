---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/quotient_separators
desc: "Source-paid quotient residues, strict native repairs, and the ordinary terminal-base exception."
tags: []
sources: []
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/quotient_separators

For binary one-cut quotients, the source pays
\[
 2^{2t_j+1}u_{j+1}=3^{t_{j-1}+1}u_j+c,\qquad u_j\equiv-c\pmod3.
\]
The acyclic graph witness of
[[theory/g0_cycles/L12545_native_quotient_graph_obstruction/_index|L12545]]
is repaired by \(|u_{32}-u_{34}|/24<c\). The difference uses the
individually paid preceding-run divisions before its common ternary and
dyadic divisions. It is not a free division of a raw source difference.

## A complete pair bound can fail while a joint return survives

Strip all factors two and three from every nonzero quotient difference.
The retained three complete binary words have pair-minimum ratios in the
following exact rational intervals; the inequalities are checked with
integers, not inferred from a floating-point display.

| Input asset | Minimum divided by \(c\) | Actual repair |
| --- | --- | --- |
| quotient_graph_witness.json | \(0<d/c<1\) | positive subunit integer |
| quotient_cross_control_word.json | \(0<d/c<1\) | positive subunit integer |
| quotient_large_control_word.json | \(5<d/c<6\) | exponent-two row with error \(<2c\) |

The large word has \((K,A)=(15601,24727)\), 6475 quotients and
20959575 unordered pairs. The exact minimum uses cuts 6472 and 4,
source phases 15593 and 7, prior runs five and two, and valuations
\((v_2,v_3)=(3,6)\). Its first literal row has exponent two and
\(1<|S_c(d)-d|/c<2\). Thus the strict pair bound fails on this source,
while the joint literal-return alternative passes. This does not supply
a universal ordinary source law.

The exact pair algorithm groups pairs by their first differing ternary
digit and then their first differing binary digit. On such a pair of
classes, both valuations are fixed; the least positive difference is
found by keeping the last preceding element of each eligible opposite
class in sorted value order. Recursion covers pairs within each class.
Every distinct pair occurs at its unique first differing digits.
The implementation is calibrated against every pair on the smaller
input; no random sampling is used for the large minimum.

## Coupled source residues

The same complete source gives the finer identity
\[
 u_j\equiv c\gamma_j\pmod9,\qquad
 \gamma_j=\begin{cases}1,&t_{j-2}\ge1,\\-2,&t_{j-2}=0,\end{cases}
 \cdot2^{-2t_{j-1}-1}\pmod9.
\]
This follows by reducing the preceding quotient row modulo nine and
using \(u_{j-1}\equiv-c\pmod3\). It keeps two adjacent source levels.
For a modulus \(M\) coprime to native \(c\), let \(r\) be the least
positive residue of \(u_j/c\) modulo \(M\). A bound \(u_j<rc\)
would contradict ordinary integrality when \(c=1\). But selecting a
residue and size bound independently loses the same-source condition.
If additional information excludes the least representative, the next
allowed representative must be used. The evidence checks the coupled
mod-nine law and finite residue refinements without asserting a uniform
selection theorem.

## The terminal-base exception and stopping clocks

A minimal native source has \(\gcd(c,x_i)=1\) and \(\gcd(c,6)=1\).
Stripping powers two and three from \(x_i-c\), and then following
literal rows, preserves coprimality with \(c\). Hence an exit at most
\(c\) is strict when \(c>1\). At \(c=1\), that argument permits
endpoint one. The native strict exits therefore do not prove ordinary
strict exits or rule out all derived seeds terminating at one.

Even conditional convergence of every binary quotient does not give the
needed sign. Let \(\tau\) and \(\sigma\) be its actual odd stopping
length and total divisions, and \(q_j=3^{t_{j-1}}u_j\). The paid edge
\(S(q_j)=u_{j+1}\) yields
\[
 \sum_j(\tau(q_j)-\tau(u_j))=\#\{j\},\qquad
 \sum_j(\sigma(q_j)-\sigma(u_j))=A.
\]
These are compatible identities. One ternary multiplication has no
uniform actual-clock price: for \(k\equiv2\pmod3\),
\[
 u=(4^k-1)/3\equiv5\pmod6,\quad S(u)=1,\quad q=3u=2^{2k}-1,
\]
and its first \(2k-1\) rows have exponent one with
\(S^j(q)=3^j2^{2k-j}-1\). The finite instances \(k=2,5,8,11\)
reach one in 5, 20, 44 and 109 odd steps, respectively. Convergence of
all members of this family is neither needed nor asserted.

For a terminating integer define
\(\Lambda(n)=\sum\log(1+1/(3x))\) along its odd path. The actual
path \(15\to23\to35\to53\to5\) gives
\(\exp(\Lambda(15)-\Lambda(5))=256/243>1\).
Summing its exact recursion across the normalized source recovers the
source product identity, rather than a negative term. A repair must
control the coupled source and the endpoint one together.
