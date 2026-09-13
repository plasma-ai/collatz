---
name: library/kontorovich_lagarias_2009_stochastic_models/rrw_statement_locators
desc: |
  Literal Section 4 RRW statements in the held Kontorovich–Lagarias survey,
  selected definitions, and a separate two-segment prediction with open
  construction and application dependencies.
tags: []
sources: []
created: 2026-09-13T00:00:00Z
updated: 2026-09-13T19:28:50Z
---

# library/kontorovich_lagarias_2009_stochastic_models/rrw_statement_locators

This is an author-recorded source account of Alex V. Kontorovich and Jeffrey C.
Lagarias, *Stochastic Models for the 3x + 1 and 5x + 1 Problems*, held
arXiv:0910.1944v1, arXiv strip dated 11 October 2009, document dated 7 October
2009. The [[library/kontorovich_lagarias_2009_stochastic_models/_index|source
card identifies the unchanged PDF and preserves the earlier reading record]].
The held copy has 66 file pages; the selected visible page labels agree with
one-based file pages 1, 10, and 23–26. No equivalence with the pagination of the
separately attributed AMS 2010 publication is assumed.

The block quotations below transcribe selected source text. Mathematical
notation is typeset in LaTeX; line-end hyphenation is joined and layout and
font styling are normalized. Printed result labels, wording, symbols,
qualifiers, numerical strings, and display numbers are preserved. Numbers and
formulas are source text, not recalculated values or endorsed model predictions.
Explanations and dependency limitations outside the quotations are this
account's prose.

## Selected definitions and model notation

### Definitions 2.4 and 2.5

File/visible page 10, Definition 2.4 and display (2.9):

> **Definition 2.4** For $n\geq 1$ the scaled total stopping time
> $\gamma_\infty(n)$ of the $3x+1$ function is given by
>
> $$
> \gamma_\infty(n):=\frac{\sigma_\infty(n)}{\log n}.
> \tag{2.9}
> $$

File/visible page 10, Definition 2.5 and display (2.10):

> **Definition 2.5** The $3x+1$ scaled stopping constant is the quantity
>
> $$
> \gamma=\gamma_3:=\limsup_{n\to\infty}\gamma_\infty(n)
> =\limsup_{n\to\infty}\frac{\sigma_\infty(n)}{\log n}.
> \tag{2.10}
> $$

The printed $n\geq1$ boundary in Definition 2.4 is retained without adding an
endpoint convention. These definitions use $\sigma_\infty(n)$; its underlying
definition is not explicit in the selected regions.

### Section 4 attribution and Section 4.1 model paragraph

File/visible page 23, Section 4, “$3x+1$ Forward Iteration: Large Deviations and
Extremal Trajectories,” opening attribution:

> Lagarias and Weiss [23] formulated and studied stochastic models which are
> intended to give predictions for the extremal behavior of iteration of the
> $3x+1$ map $T(n)$.

File/visible page 23, Section 4.1, “$3X+1$ Repeated Random Walk Model,” selected
model paragraph and display (4.1):

> Lagarias and Weiss studied the following Repeated Random Walk Model
> ($3x+1$ RRW Model). For each integer $n\geq1$, independently run a $3x+1$
> biased random walk model trial with starting value $Z_{0,n}=\log n$. That is,
> generate an infinite sequence of independent random walks
> $\{Z_{k,n}:k\geq0\}$, with one walk generated for each value of $n$. The model
> data is the countable set of random variables
>
> $$
> \omega:=\{Z_{k,n}:n\geq1,\ k\geq0\},
> \tag{4.1}
> $$
>
> in which the initial starting points $Z_{0,n}:=\log n$ are deterministic, and
> all other random variables stochastic. From this data, one can form random
> variables that are functions of $\omega$, corresponding to the total stopping
> times and the maximum excursion values above.

This records the model's printed independence language; it does not validate
independence or supply the underlying single-walk construction.

### Section 4.2 statistics and attribution

File/visible page 23, Section 4.2, “$3x+1$ RRW Model Prediction: Extremal Total
Stopping Times,” selected statistics notation and attribution; the two displays
here are unnumbered:

