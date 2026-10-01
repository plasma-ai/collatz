---
name: library/barina_2020_convergence_verification/historical_verification_scope
desc: |
  Barina's unnumbered Section 5 historical report for positive starts below
  2^68, with descent semantics and the inclusive-endpoint consumer gap.
tags: []
sources: []
created: 2026-09-11T02:57:42Z
updated: 2026-09-11T04:25:44Z
---

# library/barina_2020_convergence_verification/historical_verification_scope

***

**Source.** David Barina, *Convergence verification of the Collatz problem*,
the eight-page manuscript/postprint held with
[[library/barina_2020_convergence_verification/_index|the source identity and version record]].
The historical statement is unnumbered prose in Section 5, “Performance
Evaluation”: the last paragraph of printed page 6 continues below Table 1 on
printed page 7 (file pages 6–7; zero-based PDF indices 5–6). Displays (1) and
(2) below label the map definitions, not a theorem asserting the finite bound.

**Read status: claims checked**, limited to the historical sentence and the
specific domain, map and stopping/convergence definitions listed below. The
page images were read clause by clause. This is an author extraction of a
reported computation, without proof verification, computation audit or
independent acceptance.

## Historical source statement

Section 5 reports that, from September 2019 to May 2020, the distributed
project using the paper's program verified the Collatz conjecture for all
numbers **below** $2^{68}$. The domain and conjecture are those of Sections 1
and 3: positive integer starts, with repeated application of the Collatz map
converging to the cycle passing through 1.

Thus the inspected report concerns each integer start $n$ with
$1 \le n < 2^{68}$. The upper endpoint is strict: $n=2^{68}$ is not included
in this sentence. Writing the integer range as $1 \le n \le 2^{68}-1$ is a
notation translation of that strict bound, not a further computation or an
extension of coverage. This historical report makes no claim here about a
later verification limit or a live project record.

## Maps and meaning of convergence

Section 1's first paragraph (first file page, without a printed numeral; PDF
index 0) gives the positive-integer domain and the cycle-through-1 meaning.
Section 3's opening on printed page 3 (file page 3; PDF index 2) restates them
and prints the ordinary map as display (1):

$$
C(n)=
\begin{cases}
3n+1,& n\text{ odd},\\
n/2,& n\text{ even}.
\end{cases}
$$

The source then notes that an odd branch has an even outcome, so the next
iteration takes the even branch, and introduces the modified formulation
in display (2):

$$
T(n)=
\begin{cases}
(3n+1)/2,& n\equiv 1\pmod 2,\\
n/2,& n\equiv 0\pmod 2.
\end{cases}
$$

These are the source's ordinary and shortcut conventions on positive integers.
“Converges” refers to entering the cycle through 1, rather than a numerical
limit of the sequence. The historical sentence reports verification of this
conjecture; it does not separately state a numbered theorem for $T$ or give a
per-start trace to 1. The displayed relation between the conventions is source
exposition, not an independently audited map-equivalence proof in this page.

## Per-start descent test and its limits

Section 2's opening paragraph on printed page 2 (file page 2; PDF index 1)
distinguishes two types of verification. The first computes Collatz iterates
starting at $n$ and stops once an iterate is strictly smaller than $n$; the
source calls this computing the **stopping time**, or **glide**. It says the
paper targets this first group. The second searches, among starts up to an
upper bound, for the highest number of iterates before reaching 1; the source
calls the steps to 1 the **total stopping time**, or **delay**.

Accordingly, the described per-start stopping certificate is a strict descent
below the original start. It is not a total-stopping-time computation or a
complete trace from that start to 1. The reported conclusion in Section 5 is
convergence for the whole finite range; that conclusion and the stopping
criterion must not be conflated.

The inspected definition paragraph does not specify a separate base-case rule
for $n=1$. No assertion that every positive start, including 1, has an iterate
below itself is extracted. Treatment of base cases, aggregation of descent
certificates, algorithm correctness and completeness of the reported range
have not been audited. A proof of the passage from descent certificates to
range-wide convergence is not supplied by this extraction.

## Conditional-consumer boundary

[[theory/g0_cycles/L46_records_are_rungs/_index|L46's T7 uses an inclusive finite-convergence premise]]
$H(V)$: every positive integer at most $V$ converges to 1 under its shortcut
map $T$. Its named historical choice $V=2^{68}$ includes the endpoint omitted
by the inspected source sentence. Using that exact $H(2^{68})$ therefore needs
a separate justification of endpoint convergence, as well as an explicit
identification of the source's convergence convention with the consumer's.
The source's display (2) gives the shortcut formula; no endpoint bridge is
proved here. Source statement coverage alone does not discharge the consumer's
inclusive hypothesis or independently certify the reported computation.

Keeping the source's strict range explicit avoids silently strengthening it.
Replacing a consumer parameter by $2^{68}-1$ would be a consumer change whose
numerical consequences are not assessed here. No conclusion about the survival
of L46's bounds under such a replacement is asserted.

[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4's later-floor provenance]]
and L46's later $2^{71}$ attribution concern a separate publication. The
[[library/barina_2025_improved_verification_limit/_index|separate 2025 source record]]
retains its own coverage and standing; this page extracts none of its statements
and supplies no $2^{71}$ floor.

## Exact coverage and unexamined warrant

| Inspected source location | Covered clauses |
| --- | --- |
| First file page, PDF index 0; no printed page numeral | Title and author; manuscript masthead and placeholders; FIT affiliation; Section 1 positive domain, ordinary map and cycle-through-1 convention. |
| Section 2, printed/file page 2, PDF index 1 | Descent below the start; stopping time/glide; distinction from total stopping time/delay; the author's first-group target. |
| Section 3, printed/file page 3, PDF index 2 | Positive domain and convergence convention; both parity branches of displays (1) and (2); source explanation introducing the modified map. |
| Section 5, printed/file page 6, PDF index 5, continued on printed/file page 7, PDF index 6 | Section label; distributed-project attribution; September 2019–May 2020 interval; all numbers below $2^{68}$, read with the positive domain. |

The statement's source warrant is the computational report at that Section 5
location, not an inspected mathematical proof. Algorithm derivations, sieve
arguments, implementation, work-unit checks, performance comparisons, Table 1,
path-record claims and the later publication are outside this reading coverage.
File pages 4, 5 and 8 were not inspected as images. References cited by the
definition paragraphs were not followed. The author-reading account above remains historical. The
[[library/barina_2020_convergence_verification/evidence/verify/historical_verification_scope/_index|attached independent record]]
reports a scoped historical source-statement and explicit-definition fidelity
PASS at revision `b8fdc81b0f4a0eb2a4965c50904598fde5388dec`. Its broader
permitted-page contextual exposure is recorded separately; it does not certify
the computation, endpoint/convention bridge, application, later publication or
tier. The new retention/status text is outside the reviewed pin and receives no
new verdict; source hypotheses and convention seams remain as stated.
