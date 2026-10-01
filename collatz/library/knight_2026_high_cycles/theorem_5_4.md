---
name: library/knight_2026_high_cycles/theorem_5_4
desc: |
  Knight's Theorem 5.4: the printed high-cycle exclusion, its fixed-length
  and odd-term-count definitions, and unresolved boundary qualifications.
tags: []
sources: []
created: 2026-09-11T00:00:00Z
updated: 2026-09-11T09:57:33Z
---

# library/knight_2026_high_cycles/theorem_5_4

***

Kevin Knight, *Collatz High Cycles Do Not Exist*,
[HAL hal-04261183v1](https://hal.science/hal-04261183v1), paper dated
23 September 2023, deposited 26 October 2023. The
[[library/knight_2026_high_cycles/_index|source digest records the held version and reading limits]].
All locations below refer to that preprint, not the journal edition.
PDF indices are zero-based; file pages are one-based.

## Printed statement and standing

On printed page 8, PDF index 8, file page 9:

> **Theorem 5.4 (Main result).** No high cycle consists of integers.

This is the source's literal statement. The theorem line contains no explicit
parameter bounds or nontrivial-cycle exception. Its surrounding definitions
concern positive rational cycles, as detailed below. It must not be read here
as an exclusion of negative cycles or as a theorem about a corpus-defined
class of balanced or Christoffel words.

**Read status: claims checked**, limited to the displayed statement and the
listed definitions; the proof is unread. The displayed statement and the
listed definitions were compared against page images. The trivial-cycle
boundary and the correspondence to the corpus terminology remain unresolved.
No complete, unqualified theorem import or blanket claims-checked status is
asserted.

The proof begins immediately after the statement on printed page 8
(PDF index 8). Only its heading was inspected for this location; its argument
and proof dependencies were not read or verified.

## Map, cycles, and the fixed parameters

Printed page 1 (PDF index 1, file page 2) defines the shortcut map

$$
T(n)=
\begin{cases}
(3n+1)/2, & \text{if }n\text{ is odd},\\
n/2, & \text{otherwise}.
\end{cases}
$$

Printed page 2 (PDF index 2, file page 3) describes a cycle of length
\(i\), starting at a positive integer \(n\), by \(T^i(n)=n\). It names
\(1\to2\to1\) as the trivial cycle, then also considers cycles with
rational values. The rational example determines oddness from a term's
numerator. That passage illustrates the extension; it does not supply a
general fraction-normalization convention for rational parity.

For the ordering on the same page, **both** \(k\), the cycle length, and
\(x\), the number of odd terms, are fixed. The source lets \(S\) consist
of the smallest members of those cycles. Its **circuit** contains the
lowest member of \(S\); its **high cycle** contains the highest member of
\(S\). Thus the ordering compares cycle minima at the same pair
\((k,x)\). The abstract mentions only the odd-term count, whereas this
definition explicitly fixes length as well.

This definition does not assert that the cycle lengths are the numbers of
odd terms, nor that only odd terms are iterated. The length is counted under
the displayed shortcut map. The introductory condition \(T^i(n)=n\)
does not itself demand the least return time; the source's subsequent
restriction to aperiodic parity vectors is recorded next.

## Parity and positivity conventions

Printed page 3 (PDF index 3, file page 4) associates a unique parity vector
with a cycle member: it records even terms by \(0\) and odd terms by \(1\) over
\(k\) iterations. For the zero-based positions of its \(x\) ones, written
\(d_0(\mathbf v)<\cdots<d_{x-1}(\mathbf v)\), Equation (2.1) gives the
associated cycle member as

$$
f(\mathbf v)=
\frac{\displaystyle\sum_{i=0}^{x-1}
2^{d_i(\mathbf v)}3^{x-i-1}}{2^k-3^x}.
$$

The text immediately following (2.1) restricts attention to cycles with
**positive terms** and requires the denominator to be positive, stating
\(k>x\log_2 3\). These are the source's conventions accompanying the
formula, not an extension of Theorem 5.4 to either sign. Equation (2.1) is
transcribed for that definition and sign restriction; its derivation and
the source it cites were not examined.

Later on page 3, the source notes that rotations of a parity vector give
other terms in the same rational cycle. It then restricts to **aperiodic
parity vectors**, illustrating removal of a repeated traversal of a shorter
cycle. This records the source's reduction convention; no independent
period-reduction theorem is established here.

Two further printed definitions specify the source's vectors:

- At the opening of section 3, printed page 4 (PDF index 4, file page 5),
  \(\mathbf v_c=1^x0^{k-x}\) is associated with the smallest member of
  the \((k,x)\)-circuit.
- **Definition 4.1**, printed page 5 (PDF index 5, file page 6), defines
  \(\mathbf v_h\) as a \((k,x)\)-parity vector with ones indexed by
  \(d_i(\mathbf v)=\lfloor (k/x)i\rfloor\), for
  \(0\le i\le x-1\). The displayed left-hand argument is
  \(\mathbf v\) in the print, although the vector being defined is
  \(\mathbf v_h\).

The ordering definition on page 2 is the meaning of high cycle used here.
Definition 4.1 is retained with its own label; the later characterization
results connecting its vector to that ordering have not been extracted.
No equivalence with a balanced-word or Christoffel formulation is inferred
from the floor formula.

## Boundary and consumer questions

The introduction explicitly recognizes \(1\to2\to1\). When reporting
the circuit exclusion, it gives the exception \((k,x)=(2,1)\) across
printed pages 2–3. Theorem 5.4's statement line, by contrast, does not
express a nontrivial-cycle qualifier or an exceptional parameter pair.
The inspected definitions do not settle how that boundary is intended in
the printed high-cycle exclusion. This extraction neither inserts an
exception into the quotation nor declares the theorem refuted.

[[theory/g0_cycles/L375_c1_kernel/_index|L375's prior-art comparison]]
attributes a “positive-cycle balanced-necklace exclusion at the eligible
abelianization” to Knight. Matching that description to the source requires
identifying its objects with the high cycles defined at fixed \((k,x)\),
including the positivity, period, and boundary conventions. That
correspondence remains unestablished here. The link records the source of
the comparison, not a proof dependency, a novelty judgment, or a new
equivalence. Reading L375 was limited to its prior-art paragraph.

## Exact source coverage

The page images support the following retained material; a page number in
this table does not imply a full-page statement or proof audit.

| Printed location | PDF index / file page | Inspected coverage |
| --- | --- | --- |
| HAL cover | 0 / 1 | Title, author, version URL, submission date; identity only. |
| Page 1 | 1 / 2 | Title/date, abstract, shortcut map; introductory page image inspected. |
| Page 2 | 2 / 3 | Cycle and rational example, fixed-\((k,x)\) ordering, circuit/high-cycle definitions, beginning of circuit exception. |
| Page 3 | 3 / 4 | Introduction continuation, parity convention, (2.1) and positivity paragraph, rotation and aperiodic-vector paragraphs. |
| Page 4 | 4 / 5 | Opening circuit-vector definition and its displayed specialization of (2.1). |
| Page 5 | 5 / 6 | Section 4 heading, Definition 4.1 and adjacent Example 4.2. |
| Page 8 | 8 / 9 | Theorem 5.4 heading and statement; proof-heading word only. |

Six distinct content pages and the identity cover were inspected; pages
3–5 and 8 only in selected regions. Lemma 3.3, all proof arguments, and the
intervening characterization results are outside this extraction. The
previously recorded, separate Lemma 3.3 reading retains exactly the scope
described by the source digest. The journal edition and any differences
in its statements or numbering remain unexamined.