> The $3x+1$ RRW model can be used to produce statistics analogous to the scaled
> total stopping time $\gamma_\infty(n)$ and the $3x+1$ scaled stopping time
> constant $\gamma$, cf. (2.9) and (2.10).
>
> For a given trial $\omega$ it yields an infinite sequence of total stopping
> time random variables
>
> $$
> S_\infty(\omega):=(S_\infty(1),S_\infty(2),S_\infty(3),\ldots,S_\infty(n),\ldots),
> $$
>
> where $S_\infty(n)$ is computed using the individual random walk
> $\mathcal R_n$. Thus we can compute the scaled statistics
> $\frac{S_\infty(n)}{\log n}$ for $n\geq2$, and set
>
> $$
> \gamma(\omega):=\limsup_{n\to\infty}\frac{S_\infty(n)}{\log n}.
> $$
>
> as a stochastic analogue of the quantity $\gamma$.
>
> The $3x+1$ RRW model has the following asymptotic limiting behavior for this
> statistic, given by Lagarias and Weiss [23, Theorem 2.1].

The page names $\mathcal R_n$ and refers to computing $S_\infty(n)$ from it;
it does not give their underlying walk and stopping-time construction in this
selected text. The source's reference is retained as a dependency, not expanded
into a definition from elsewhere.

## Theorem 4.1

File/visible page 24, Section 4.2, Theorem 4.1, displays (4.2)–(4.4).
Its source attribution is Lagarias–Weiss [23, Theorem 2.1] on page 23, quoted
above. Literal statement:

> **Theorem 4.1** ($3x+1$ RRW Scaled Stopping Time Constant) For the $3x+1$ RRW
> model, with probability one the scaled stopping time
>
> $$
> \gamma(\omega):=\limsup_{n\to\infty}\frac{S_\infty(n)}{\log n}
> $$
>
> is finite and equals a constant
>
> $$
> \gamma_{RRW}\approx41.677647,
> $$
>
> which is the unique real number
> $\gamma>\left(\frac12\log\frac43\right)^{-1}\approx6.952$
> of the fixed point equation
>
> $$
> \gamma\,g\left(\frac1\gamma\right)=1.
> \tag{4.2}
> $$
>
> Here the rate function $g(a)$ is given by
>
> $$
> g(a):=\sup_{\theta\in\mathbb R}\left(\theta a-\log M_{RRW}(\theta)\right),
> \tag{4.3}
> $$
>
> in which
>
> $$
> M_{RRW}(\theta):=\frac12\left(2^\theta+\left(\frac23\right)^\theta\right)
> \tag{4.4}
> $$
>
> is a moment generating function associated to the random walk.

## Theorem 4.2

File/visible page 24, Section 4.2, attribution between Theorems 4.1 and 4.2:

> Lagarias and Weiss also obtain a density result on the number of $n$ getting
> values close to the extremal constant, as follows ([23, Theorem 2.2]).

Theorem 4.2, displays (4.5)–(4.7). The literal statement ends before the
following paragraph beginning “This theorem says”:

> **Theorem 4.2** ($3x+1$ RRW Scaled Stopping Time Distribution) For the $3x+1$
> RRW model, and for any constant $\alpha$ satisfying
>
> $$
> \left(\frac12\log\frac43\right)^{-1}<\alpha<\gamma_{RRW},
> \tag{4.5}
> $$
>
> one has the bound
>
> $$
> E\left[\left|\left\{n\leq x:\frac{S_\infty(n)}{\log n}\geq\alpha\right\}\right|\right]
> \leq\left(1-\alpha\,g\left(\frac1\alpha\right)\right)^{-1}
> x^{1-\alpha g(1/\alpha)}.
> \tag{4.6}
> $$
>
> In the reverse direction, for any $\epsilon>0$ this expected value satisfies
>
> $$
> E\left[\left|\left\{n\leq x:\frac{S_\infty(n)}{\log n}\geq\alpha\right\}\right|\right]
> \geq x^{1-\alpha g(1/\alpha)-\epsilon}
> \tag{4.7}
> $$
>
> for all sufficiently large $x\geq x_0(\epsilon)$.

## Section 4.3 maximum-excursion statistic

File/visible page 25, Section 4.3, “$3x+1$ RRW Model Prediction: Maximum
Excursion Constant,” selected statistic (unnumbered display) and attribution:

