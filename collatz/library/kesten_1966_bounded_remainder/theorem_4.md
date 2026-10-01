---
name: library/kesten_1966_bounded_remainder/theorem_4
desc: |
  Kesten's Theorem 4: bounded remainder for a nonempty proper half-open
  interval, with the original counting convention and rotation domain.
tags: []
sources: []
created: 2026-09-11T00:00:00Z
updated: 2026-09-11T03:38:41Z
---

# library/kesten_1966_bounded_remainder/theorem_4

***

Harry Kesten, *On a conjecture of Erdos and Szusz related to uniform
distribution mod 1*, *Acta Arithmetica* 12 (1966), 193–212. The statement is
**Theorem 4 in the introduction, p. 193**, with definitions immediately above
it and equations (1.1) and (1.2), in the
[[library/kesten_1966_bounded_remainder/kesten_1966_bounded_remainder.pdf|held journal scan]].
This is the right half of PDF page 1 (zero-based index 0); the opening page's
journal number is inferred from its position immediately before p. 194.
The [[library/kesten_1966_bounded_remainder/_index|source digest]] records the
holding's byte identity and the limits of the source reading.

## Definitions and source statement

The introduction takes \(\xi\in[0,1]\) and \(0\le a<b\le1\).
Braces denote fractional part. Its counting function is

\[
N(M,\xi,a,b)
=\#\{k\in\mathbb Z:1\le k\le M,\ a\le\{k\xi\}<b\}.
\]

Thus the interval is \([a,b)\), including its left endpoint and excluding
its right endpoint. The sampled orbit is \(\{k\xi\}\), starting at
\(k=1\); there is no additional initial-phase parameter in this definition.
Equation (1.1) defines

\[
R(M,\xi,a,b)=N(M,\xi,a,b)-M(b-a).
\tag{1.1}
\]

**Theorem 4.** For \(0\le a<b\le1\), \(b-a<1\), and fixed
\(\xi\in[0,1]\), the remainder \(R(M,\xi,a,b)\) is bounded in
\(M\) if and only if

\[
b-a=\{j\xi\}\qquad\text{for some }j\in\mathbb Z.
\tag{1.2}
\]

The rotation domain is inherited from the introduction. **Irrationality is
not a hypothesis of this statement:** footnote (1) on the same page expressly
includes rational \(\xi\) as a trivial case of Theorem 4. The restrictions
exclude both empty intervals and the full interval \([0,1)\). The integer
\(j\) is not restricted to positive values.

Both directions are printed: (1.2) suffices for boundedness, and boundedness
requires (1.2). The paragraph immediately following the statement credits
earlier sufficiency to references [6] and [10] and identifies necessity as
confirming the conjecture of Erdos and Szusz [2]. Those references and the
arguments for either direction have not been inspected.

## Quantifiers and notation conventions

Boundedness is for a fixed interval and fixed rotation as the counting horizon
varies. In the usual positive-integer counting-horizon notation it reads

\[
\exists C=C(\xi,a,b)<\infty\quad
\forall M\in\mathbb Z_{\ge1},\qquad
|R(M,\xi,a,b)|\le C.
\]

This display makes the boundedness quantifiers explicit; it is not a second
numbered formula from the source. The opening page says “bounded in M” and
specifies integer counting indices \(k\), but does not separately declare
the domain of \(M\). The positive-integer horizon above is an explicit
counting convention of this extraction. No separate real-horizon formulation
has been extracted. No numerical bound or bound uniform in \(a,b,\xi\),
or an independently varying phase, is asserted by the printed statement.

For a length \(\ell\) in the source range \(0<\ell<1\), the notation
\(\ell=\{j\xi\}\) for some integer \(j\) can be written
\(\ell\in\mathbb Z+\xi\mathbb Z\). This is a notation translation
within that length range; it does not remove the source's endpoint or
proper-interval hypotheses.

## Interface to L346

[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346's Proposition J7]]
names two-boundary interval coding with \(c\notin\mathbb Z+\alpha\mathbb Z\)
and cites Kesten's bounded-remainder characterization. The source digest
records the proposed interval \([1-c,1)\). The following table distinguishes
that dictionary from the consumer obligations not established by the inspected
J7 setting and source-import passage.

| Feature | Source convention | Consumer interface and limitation |
| --- | --- | --- |
| Rotation | Fixed \(\xi\in[0,1]\); rational values included. | The dictionary is \(\xi=\alpha\). The inspected consumer excerpts do not specify the range or irrationality of \(\alpha\). |
| Interval | \([a,b)\), \(0\le a<b\le1\), \(b-a<1\). | The digest's choice \(a=1-c,b=1\) has length \(c\) and needs \(0<c<1\). The excerpts name two-boundary coding but do not supply these endpoints or this range. |
| Lattice test | Length equals \(\{j\xi\}\) for some integer \(j\). | For a length \(0<c<1\), the matching lattice notation is \(c\in\mathbb Z+\alpha\mathbb Z\); J7 names its negation. |
| Sampling | Integer indices \(1\le k\le M\) and orbit \(\{k\xi\}\). | Matching any different index origin or initial phase requires an explicit convention bridge. No arbitrary-phase statement is quoted here. |
| Discrepancy | Count minus \(M(b-a)\), bounded in the counting horizon for fixed parameters. | A uniform bound over factors, phases, or parameters is not supplied by this transcription. |
| Intended use | The necessity direction is part of Theorem 4. | The inference used to place J7's words outside a balanced stratum, and the balanced-word kill itself, have not been examined or proved here. |

## Reading coverage and proof limitation

The following reading history records the original author check. The retained
independent review below has its own, separately disclosed source exposure.

Read status: **claims checked for the stated opening-page packet only**.
The page image was compared clause by clause for the introduction's domains,
fractional-part and counting definitions, endpoint inequalities, (1.1), both
directions of Theorem 4 and (1.2), and footnote (1)'s rational case. The
post-statement attribution paragraph was also read. These are author checks,
not independent acceptance.

The statement uses the definitions immediately preceding it, with no additional
lemma imported into this extraction. This does not assess its proof
dependencies. The theorem's proof location beyond the introductory statement
has not been located in the inspected packet; continued-fraction material,
proofs, and cited sources remain unread. No proof is verified. No erratum or
alternate version has been inspected. The L346 application and the convention
bridges listed above remain outside the source-statement coverage.

## Retained independent source-statement review

The [[library/kesten_1966_bounded_remainder/evidence/verify/theorem_4/_index|retained independent source-statement review]] returned **scoped PASS** for
the original literal Theorem 4 statement, its explicit opening definitions,
endpoint and rational-domain qualifications, immediate attribution, qualified
locations, and the disclosed application limits. Its frozen subject includes
this page's explicit positive-integer counting convention; the review does not
promote that convention to a separately printed domain for M.

This is distinct from the historical author reading above. The examiner reports
full-sheet context on PDF pages 1, 2, and 11 plus the page-1 right crop, including
neighboring statement and proof text, with no proof or other-result assessment.
The original report preserves all four coverage categories. It verifies no
source proof, broader counting horizon, phase/index bridge, uniform bound,
balanced-word application, historical attribution truth, claim standing or tier.
The decision remains attached to the original page and exact consumer excerpts;
these filing notes are not part of that independently examined subject.
