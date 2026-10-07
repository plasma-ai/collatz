---
name: kontorovich_lagarias_2009_stochastic_models/rrw_statement_locators
desc: |
  Page locators for the Section 4 RRW statements in the held
  Kontorovich–Lagarias survey (Definitions 2.4–2.5, the RRW model,
  Theorems 4.1–4.4 and the two-segment prediction), each restated in the
  corpus's words with only its defining formula quoted, and the open
  construction and application dependencies.
tags: []
sources: []
created: 2026-09-13T00:00:00Z
updated: 2026-10-07T19:30:59Z
---

# kontorovich_lagarias_2009_stochastic_models/rrw_statement_locators

***

This is an author-recorded source account of Alex V. Kontorovich and Jeffrey C.
Lagarias, *Stochastic Models for the 3x + 1 and 5x + 1 Problems*, held
arXiv:0910.1944v1, arXiv strip dated 11 October 2009, document dated 7 October
2009. The [[kontorovich_lagarias_2009_stochastic_models/_index|source
card identifies the unchanged PDF and preserves the earlier reading record]].
The held copy has 66 file pages; the selected visible page labels agree with
one-based file pages 1, 10, and 23–26. No equivalence with the pagination of the
separately attributed AMS 2010 publication is assumed.

Each item below gives the file/visible page and the printed label of a
statement and restates it in this account's words; only the defining formula
of each item is quoted, with its printed display number where one is printed.
The source text itself is read from the held PDF. Numbers and formulas are the
source's, not endorsed model predictions; only the two-segment slopes are
recomputed, below.

## Selected definitions and model notation

### Definitions 2.4 and 2.5

File/visible page 10. Definition 2.4, display (2.9), defines the scaled total
stopping time of the $3x+1$ function for $n\geq1$ as the ratio

$$
\gamma_\infty(n):=\frac{\sigma_\infty(n)}{\log n}.
\tag{2.9}
$$

Definition 2.5, display (2.10), defines the $3x+1$ scaled stopping constant
$\gamma=\gamma_3$ as the limsup of $\gamma_\infty(n)$ as $n\to\infty$.

The printed $n\geq1$ boundary in Definition 2.4 is retained without adding an
endpoint convention. These definitions use $\sigma_\infty(n)$; its underlying
definition is not explicit in the selected regions.

### Section 4 attribution and Section 4.1 model paragraph

