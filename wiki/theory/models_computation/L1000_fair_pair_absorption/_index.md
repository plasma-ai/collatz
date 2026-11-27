---
name: theory/models_computation/L1000_fair_pair_absorption
desc: "The fair primitive-pair kernel absorbs from every integer state, with survival O((log H/H)^alpha) for each alpha below one half."
tags: []
sources: []
id: L1000
statement: |
  For c in {-1,1}, let P_c be the fair primitive-pair kernel on Z^2
  defined by the transition table on this card, and let tau be its first
  hitting time of (0,0). For every starting state s and every real
  0<alpha<1/2, there is a finite C_(s,alpha) such that
  P_s(tau>H)<=C_(s,alpha)(log H/H)^alpha for every integer H>=2.
  In particular tau is almost surely finite and E_s[tau^r]<infinity
  for every 0<r<1/2. From s=(0,-1), the fair survival probabilities
  are summable at H(k)=ceil(k^rho) for every fixed rho>2.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T15:03:39Z
updated: 2026-10-24T15:03:39Z
---

# theory/models_computation/L1000_fair_pair_absorption

[[theory/models_computation/_index|..]]

[[theory/models_computation/L1000_fair_pair_absorption/_proof|_proof]]: An explicit holding clock, proper Lyapunov function, controlled accessibility, and stopped drift prove the fair absorption tail.

[[theory/models_computation/L1000_fair_pair_absorption/evidence/_index|evidence/]]: Exact finite clock, endpoint-transition, accessibility-word, sign-control and drift-constant checks.

***

## Kernel and statement

Fix $c\in\{-1,1\}$. At $s=(d,I)\in\mathbb Z^2$, choose $q\in\{0,1\}$
with probability $1/2$ and use the following transition $F_q(s)$.

| Condition | $q$ | New state |
| --- | --- | --- |
| $I$ even | $0$ | $(d,I/2)$ |
| $I$ even | $1$ | $(d,[3I+c(3^{\max(-d,0)}-3^{\max(d,0)})]/2)$ |
| $I$ odd, $d>0$ | $1$ | $(d+1,(3I+c)/2)$ |
| $I$ odd, $d>0$ | $0$ | $(d-1,[I-c3^{d-1}]/2)$ |
| $I$ odd, $d=0$ | $1$ | $(1,(3I+c)/2)$ |
| $I$ odd, $d=0$ | $0$ | $(-1,(3I-c)/2)$ |
| $I$ odd, $d<0$ | $1$ | $(d+1,[I+c3^{-d-1}]/2)$ |
| $I$ odd, $d<0$ | $0$ | $(d-1,(3I-c)/2)$ |

Every division is integral, and $(0,0)$ is absorbing. Let $\tau$ be its
first hitting time. For every initial state $s$ and $0<\alpha<1/2$,

$$\Pr_s(\tau>H)=O_{s,\alpha}((\log H/H)^\alpha).$$

Consequently absorption is almost sure and
$\mathbb E_s[\tau^r]<\infty$ for $0<r<1/2$. For the initial adjacent
state $(0,-1)$ and every fixed $\rho>2$,

$$\sum_{k\geq1}\Pr_{(0,-1)}(\tau>\lceil k^\rho\rceil)<\infty.$$

## Scope and standing

**Proved at author tier 0.** The [proof](_proof.md) constructs an explicit
holding clock, a proper Lyapunov function, accessibility words and stopped
drift estimates. Its moment inequality is re-derived. No external theorem,
finite-state truncation, Lean proof or independent tier warrant is consumed.

The [[research/spine_potential/adjacent_pair_trace/pair_kernel|primitive-pair
interface]] identifies this kernel with uniform integer parity prefixes only
through their available input bits. The theorem supplies the fair reference
tail in its signed transfer formula. It does not bound the late integer parity
defect or imply Collatz convergence. The two signs have conjugate fair kernels;
actual positive $3x-1$ cycles remain outside this probabilistic conclusion.
The [[research/spine_potential/adjacent_pair_trace/quadratic_trace|actual
quadratic trace criterion]] remains open and equivalent to convergence.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L1000_fair_pair_absorption/evidence/main.py

The driver checks the clock's exact Poisson equation, the transition table
against literal positive endpoints, controlled absorbing words for signed
intercepts, sign conjugacy and the rational drift constants. These finite
checks support the formulas; the infinite theorem uses the analytic proof.

## Roadmap

The fair absorption theorem has no remaining author proof gap. The
integer-trace transfer and its signed defect estimate remain separate open
obligations of the linked research sketch.
