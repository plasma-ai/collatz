---
name: knight_2026_high_cycles/theorem_5_4
desc: |
  Knight's Theorem 5.4: the printed high-cycle exclusion, its fixed-length
  and odd-term-count definitions, its adjacent-swap proof mechanism, and the
  trivial-cycle boundary at (2, 1).
tags: []
sources: []
created: 2026-09-11T00:00:00Z
updated: 2026-10-31T21:29:19Z
---

# knight_2026_high_cycles/theorem_5_4

***

Kevin Knight, *Collatz High Cycles Do Not Exist*, [HAL
hal-04261183v1](https://hal.science/hal-04261183v1), paper dated 23 September
2023, deposited 26 October 2023. The [[knight_2026_high_cycles/_index|source
digest records the held version and reading limits]]. All locations below refer
to that preprint, not the journal edition. PDF indices are zero-based; file
pages are one-based.

## Printed statement and standing

On printed page 8, PDF index 8, file page 9:

> **Theorem 5.4 (Main result).** No high cycle consists of integers.

This is the source's literal statement. The theorem line contains no explicit
parameter bounds or nontrivial-cycle exception. Its surrounding definitions
concern positive rational cycles, as detailed below. It must not be read here
as an exclusion of negative cycles or as a theorem about a corpus-defined
class of balanced or Christoffel words.

**Read status: claims checked**, limited to the displayed statement and the
listed definitions. The displayed statement and the listed definitions were
compared against page images. The trivial-cycle boundary is the exception
\((k,x)=(2,1)\) computed below; the correspondence to L375's
balanced-necklace terminology remains unresolved. No complete, unqualified
theorem import or blanket claims-checked status is asserted.

The proof follows the statement on printed page 8 (PDF index 8, file page
9). It was read on the page images for the comparison recorded under Proof
mechanism. It was not verified, and the results it cites were not checked
against their sources.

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
the source it cites were not examined. Equation (2.2) on the same page
names its numerator
\(g(\mathbf v)=\sum_{i=0}^{x-1}2^{d_i(\mathbf v)}3^{x-i-1}\).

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
The opening sentence of printed page 6 (PDF index 6, file page 7) calls
\(\mathbf v_h\) the well-known (upper) Christoffel word, citing Berstel et
al. [3]; that identification is the source's, and no equivalence with the
corpus's balanced-necklace formulation is drawn from it here.

## Proof mechanism

Section 5 opens on printed page 7 (PDF index 7, file page 8) with two cited
facts about \(\mathbf v_h\). Theorem 5.1, credited to Cohn, says that its
reverse \(\mathbf v_h^R\) is one of its rotations. Theorem 5.2, credited to
Berstel et al., says that an aperiodic \(\mathbf v_h\) has the form
\(1\mathbf u0\) with reverse \(0\mathbf u1\). Through \(g\) the source
writes \(f(\mathbf v_h)=(2g(\mathbf u)+3^{x-1})/(2^k-3^x)\) and
\(f(\mathbf v_h^R)=(6g(\mathbf u)+2^{k-1})/(2^k-3^x)\) (printed page 8).

The proof takes both values as members of the high cycle, citing Theorems
4.7 and 5.1. It observes that if both are integers, so is
\(3f(\mathbf v_h)-f(\mathbf v_h^R)+1=2^{k-1}/(2^k-3^x)\), and it rules this
out on the ground that \(2^{k-1}\) has no odd divisor. The two vectors are
rotations that differ by exchanging one cyclically adjacent pair of
letters. The paragraph after Example 5.5 gives the argument with a plain
difference. Left-rotating both vectors by one place gives \(\mathbf u01\)
and \(\mathbf u10\), whose members differ by \(2^{k-2}/(2^k-3^x)\); at
\((k,x)=(8,5)\) these members are \(485/13\) and \(421/13\). Neither
argument excludes the denominator one, which for \(x\ge1\) occurs only at
\((k,x)=(2,1)\), the boundary computed below.

The material summarized in this section was read on the page images of
printed pages 3, 7 and 8 for the comparison with L2636 below. The proof is
recorded here, not verified. Theorem 4.7 was not read, and Theorems 5.1 and
5.2 were read only as stated, without their sources.

## Boundary and consumer questions

The introduction explicitly recognizes \(1\to2\to1\). When reporting
the circuit exclusion, it gives the exception \((k,x)=(2,1)\) across
printed pages 2–3. Theorem 5.4's statement line, by contrast, does not
express a nontrivial-cycle qualifier or an exceptional parameter pair.
The definitions above settle the boundary case: at \((k,x)=(2,1)\) the
parity vectors \(10\) and \(01\) give \(f=1\) and \(f=2\) by (2.1),
so the only such cycle is \(1\to2\to1\), which is then both the circuit
and the high cycle, and it consists of integers. Read literally, the
statement line fails at that pair; an import carries the exception
\((k,x)=(2,1)\) that the source states for circuits. The quotation above
stays as printed.

[[../wiki/theory/g0_cycles/L375_c1_kernel/_index|L375's prior-art comparison]]
cites Theorem 5.4 for the statement that no high cycle consists of
integers and records that its correspondence with a positive-cycle
balanced-necklace exclusion at eligible abelianization has not been
established. Matching that description to the source requires identifying
its objects with the high cycles defined at fixed \((k,x)\), including the
positivity, period, and boundary conventions. That correspondence remains
unestablished here. The link records the source of
the comparison, not a proof dependency, a novelty judgment, or a new
equivalence. Reading L375 was limited to its prior-art paragraph.

[[../wiki/theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|L2636's prior-art paragraph, which compares its non-integrality step with this proof]]
reads the vectors as gaps with \(k=A\) and \(x=K\). Then the ones of
Definition 4.1 sit at the prefix sums of that card's intercept-0 exponent
word, and \(g\) of Equation (2.2) is its carry \(\rho_e\). The card swaps
the adjacent letters \((1,2)\) and \((2,1)\) at the front of its exponent
word, and the remark swaps the last two letters of its parity vector, so
the card's carries differ by \(2\cdot3^{K-2}\) where the source's
numerators differ by \(2^{k-2}\). The link records a prior-art comparison
of words and numerators, not a proof dependency, and it leaves the L375
correspondence question above as stated.

## Exact source coverage

The page images support the following retained material; a page number in
this table does not imply a full-page statement or proof audit.

| Printed location | PDF index / file page | Inspected coverage |
| --- | --- | --- |
| HAL cover | 0 / 1 | Title, author, version URL, submission date; identity only. |
| Page 1 | 1 / 2 | Title/date, abstract, shortcut map; introductory page image inspected. |
| Page 2 | 2 / 3 | Cycle and rational example, fixed-\((k,x)\) ordering, circuit/high-cycle definitions, beginning of circuit exception. |
| Page 3 | 3 / 4 | Introduction continuation, parity convention, (2.1) and positivity paragraph, (2.2), rotation and aperiodic-vector paragraphs. |
| Page 4 | 4 / 5 | Opening circuit-vector definition and its displayed specialization of (2.1). |
| Page 5 | 5 / 6 | Section 4 heading, Definition 4.1 and adjacent Example 4.2. |
| Page 6 | 6 / 7 | Opening sentence naming \(\mathbf v_h\) the (upper) Christoffel word; identification only. |
| Page 7 | 7 / 8 | Section 5 opening, Theorems 5.1 and 5.2 as stated, Example 5.3 and the paragraph introducing the \(g(\mathbf u)\) expressions. |
| Page 8 | 8 / 9 | The \(g(\mathbf u)\) expressions, Theorem 5.4 heading, statement and proof, Example 5.5 and the paragraph after it; the proof read, not verified. |

Eight distinct content pages and the identity cover were inspected; pages
3–8 only in selected regions. Lemma 3.3, every proof argument other than
that of Theorem 5.4, and the intervening characterization results are
outside this extraction; the proof of Theorem 5.4 was read and not
verified. The separate Lemma 3.3 reading has exactly the scope described
by the source digest. The journal edition and any differences in its
statements or numbering remain unexamined.
