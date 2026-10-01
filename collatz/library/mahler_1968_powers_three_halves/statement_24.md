---
name: library/mahler_1968_powers_three_halves/statement_24
desc: |
  Mahler's numbered result (24): an eventual bound for the number of
  Z-numbers, with definition (1), confinement, and recurrence (2).
tags: []
sources: []
created: 2026-09-11T03:31:00Z
updated: 2026-09-11T09:38:03Z
---

# library/mahler_1968_powers_three_halves/statement_24

***

K. Mahler, *An unsolved problem on the powers of 3/2*, *Journal of the
Australian Mathematical Society* **8**, part 2 (1968), 313–321, numbered
result **(24)** on p. 321. The [held journal reprint](mahler_1968_powers_three_halves.pdf)
contains an unnumbered cover followed by the article. The printed label is
`(24)`, not “Theorem 24”; `statement_24.md` retains that numbered result
rather than assigning an unnumbered-result filename.

## Definition (1) and notation

On the opening page, Mahler takes a positive real number $\alpha$. For
every integer $n\geq 0$, write

$$
\alpha\left(\frac32\right)^n=g_n+r_n,
\qquad
g_n=\left\lfloor\alpha\left(\frac32\right)^n\right\rfloor,
\qquad 0\leq r_n<1.
$$

The floor notation here replaces the source's square brackets, which it
defines as the largest integer not greater than the argument. Thus $g_n$
is the integral part and $r_n$ the fractional part. Definition **(1)**
calls $\alpha$ a **Z-number** when

$$
0\leq r_n<\frac12\qquad\text{for every integer }n\geq0.
\tag{1}
$$

The condition includes $n=0$, includes the lower endpoint, and excludes
$1/2$. Positivity of $\alpha$ is part of the setup; zero is not added to
the defined class by a later displayed lower bound.

## Numbered result (24)

Mahler states that, for sufficiently large $x$, there are at most
$x^{0.7}$ Z-numbers satisfying

$$
0\leq\alpha\leq x.
$$

This counts the real numbers $\alpha$ that meet definition (1), with the
inclusive upper endpoint shown. It is not stated as a count of all integer
seeds, integral parts, or admissible finite words.

**Parameter convention.** The sentence introducing $x$ on p. 321 calls it
a sufficiently large positive integer. Result (24) itself says “For
sufficiently large $x$” without restating that domain. Retaining that
context, a precise formulation is: there exists a threshold $X$ such that,
for every positive integer $x\geq X$,

$$
\#\{\alpha>0:\alpha\text{ is a Z-number and }\alpha\leq x\}
\leq x^{0.7}.
$$

The coefficient in the printed bound is $1$; the exponent is $0.7$.
No numerical threshold is supplied in the selected statement or its
parameter sentence. An $O(x^{0.7})$ summary, with $x$ tending to infinity
through positive integers, suppresses that coefficient. Neither the
eventual qualifier nor the parameter convention should be lost in a
citation. An extension to other $x$ is not part of this transcription.

## Recurrence (2) under Z-number confinement

Section 1 assumes that $\alpha$ is a Z-number, so every $r_n$ lies in
$J=[0,1/2)$. For every integer $n\geq0$, the source defines

$$
\varepsilon_n=
\begin{cases}
0,&g_n\text{ even},\\
1,&g_n\text{ odd},
\end{cases}
$$

and displays the paired recurrence

$$
g_{n+1}=\frac32g_n+\frac12\varepsilon_n,
\qquad
r_{n+1}=\frac32r_n-\frac12\varepsilon_n.
\tag{2}
$$

On the same page it also defines $\varepsilon_n$ by

$$
\varepsilon_n=
\begin{cases}
0,&0\leq r_n<1/3,\\
1,&1/3\leq r_n<1/2.
\end{cases}
$$

Thus (2), with its parity definition, supplies the integer update
$3g_n/2$ for even $g_n$ and $(3g_n+1)/2$ for odd $g_n$. This is a
notation-level restatement of the displayed recurrence under its
Z-number hypothesis. It does not assert that an arbitrary starting
integer admits a positive real $\alpha$ whose fractional parts remain
confined for every $n$.

## Source locations and reading coverage

| Material | Journal page | PDF page (one-based) | PDF index (zero-based) |
| --- | --- | --- | --- |
| Definition (1), floor/fractional-part notation, section 1 hypothesis | 313 | 2 | 1 |
| Recurrence (2), parity definition and fractional subintervals | 314 | 3 | 2 |
| Result (24) and nearby positive-integer $x$ convention | 321 | 10 | 9 |

The opening-page image has no visible journal-page numeral; its p. 313
identification follows from the cover's 313–321 range and the next
image's printed 314. The other two page numerals are visible. The
[source digest](_index.md) records the held version and cover details.

**Historical author read status: claims checked for the listed material only.** The stated
domains, quantifiers, endpoints, coefficient, exponent, labels and
recurrences were compared clause by clause with source page images.
This is author statement reading, not independent source-fidelity review
or proof verification. No alternate edition or erratum was compared.

**Independent source-statement review.** The [retained focused review](evidence/verify/statement_24/_index.md)
reports PASS for literal numbered (24), the necessary explicit (1)/(2)
definitions and conventions, supported locators, and the selected
source-facing qualifications. Its full-page contextual reading covered
PDF pages 1, 2, 3 and 10. Source proof text, cases and adjacent unselected
results on those pages were read as context, not verified or used to
supply proof-derived definition closure.

The source's opening “positive number” wording and this extraction's
“positive real” and floor notation are distinguished in that report.
The positive-integer $x$ convention and inferred-versus-observed journal
locators are retained. The algebraic gloss at lines 110–112 of the exact
reviewed source and the Big-O implication at lines 73–74 were read but
not assessed; neither supplies required definition closure. Those line
coordinates refer to the reviewed version identified in the retained
record. PDF page 10's prior mid-argument antecedent and reference to (23)
remain unresolved context, not support for the verdict. No proof,
threshold, recurrence consequence, entropy, arbitrary integer-seed
realization, ghost/Collatz application or tier is verified.

**Proof pointer and limit.** The source's argument immediately precedes
(24) and ends on p. 321. Its full span has not been inventoried here and
its argument has not been checked. The counting proof, entropy
interpretations and other numbered results are outside this extraction.

## Consumer scope

The [[research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|sparse-decoupling lead's Mahler comparison]]
uses a counting calibration and an integer-part map through later
sources. Definition (1), recurrence (2), and result (24) provide primary
statement references for that comparison. Turning the count of real
Z-numbers into the consumer's integer-seed interpretation, or identifying
its ghost with a realizable confined orbit, requires additional
justification not supplied by this extraction. No later-source
comparison or consumer proof is verified here.

**Import structure only; never export into Mahler's Z-number problem.**