> For the $3x+1$ RRW Stochastic Model, an appropriate statistic for a single
> trial that corresponds to the maximum excursion value is
>
> $$
> t(n;\omega):=\sup(e^{Z_{k,n}}:k\geq0).
> $$
>
> The $3x+1$ RRW model behavior for extremal behavior of maximum excursions
> $t(n;\omega)$ is given in the following result [23, Theorem 2.3].

## Theorem 4.3

File/visible page 26, Section 4.3, Theorem 4.3, displays (4.9)–(4.10).
Its source attribution is Lagarias–Weiss [23, Theorem 2.3] in the selected
page 25 paragraph above. Literal statement:

> **Theorem 4.3** ($3x+1$ RRW Maximum Excursion Constant) For the $3x+1$ RRW
> model, with probability one the quantities $t(n,\omega)$ are finite for every
> $n\geq1$. In addition, with probability one the random quantity
>
> $$
> \rho(\omega):=\limsup_{n\to\infty}\frac{\log t(n;\omega)}{\log n}
> =\limsup_{n\to\infty}\left(\sup_{k\geq0}\frac{Z_{k,n}}{\log n}\right)
> \tag{4.9}
> $$
>
> equals the constant
>
> $$
> \rho_{RRW}=2.
> \tag{4.10}
> $$

## Theorem 4.4

File/visible page 26, Section 4.3, attribution between Theorems 4.3 and 4.4:

> Lagarias and Weiss also prove [23, Theorem 2.4] a result permitting a
> quantitative comparison with data.

Theorem 4.4, display (4.11). The literal statement ends before “These theorems
suggest”:

> **Theorem 4.4** ($3x+1$ RRW Maximum Excursion Density Function) For the
> $3x+1$ RRW model, for any fixed $0<\alpha<1$, the expected value
>
> $$
> E\left[\left|\left\{n\leq x:\frac{\log t(n;\omega)}{\log n}\geq2-\alpha\right\}\right|\right]
> =x^{\alpha(1-o(1))},
> \tag{4.11}
> $$
>
> as $x\to\infty$.

## Separate descriptive two-segment prediction

File/visible page 26, Section 4.3, after Conjecture 4.2/display (4.12) and
before Section 4.4, “Critique.” This is source prediction/discussion, not part
of Theorems 4.3 or 4.4, a corollary, or a proved consequence. The scaled-data
display in this passage is unnumbered. Literal source passage:

> The large deviations model also makes a prediction on the graphs of the
> trajectories achieving maximum excursion, when plotted as the scaled data
> points
>
> $$
> \left\{\left(\frac{k}{\log n},\frac{\log T^{(k)}(n)}{\log n}\right):
> 0\leq k\leq\sigma_\infty(n)\right\}.
> $$
>
> It asserts that extremal large deviation trajectories should approximate two
> line segments, the first with vertices $(0,1)$ to $(7.645,2)$ and then from
> this vertex to $(21.55,0)$. The slope of the first line segment is
> $\frac34\log3-\log2\approx0.1308$ and that of the second line segment is
> $\left(\frac12\log\frac34\right)^{-1}\approx-0.1453$. This prediction is shown
> as a dotted black line in Figure 4.4; it shows substantial agreement with the
> empirical evidence.

The approximations, vertices, slope expressions, figure description, and
empirical-agreement sentence are transcribed as source assertions. Figure 4.4
has not been inspected here; none of those numbers, formulas, or empirical
assertions has been calculated, corrected, or validated. Conjectures 4.1 and
4.2 and Section 4.4's critique are outside this account.

## Definition and dependency map

This map describes only the selected text. A printed definition is distinct
from a construction referred to elsewhere; locating either does not establish
its correctness or its applicability to a corpus object.

