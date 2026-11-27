---
name: research/models_computation/outside_lookout/abelian_stabilization
desc: |
  Cyclic abelian stabilization retains the unit offset, but the order of
  unit input is exactly the rational cycle denominator, leaving the original
  integer exclusion unresolved.
tags: []
sources: []
created: 2026-10-26T04:57:36Z
updated: 2026-10-26T04:57:36Z
---

# research/models_computation/outside_lookout/abelian_stabilization

***

The tested implication is: a positive integer cycle produces an infinite
legal execution in a finite abelian network, while a halting theorem forbids
that execution. The finite network can be constructed and its halting
hypotheses matched. The proposed construction supplies only a finite
execution: repeating its firing vector requires a fresh unit input at every
site. Keeping that input
gives an exact denominator test, not a cycle exclusion.

## Source operation and reading scope

Bond and Levine's
[Abelian Networks I](https://lionellevine.github.io/abelian-networks-I-foundations.pdf),
author version dated February 12, 2016, Lemma 4.3, p. 14, compares a legal
execution with any complete execution: the legal execution cannot process
more of any letter. Its statement and short proof were checked against the
page image; the specialized firing proof below is self-contained.

Their
[Abelian Networks II](https://lionellevine.github.io/abelian-networks-II-halting.pdf),
author version dated August 4, 2015, Theorem 5.6, p. 15, characterizes halting
on every finite input to a specified initial state by the production
matrix's eigenvalues lying strictly inside the unit disk. That statement
was checked against the page image. Its general dependency chain was not
audited. The cyclic specialization below is derived directly.

Thus these sources supply operations with matched hypotheses; no general
source theorem is being imported as a Collatz conclusion.

## The exact cyclic network

Fix an odd integer \(m\ge3\), positive integers \(a_0,\ldots,a_{r-1}\),
and \(q_i=2^{a_i}\), with indices modulo \(r\). Define

\[
(Lz)_i=q_{i-1}z_i-mz_{i-1},\qquad
D=\prod_iq_i-m^r.
\]

A cycle satisfies \(Lx=c\mathbf1\). At site \(i\), a legal firing removes
\(q_{i-1}\) chips and sends \(m\) chips to site \(i+1\); it is allowed
when at least \(q_{i-1}\) chips are present. One site is allowed, with the
emitted chips returning to itself. Equivalently, each site is a unary
residue counter modulo \(q_{i-1}\), emitting \(m\) letters on a wrap.
The network is finite and locally irreducible; unary input makes each
processor abelian. These are actual source hypotheses, not analogies.

If \(R=\operatorname{diag}(q_{i-1})\), its production matrix is the weighted
cyclic shift with \(P_{i+1,i}=m/q_{i-1}\), and

\[
L=(I-P)R,\qquad P^r=\alpha I,\qquad
\alpha=\frac{m^r}{2^{\sum_i a_i}}.
\]

In particular its spectral radius is less than 1 exactly when \(D>0\).
For such a profile,

\[
L^{-1}=R^{-1}\frac{I+P+\cdots+P^{r-1}}{1-\alpha}
\]

has nonnegative entries. The row vector
\(w^t=\mathbf1^tL^{-1}\) is strictly positive. Each firing decreases the
nonnegative weighted chip total \(w^t\sigma\) by exactly 1. Every legal
execution from finite nonnegative input therefore terminates. This proves
the needed halting conclusion without the source's general theorem.

For completeness, the elementary least-action comparison also holds. If
an integer vector \(v\ge0\) would leave a stable configuration after its
prescribed firing counts, a legal execution cannot first exceed \(v_i\)
at site \(i\). Just before that firing it has fired \(i\) exactly
\(v_i\) times and every other site at most its prescribed count, so site
\(i\) has no more chips than in the proposed stable configuration. This
contradicts legality. Applying the comparison to two completed legal
executions proves uniqueness of the odometer and final state.

## What the unit input actually computes

Assume \(D>0\), and set \(x=L^{-1}\mathbf1>0\). Let
\(b_i=q_{i-1}-1\) be the maximal stable configuration. Stabilize
\(b+k\mathbf1\), for a positive integer \(k\), and call its odometer
\(u(k)\) and final configuration \(f(k)\). Its residual is

\[
e(k)=b-f(k)=Lu(k)-k\mathbf1\ge0.
\]

Then the exact equivalence is

\[
f(k)=b\quad\Longleftrightarrow\quad kx\in\mathbb Z^r,
\qquad f(k)=b\ \Longrightarrow\ u(k)=kx.
\tag{1}
\]

If the final state is \(b\), the balance equation and invertibility of
\(L\) give \(u(k)=kx\). Conversely, if \(v=kx\) is integral, it is a
nonnegative complete firing vector ending at \(b\). Least action gives
\(u(k)\le v\), while

\[
L(v-u(k))=-e(k)\le0.
\]

Multiplication by \(L^{-1}\ge0\) gives \(v-u(k)\le0\), hence equality.
This proves (1).

The first returning input size is therefore

\[
d=\operatorname{lcm}_i\operatorname{den}(x_i).
\]

It is also the order of \(\mathbf1\) in the finite quotient
\(\mathbb Z^r/L\mathbb Z^r\): membership of \(k\mathbf1\) in
\(L\mathbb Z^r\) is exactly integrality of \(kx\). This does not require
an imported critical-group theorem.

Composing the original branches gives

\[
x_0=\frac{B}{D},\qquad
B=\sum_{j=0}^{r-1}m^{r-1-j}\prod_{h<j}q_h.
\]

The denominators of all coordinates are equal. Indeed they divide the odd
integer \(D\), which is coprime to \(m\) and to every \(q_i\), and the
cyclic equations preserve the gcd of \(Dx_i\) with \(D\). Consequently
\(d=D/\gcd(B,D)\). The full network computation recovers the original
cycle denominator exactly.

## Deciding tests

[[research/models_computation/outside_lookout/evidence/_index|Exact executable
tests]] give the following results. The residual is \(e(1)\); coordinates
start at the named cycle entry.

| Map and start | \(\alpha\) | Unit-input odometer | Residual |
| --- | --- | --- | --- |
| 3x-1, 5 | 9/8 | halting hypothesis fails | not used |
| 3x-1, 17 | 2187/2048 | halting hypothesis fails | not used |
| 5x+1, 13 | 125/128 | (13,33,83) | (0,0,0) |
| 5x+1, 17 | 125/128 | (17,43,27) | (0,0,0) |
| 3x+1, 1 | 3/4 | (1) | (0) |
| 3x+1, 19/5 | 27/32 | (5,8,13) | (0,0,1) |
| 3x+1, 5/7 | 9/16 | (1,2) | (1,0) |

For the 19/5 cycle, five unit additions give odometer \((19,31,49)\)
and return to \(b=(7,1,1)\). None of the first four additions returns.
For the 5/7 cycle, the corresponding first return is at seven additions,
with odometer \((5,11)\). Both statements are recomputed for every input
size through the stated first return, using two legal firing orders.

The 3x-1 controls fail \(\alpha<1\), as expected from their negative
offset. The 5x+1 controls satisfy every halting hypothesis and return to
\(b\) after one unit addition. Thus halting cannot forbid such returns.
The rational 3x+1 cycles satisfy the same subcriticality and exact unit
equations as prospective integer cycles, while (1) detects their missing
integrality.

## Implication to the target and exact failure point

The proposed chain was a fixed positive integer cycle, then a nonhalting
legal execution, then a contradiction with subcriticality. The construction
does not establish the first arrow. The cycle's integer coordinates are a
**finite** legal odometer from \(b+\mathbf1\) to \(b\). Repeating it
requires external replenishment. The source halting theorem concerns a
fixed finite input, so it does not forbid the forced repetition. A transfer
asserted for arbitrary odd multipliers is false on both 5x+1 controls. No
nontrivial integer 3x+1 cycle is asserted as a counterexample.

The offset-sensitive repair would instead prove
\(e(1)\ne0\) for every primitive 3x+1 exponent profile with \(D>0\)
except \((2)\). Here primitive means not a repetition of a shorter list.
Together with (1) this would exclude all nontrivial positive integer cycles.
Conversely, such an exclusion makes that residual nonzero for every such
profile: if \(x\) were integral, the equations modulo 2 make each \(x_i\)
odd, so all the prescribed valuations are exact. This repaired supplier is
equivalent to the target. No theorem about legal firings obtained here
makes it easier than the denominator condition.

One fixed positive integer enters precisely at \(x\in\mathbb Z^r\) in
(1), with its cyclically determined exponents. The firing process itself
exists for every positive rational cycle. A word-family count, a density
estimate or a formal 2-adic identity cannot force the return at **one**
unit addition; the rational fixtures demonstrate the distinction.

The post-mortem is to reject both the halting-only transfer and the claim
that its exact-state repair already supplies progress on cycle exclusion.
Reopening requires a new 3-specific invariant of legal firing that forces
\(e(1)\ne0\) on every nonconstant primitive profile, with a reason beyond
the equivalent gcd test. It must admit the two returning 5x+1 controls.
No such invariant is supplied here. Enlarging the finite profile census
would not repair the missing implication.
