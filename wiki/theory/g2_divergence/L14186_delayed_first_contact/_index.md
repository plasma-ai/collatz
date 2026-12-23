---
name: theory/g2_divergence/L14186_delayed_first_contact
desc: |
  At fixed multiples from 1 to 87/59 of log_2 X shortcut steps,
  avoiding smaller visitors has the same exponent as avoiding descent.
  Many odd starts in [2^(.977m),2^(m+1)) avoid contact through
  1.586m shortcut steps and 1.005m odd returns, then descend.
  Visitor time is unrestricted.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1).
id: L14186
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. On positive integers use T(2u)=u, T(2u+1)=3u+2.
  For odd y let Sy be the next odd site at a strictly positive
  date. Let B(y) be the least i>=0 with T^i y=T^t w for some
  positive w<y and some unrestricted t>=0, or infinity if none.
  Put p=log_3 2 and I=1+p log_2 p+(1-p) log_2(1-p).
  (1) For each fixed real 1<=a<=87/59 as real X tends to infinity
  the count of positive y<=X with B(y)>a log_2 X is X^(1-aI+o(1)).
  (2) For every sufficiently large integer m at least 2^(.907m)
  odd y in [2^(.977m),2^(m+1)) satisfy B(y)>1.586m and
  T^t w!=S^j y for all positive w<y, t>=0 and 0<=j<=1.005m,
  and subsequently fall below 2^(.977m). All dates and indices
  are integers. [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L14143]
created: 2026-12-22T21:33:38Z
updated: 2026-12-22T21:40:45Z
---

# theory/g2_divergence/L14186_delayed_first_contact

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14186_delayed_first_contact/_proof|_proof]]: Insert zeros to count short arrivals. Match high digits
across a change of bias to force a drop after the chosen
endpoint. Pass to least ancestors over all visiting times
while retaining both clock bounds.

[[theory/g2_divergence/L14186_delayed_first_contact/evidence/_index|evidence/]]: Rational checks for the interpolation bounds and both
deadlines, with 178 zero insertions at small starts.

***

**For each fixed $1\le a\le87/59$, the count of starts avoiding
all smaller visitors through $a\log_2 X$ shortcuts has the same
exponent as the count avoiding descent through that date.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
Use the positive shortcut map $T(2u)=u$, $T(2u+1)=3u+2$.
For odd $y$, let $Sy$ be the first odd iterate of $y$ at a strictly
positive date. Put
$$
 B(y)=\inf\{i\ge0\mid T^i y=T^t w
                 \text{ for some }1\le w<y,\ t\ge0\},
 \qquad \inf\varnothing=\infty .
$$
All starts, dates and iteration indices are integers. The visitor's
date $t$ is unrestricted and can differ from $i$. Write $\log=\log_2$,
$\theta=\log 3$, $p=1/\theta$, $H_2(v)=-v\log v-(1-v)\log(1-v)$
and $I=1-H_2(p)$.

**(1)** For each fixed real $1\le a\le87/59$, as real $X\to\infty$,
$$
 \#\{1\le y\le X\mid B(y)>a\log X\}=X^{1-aI+o(1)}.
$$

**(2)** For every sufficiently large integer $m$ there are at least
$2^{.907m}$ odd $y$ in $[2^{.977m},2^{m+1})$ with $B(y)>1.586m$.
For each of these same starts,
$$
 T^t w\ne S^j y\qquad
 (1\le w<y,\ t\ge0,\ 0\le j\le1.005m).
$$
Each constructed path subsequently falls below $2^{.977m}$.

## What it says

Once a smaller start reaches a site it can follow the same path to
every later site. To protect a whole segment, the proof takes the
least positive ancestor of its endpoint over all incoming times.
Counting arrivals with few steps or few odd departures controls how
much of each clock can be lost in this choice.

## What it does not give

The starts vary. The least ancestor need not retain the original
parities or reach the endpoint at the original date. The estimates
give neither a polynomial prefactor in (1) nor control of $B(y)$ for
a fixed possible least counterexample. The examples in (2) eventually
descend. Neither perpetual escape nor a second cycle is excluded.

## What was on file and what is new

[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_index|L14061]]
counts starts $1<y\le2^n n^{512}$ without a smaller visitor
through date $n$. Its
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|least-ancestor argument]]
also allows unrestricted incoming times. L14064 studies the
excursions in that sample. L14067 and L14068 sample continuations
after a copied prefix. L14143 counts absence of descent over the
range of (1). Here the lower bound over that range excludes every
smaller visitor. In (2) each example avoids contact past both a
longer shortcut deadline and a separate odd-return deadline.

**The search behind "new".** The comparison used the ledger,
theory and research pages and library cards on 2026-12-22,
searching for “first contact”, “first shared site”, “first shared
odd”, “smaller visitor”, “least ancestor”, “87/59”, “1.586m”
and “1.005m”. It concerns the scope of the estimates above.
There was no literature search or priority assessment.

## Standing

Proved at tier 0 on the stated input, recorded by Plasma AI.
A working argument gave the two delay estimates. A separate
reader (Astra) checked that argument and its constants. A second
reader (Astra) checked the draft derivation, including both
separation gaps, the successive digit matches and the finite
calculations. Both readers were distinct from the writer of the
argument and the author of this card. The author derived the
two word estimates and the passage to least ancestors from the
inputs below. The proof only uses the guaranteed width in (13).
No independent verification record or formal proof is filed.

**Dependency roles.** The upper survival estimate of
[[theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline/_index|L14143]]
at tier 0 gives the upper bound in (1) and counts last visits below
a cutoff in both lower bounds. The chapter *Stopping times and
continuation rates* identified in
[[theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline/_proof|its proof]]
supplies the low-deviation partition, digit norm estimates, separation
of sums and a lower bound for sums with digit noise. The author
took these lemmas as paper inputs without rederiving them and
reran the ternary certificate. The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]],
checked in the library at statement level, enters both claims
through L14143 and the chapter's separation lemma over $\mathbb Q$
in fixed dimension at $\infty,2,3$. The size thresholds are
ineffective.

## How to verify

In the [proof](_proof.md), check the two clock tests (4), the two
uses of descent after the chosen endpoint, the widths across
the inserted zeros in (13) and the separate cuts in the induction
following (18). From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L14186_delayed_first_contact/evidence/main.py
uv run --no-sync python paper/checks/check_rates.py
```

The [[theory/g2_divergence/L14186_delayed_first_contact/evidence/_index|local replay]]
checks the scalar bounds and finite insertions. The second command
checks the chapter's ternary certificate. The asymptotic estimates
rely on the paper argument.

## Roadmap

Both delay estimates are proved on the stated input. Forcing
eventual contact for every $y>1$ requires a further argument.