| Notation | What is explicit in the selected source | Remaining boundary |
| --- | --- | --- |
| $\gamma_\infty(n)$; $\gamma=\gamma_3$ | Definition 2.4/(2.9) and Definition 2.5/(2.10), page 10, give the ratio and limiting constant quoted above. | $\sigma_\infty(n)$ is used without its underlying definition in the selected regions; no endpoint convention is supplied here. |
| $Z_{k,n}$; $\omega$ | Section 4.1/(4.1), page 23, specifies one independent model trial for each integer $n\geq1$, initial value $Z_{0,n}=\log n$, and the indexed model data. | The underlying biased random walk construction and its model/independence validity are not supplied or checked by this account. |
| $\mathcal R_n$; $S_\infty(n)$ | Section 4.2, page 23, names the individual walk and the associated total stopping time, displays the sequence, and restricts the scaled statistics to $n\geq2$. | This is a construction reference, not an explicit stopping-time rule. The underlying walk and stopping-time dependency remains open within this read set. |
| $\gamma(\omega)$; $\gamma_{RRW}$ | Section 4.2, page 23, and Theorem 4.1, page 24, print the limsup; the theorem gives its probability-one characterization and constant. | The probability-one identification is a source-model assertion; it supplies no identification with the deterministic $\gamma$ in Definition 2.5. |
| $g(a)$; $M_{RRW}(\theta)$ | Theorem 4.1/(4.3)–(4.4), page 24, gives the supremum over $\theta\in\mathbb R$ and the associated moment generating function. | No derivation, probabilistic justification or numerical evaluation of these expressions is supplied. |
| $\alpha$, $\epsilon$, $x$ | Theorems 4.2/(4.5)–(4.7) and 4.4/(4.11) print their respective ranges and limiting qualifications. | Their distinct ranges and the large-$x$ qualification remain attached to their original statements. No specialization is made. |
| $t(n;\omega)$; $\rho(\omega)$; $\rho_{RRW}$ | Section 4.3, page 25, defines the supremum statistic; Theorem 4.3/(4.9)–(4.10), page 26, prints the limsup and constant. | These remain RRW model quantities; there is no deterministic Collatz transfer. The comma in the theorem's prose $t(n,\omega)$ and semicolon in its displays are retained. |
| $E[\lvert\{\cdots\}\rvert]$ | Theorems 4.2 and 4.4 describe their displayed quantities as expected values. | Reading the bars as set cardinality is explanatory notation, not a separately printed definition or validation of the probability space. |
| $T(n)$; $T^{(k)}(n)$; $\log$ | The Section 4 attribution names the $3x+1$ map $T(n)$; the descriptive passage uses its iterates and scaled logarithmic coordinates. | No map formula, iterate construction, separate logarithm-base definition, or deterministic stopping-time definition is imported from outside the selected regions. |
| Figure 4.4 and the two-segment slopes/vertices | The separate page 26 passage gives a prediction and refers to the figure and empirical evidence. | Figure inspection, numerical calculation, empirical comparison and a theorem-level consequence are absent. |

## Source attribution, reading coverage, and consumer boundary

The survey explicitly attributes these RRW results to Lagarias and Weiss [23]:
Theorem 2.1 before its Theorem 4.1, Theorem 2.2 before its Theorem 4.2,
Theorem 2.3 before its Theorem 4.3, and Theorem 2.4 before its Theorem 4.4.
These are the selected source's original-result pointers. No original proof
location has been inspected, no original cited work has been read here, and no
source-proof verification is asserted.

Read status: **claims checked, author comparison only**, for the literal
Theorems 4.1–4.4, including their displayed hypotheses, ranges, boundaries,
quantifiers, constants, and conclusions, on file/visible pages 24 and 26.
Definitions 2.4/(2.9) and 2.5/(2.10) on page 10; the quoted Section 4
attribution, Section 4.1 paragraph/(4.1), and Section 4.2 statistics/attribution
on page 23; and the selected Section 4.3 statistic/attribution on page 25 were
also compared clause by clause against the page images. The separate page 26
two-segment passage was compared as descriptive source text, including its
unnumbered display and printed assertions; this does not check their numerical
or empirical correctness. Title-page bibliographic fields and the six selected
visible page labels were read from the images.

The comparisons cover the quotations in this account, not the whole pages or
source. Neighboring material displayed while locating these regions is not
statement coverage. The unselected discussion, conjectures, figures, critique,
Section 5, and original proofs are excluded. The construction and transfer gaps
in the map remain unresolved. These are author checks, not independent source
fidelity, mathematical proof, or acceptance of an application.

This account's intended consumer context is the
[[research/g2_divergence/b1/bs4_excursion_profile_l192/leads/rrw_extremal_shapes/_index|RRW
extremal-shapes lead's citation paragraph, which records a necessary-only model
limitation]]. The inspected citation excerpt does not validate the lead, supply
a deterministic bridge, or establish its mathematical use of these theorems.
No consumer truth, profile experiment, or standing change follows from the
source account. Other source-card links and the earlier Section 5 account
retain their prior scope without a new examination here.