File/visible page 23, Section 4 ("$3x+1$ Forward Iteration: Large Deviations
and Extremal Trajectories"). Its opening sentence credits the stochastic
models of extreme trajectories under the $3x+1$ map $T(n)$ to Lagarias and
Weiss, the survey's reference [23].

File/visible page 23, Section 4.1 ("$3X+1$ Repeated Random Walk Model"). The
model paragraph defines the $3x+1$ RRW model of Lagarias and Weiss: for each
integer $n\geq1$, one $3x+1$ biased random walk model trial
$\{Z_{k,n}:k\geq0\}$ is run independently from the deterministic start
$Z_{0,n}=\log n$, and the model data is the countable family, display (4.1),

$$
\omega:=\{Z_{k,n}:n\geq1,\ k\geq0\},
\tag{4.1}
$$

in which only the starting points are deterministic; the model's total
stopping times and maximum excursion values are functions of $\omega$.

This records the model's printed independence language; it does not validate
independence or supply the underlying single-walk construction.

### Section 4.2 statistics and attribution

File/visible page 23, Section 4.2 ("$3x+1$ RRW Model Prediction: Extremal Total
Stopping Times"); its two displays are unnumbered. The paragraph introduces the
model analogs of (2.9) and (2.10): a trial $\omega$ yields the sequence of
total stopping time random variables $S_\infty(n)$, $n\geq1$, each computed
from the individual random walk $\mathcal R_n$; the scaled statistics
$S_\infty(n)/\log n$ are formed for $n\geq2$, and their limsup

$$
\gamma(\omega):=\limsup_{n\to\infty}\frac{S_\infty(n)}{\log n}
$$

is the stochastic analog of $\gamma$. The paragraph closes by attributing
the asymptotic limiting behavior of this statistic to Lagarias and Weiss
[23, Theorem 2.1].

The page names $\mathcal R_n$ and refers to computing $S_\infty(n)$ from it;
it does not give their underlying walk and stopping-time construction in this
selected text. The source's reference is retained as a dependency, not expanded
into a definition from elsewhere.

## Theorem 4.1

File/visible page 24, Section 4.2, Theorem 4.1 ("$3x+1$ RRW Scaled Stopping
Time Constant"), displays (4.2)–(4.4); attributed on page 23 to
Lagarias–Weiss [23, Theorem 2.1]. Statement: in the $3x+1$ RRW model, almost
surely $\gamma(\omega)$ above is finite and equals
$\gamma_{RRW}\approx41.677647$, the only root
$\gamma>(\tfrac12\log\tfrac43)^{-1}\approx6.952$ of

$$
\gamma\,g\left(\frac1\gamma\right)=1.
\tag{4.2}
$$

Display (4.3) is the rate function
$g(a):=\sup_{\theta\in\mathbb R}(\theta a-\log M_{RRW}(\theta))$ and
display (4.4) the walk's moment generating function
$M_{RRW}(\theta):=\tfrac12(2^\theta+(\tfrac23)^\theta)$.

## Theorem 4.2

File/visible page 24, Section 4.2, Theorem 4.2 ("$3x+1$ RRW Scaled Stopping
Time Distribution"), displays (4.5)–(4.7); the sentence between Theorems 4.1
and 4.2 attributes it to Lagarias–Weiss [23, Theorem 2.2] as a count of how
many $n$ come near the extremal constant. Statement:
for the $3x+1$ RRW model and any constant $\alpha$ in the range
$(\tfrac12\log\tfrac43)^{-1}<\alpha<\gamma_{RRW}$, display (4.5), the
expected number of $n\leq x$ with $S_\infty(n)/\log n\geq\alpha$ is at most

$$
\left(1-\alpha\,g\left(\frac1\alpha\right)\right)^{-1}
x^{1-\alpha g(1/\alpha)},
\tag{4.6}
$$

and, in the reverse direction, for any $\epsilon>0$ the same expected value is
at least $x^{1-\alpha g(1/\alpha)-\epsilon}$ for all sufficiently large
$x\geq x_0(\epsilon)$, display (4.7). The statement ends before the paragraph
beginning "This theorem says".

## Section 4.3 maximum-excursion statistic

File/visible page 25, Section 4.3 ("$3x+1$ RRW Model Prediction: Maximum
Excursion Constant"), one unnumbered display. The paragraph defines the
single-trial statistic corresponding to the maximum excursion value,

$$
t(n;\omega):=\sup(e^{Z_{k,n}}:k\geq0),
$$

and attributes the model's extremal behavior for it to [23, Theorem 2.3].

## Theorem 4.3

File/visible page 26, Section 4.3, Theorem 4.3 ("$3x+1$ RRW Maximum Excursion
Constant"), displays (4.9)–(4.10); attributed on page 25 to Lagarias–Weiss
[23, Theorem 2.3]. Statement: in the $3x+1$ RRW model, almost surely every
$t(n,\omega)$, $n\geq1$, is finite, and almost surely

$$
\rho(\omega):=\limsup_{n\to\infty}\frac{\log t(n;\omega)}{\log n}
=\limsup_{n\to\infty}\left(\sup_{k\geq0}\frac{Z_{k,n}}{\log n}\right)
\tag{4.9}
$$

equals $\rho_{RRW}=2$, display (4.10).

## Theorem 4.4

File/visible page 26, Section 4.3, Theorem 4.4 ("$3x+1$ RRW Maximum Excursion
Density Function"), display (4.11); the sentence between Theorems 4.3 and 4.4
attributes it to [23, Theorem 2.4] as a result permitting a quantitative
comparison with data. Statement: for the $3x+1$ RRW model and any fixed
$0<\alpha<1$, the expected number of $n\leq x$ with
$\log t(n;\omega)/\log n\geq2-\alpha$ equals

$$
x^{\alpha(1-o(1))}
\tag{4.11}
$$

as $x\to\infty$. The statement ends before "These theorems suggest".

## Separate descriptive two-segment prediction

File/visible page 26, Section 4.3, after Conjecture 4.2/display (4.12) and
before Section 4.4 ("$3x+1$ RRW Model: Critique"). This is source
prediction/discussion, not part of Theorems 4.3 or 4.4, a corollary, or a
proved consequence; its scaled-data display is unnumbered. The passage says
that the large deviations model also predicts the graphs of the trajectories
achieving maximum excursion when they are plotted as the scaled data points

$$
\left\{\left(\frac{k}{\log n},\frac{\log T^{(k)}(n)}{\log n}\right):
0\leq k\leq\sigma_\infty(n)\right\}:
$$

extremal large deviation trajectories should approximate two line segments,
from $(0,1)$ to $(7.645,2)$ and from that vertex to $(21.55,0)$, with slopes
printed as $\tfrac34\log3-\log2\approx0.1308$ and
$(\tfrac12\log\tfrac34)^{-1}\approx-0.1453$; the source shows the prediction
as a dotted black line in its Figure 4.4 and reports substantial agreement
with the empirical evidence.

The approximations, vertices, slope expressions, figure description, and
empirical-agreement sentence are recorded as source assertions. Recomputed
from the printed vertices, the first slope agrees with its expression
($1/7.645\approx0.13080$ and $\tfrac34\log3-\log2\approx0.13081$), but the
second does not: the vertices $(7.645,2)$ and $(21.55,0)$ give slope
$-2/13.905\approx-0.1438$, which is $\tfrac12\log\tfrac34\approx-0.14384$,
while the printed expression $(\tfrac12\log\tfrac34)^{-1}$ evaluates to about
$-6.952$ and the printed value $-0.1453$ matches neither. The second slope is
a misprint in the source (the held TeX source prints the same). Figure 4.4 was
not inspected and the empirical assertions were not validated. Conjectures 4.1
and 4.2 and Section 4.4's critique are outside this account.

## Definition and dependency map

This map describes only the selected text. A printed definition is distinct
from a construction referred to elsewhere; locating either does not establish
its correctness or its applicability to a corpus object.

| Notation | What is explicit in the selected source | Remaining boundary |
| --- | --- | --- |
| $\gamma_\infty(n)$; $\gamma=\gamma_3$ | Definition 2.4/(2.9) and Definition 2.5/(2.10), page 10, give the ratio and limiting constant located above. | $\sigma_\infty(n)$ is used without its underlying definition in the selected regions; no endpoint convention is supplied here. |
| $Z_{k,n}$; $\omega$ | Section 4.1/(4.1), page 23, specifies one independent model trial for each integer $n\geq1$, initial value $Z_{0,n}=\log n$, and the indexed model data. | The underlying biased random walk construction and its model/independence validity are not supplied or checked by this account. |
| $\mathcal R_n$; $S_\infty(n)$ | Section 4.2, page 23, names the individual walk and the associated total stopping time, displays the sequence, and restricts the scaled statistics to $n\geq2$. | This is a construction reference, not an explicit stopping-time rule. The underlying walk and stopping-time dependency remains open within this read set. |
| $\gamma(\omega)$; $\gamma_{RRW}$ | Section 4.2, page 23, and Theorem 4.1, page 24, print the limsup; the theorem gives its probability-one characterization and constant. | The probability-one identification is a source-model assertion; it supplies no identification with the deterministic $\gamma$ in Definition 2.5. |
| $g(a)$; $M_{RRW}(\theta)$ | Theorem 4.1/(4.3)–(4.4), page 24, gives the supremum over $\theta\in\mathbb R$ and the associated moment generating function. | No derivation, probabilistic justification or numerical evaluation of these expressions is supplied. |
| $\alpha$, $\epsilon$, $x$ | Theorems 4.2/(4.5)–(4.7) and 4.4/(4.11) print their respective ranges and limiting qualifications. | Their distinct ranges and the large-$x$ qualification remain attached to their original statements. No specialization is made. |
| $t(n;\omega)$; $\rho(\omega)$; $\rho_{RRW}$ | Section 4.3, page 25, defines the supremum statistic; Theorem 4.3/(4.9)–(4.10), page 26, prints the limsup and constant. | These remain RRW model quantities; there is no deterministic Collatz transfer. The comma in the theorem's prose $t(n,\omega)$ and semicolon in its displays are retained. |
| $E[\lvert\{\cdots\}\rvert]$ | Theorems 4.2 and 4.4 describe their displayed quantities as expected values. | Reading the bars as set cardinality is explanatory notation, not a separately printed definition or validation of the probability space. |
| $T(n)$; $T^{(k)}(n)$; $\log$ | The Section 4 attribution names the $3x+1$ map $T(n)$; the descriptive passage uses its iterates and scaled logarithmic coordinates. | No map formula, iterate construction, separate logarithm-base definition, or deterministic stopping-time definition is imported from outside the selected regions. |
| Figure 4.4 and the two-segment slopes/vertices | The separate page 26 passage gives a prediction and refers to the figure and empirical evidence. | The slopes are recomputed above: the printed second slope is a misprint. Figure inspection, empirical comparison and a theorem-level consequence are absent. |

## Source attribution, reading coverage, and consumer boundary

The survey explicitly attributes these RRW results to Lagarias and Weiss [23]:
Theorem 2.1 before its Theorem 4.1, Theorem 2.2 before its Theorem 4.2,
Theorem 2.3 before its Theorem 4.3, and Theorem 2.4 before its Theorem 4.4.
These are the selected source's original-result pointers. No original proof
location has been inspected, no original cited work has been read here, and no
source-proof verification is asserted.

Read status: **claims checked, author comparison only**, for Theorems
4.1–4.4, including their displayed hypotheses, ranges, boundaries,
quantifiers, constants, and conclusions, on file/visible pages 24 and 26.
Definitions 2.4/(2.9) and 2.5/(2.10) on page 10; the Section 4 attribution,
Section 4.1 paragraph/(4.1), and Section 4.2 statistics/attribution on page
23; and the selected Section 4.3 statistic/attribution on page 25 were also
compared clause by clause against the page images. The separate page 26
two-segment passage was compared as descriptive source text, including its
unnumbered display and printed assertions; its slopes were recomputed against
its vertices (the second is a misprint), and its empirical claims were not
checked. Title-page bibliographic fields and the six selected
visible page labels were read from the images.

The comparisons cover the statements located in this account, not the whole
pages or source. Neighboring material displayed while locating these regions
is not statement coverage. The unselected discussion, conjectures, figures,
critique, Section 5, and original proofs are excluded. The construction and
transfer gaps in the map remain unresolved. These are author checks, not
independent source fidelity, mathematical proof, or acceptance of an
application.

This account's intended consumer context is the
[[../wiki/research/g2_divergence/b1/bs4_excursion_profile_l192/leads/rrw_extremal_shapes/_index|RRW
extremal-shapes lead's citation paragraph, which records a necessary-only model
limitation]]. The inspected citation excerpt does not validate the lead, supply
a deterministic bridge, or establish its mathematical use of these theorems.
No consumer truth, profile experiment, or standing change follows from the
source account. Other source-card links and the earlier Section 5 account
retain their prior scope without a new examination here.
