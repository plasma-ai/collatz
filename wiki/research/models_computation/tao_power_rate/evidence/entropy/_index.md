---
name: research/models_computation/tao_power_rate/evidence/entropy
title: "Exact composition and posterior diagnostics"
desc: "Exact finite composition counts, posterior variance splits, positive packets and actual-field projections; floating entropy outputs do not certify asymptotic rates."
tags: []
sources: []
created: '2026-10-24T22:56:41Z'
updated: 2026-10-24T23:11:46Z
---

# Exact composition and posterior diagnostics

[[research/models_computation/tao_power_rate/evidence/_index|..]]

[[research/models_computation/tao_power_rate/evidence/entropy/main.py|main.py]]: ...

***

The owner is the
[[research/models_computation/tao_power_rate/conditional_entropy|conditional-entropy research account]].
The analytic proofs of L1174-L1176 have no computational premise.

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/tao_power_rate/evidence/entropy/main.py

The complete run uses one thread, takes well under a minute on the
development machine, and uses less than 6 GiB of memory.
Add --quick for the explicitly reduced ranges below. The repository
environment supplies NumPy and the shared Checker.
All failure paths remain active under Python's optimization flag.

## Exact and floating coverage

The default run computes every composition-count array for
$1\leq n\leq14$ and $n\leq h\leq80$, a total of 1029 height fibers.
Unsigned integer arithmetic is exact: the largest fiber total is
$\binom{79}{13}=263926640438545<2^{53}<2^{64}$.
Every total is checked against the binomial coefficient.
For $n\leq4,h\leq12$, independent enumeration uses the defining
sum of modular powers, not the Pascal update.
The exact split witness has heads $(1,163)$ and $(163,1)$ at level six.

Entropies, conditional energies, Fourier phases and Gram solves are
float64 diagnostics, with explicit nonzero exits for failed identity or
range checks. They are not interval certificates.
No individual letter is truncated in the retained composition fibers.
The omitted original entropy is at most

$$(\log3)2^{-80}\sum_{j=0}^{n-1}\binom{80}{j},$$

about $3.524\cdot10^{-10}$ at $n=14$. This bound concerns omitted
heights, not floating-point error. Seven tilted mixtures with
$p=0.5,0.55,0.6,0.61,0.625,0.65,2/3$ test the entropy lower bound.

For the posterior and projection diagnostics the independent letters
are retained through $a=54$, omitting at most $n2^{-54}$ of the
probability mass at level $n$. Head words of lengths $m=2,3,4$ are
retained through total height 30. Their omitted mass is exactly
$2^{-30}\sum_{j=0}^{m-1}\binom{30}{j}$.
The omitted pair-variance contribution is bounded by four times that
mass, before floating and letter-truncation errors.

Posterior variances are evaluated at ambient levels $6,9,12$; equal
tail-context contributions are evaluated at level 12.
Actual-field projections use $k=6,8,10,12$ and three dyadic bands:
$\lfloor k/4\rfloor\leq s<\lfloor k/2\rfloor$,
$k\leq s\leq\lfloor1.4k\rfloor$, and $0\leq s\leq2k$.
The Gram solves check their residuals and energy bounds.
The artificial Haar packets use $m=1,2,4$ and $k=64,128,256$,
with the same head cutoff. Their numerical ratio has the loose
omitted-mass error bound $64\lfloor k/4\rfloor\Pr(A_m>30)$.

Quick mode keeps compositions through $n=8,h=40$, posterior tests
at level six, projections at $k=6,8$, and packets at $k=64,m=1,2$.
The exact witnesses remain checked.

## Data and limitations

The deterministic inputs are the formulas and explicit integer ranges
above, retained in main.py and util/. No external scratch input is read.
Recomputed profiles are written only to ignored output/diagnostics.json.
That output is disposable and is never read as a successful certificate.
The research page records selected observations; a fresh check runs the
entry point.

These tests check the specified finite identities and implementations.
They establish no exponential rate, eventual contraction, or exclusion
of untested coherent packets. The claims' all-height obstructions and
rate ceiling rely on their analytic proofs.
