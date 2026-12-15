---
name: theory/g2_divergence/L13886_descent_with_adaptive_corrections
desc: |
  Except for a set of power-saving size, a positive shortcut path
  falls below a fixed power of its start in logarithmic time even
  with adaptive corrections of small total logarithmic cost.
tags: []
sources: []
id: L13886
statement: |
  Let T(2v)=v, T(2v+1)=3v+2 on positive integers and a=0.90679804.
  Fix 0<u<1 and epsilon>0. There are ineffective A,delta>0 such
  that at most O_{u,epsilon}(V^(1-(1-a)u+epsilon)) positive
  integers x<=V admit a positive integer path y_0=x,...,y_n with
  n=ceil(A log_2 x), all y_i>=x^u and total correction cost
  sum_{i<n} log_2(1+|y_(i+1)-T(y_i)|)<=delta log_2 x.
  The bound allows adaptive corrections, repeats and mergers.
  The exceptional exponent can be taken to be 0.9534 at u=1/2
  or 0.9068 at u=0.99998. Use the finite-place rational Subspace
  Theorem and the stated integer vector checks.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13799]
created: 2026-12-15T07:04:47Z
updated: 2026-12-15T07:05:45Z
---

# theory/g2_divergence/L13886_descent_with_adaptive_corrections

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|_proof]]: Two finite local norm estimates bound the number of distinct
endpoints for a common schedule. A height minimum controls the
number of starts per endpoint before summing over schedules.

[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/evidence/_index|evidence/]]: Check the four-point and pair inequalities and the rational exponent comparisons.

***

**A small total cost of adaptive corrections still permits a power saving in the number of starts avoiding descent.**

## Statement

Write $T(y)=(3^e y+e)/2$ for $e=y\bmod 2$. All logs are binary.
A path consists of positive integers $y_0=x,y_1,\ldots,y_n$.
Put $c_i=y_{i+1}-T(y_i)$ and $E=\sum_{i<n}\log(1+|c_i|)$.
Repetitions and mergers are allowed.

Let $a=0.90679804$. For fixed $0<u<1$ and $\epsilon>0$ there
are $A,\delta>0$ such that
$$
 \#\{x\le V:\ \exists\text{ such a path with }
 n=\lceil A\log x\rceil,\ E\le\delta\log x,\
 \min_{0\le i\le n}y_i\ge x^u\}
       \ll_{u,\epsilon} V^{1-(1-a)u+\epsilon}.                   \tag{D}
$$
The starts counted are positive integers. Outside this one exceptional
set every allowed choice of corrections forces a drop below $x^u$,
even if the choices depend on the entire path. The constants are
ineffective and can differ between the two applications.

| Required drop | Exponent before the loss | Reported upper exponent |
| --- | --- | --- |
| Below $x^{1/2}$ | $0.95339902$ | $0.9534$ |
| Below $x^{0.99998}$ | $0.9067999040392$ | $0.9068$ |

Taking $\epsilon=5\cdot10^{-8}$ suffices for both. Neither application
requires a strict improvement to $a$.

The proof uses the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
and two computer-assisted inequalities for positive integer vectors.

## What it says

The exceptional set contains every start from which even one
allowed sequence of corrections can avoid the drop. Outside that
set the conclusion holds for every sequence of corrections,
including choices based on the preceding states.

## What it does not give

An individual start can remain exceptional. A family reaching a
fixed successor might already have fallen below the required
height before arriving there. The estimate excludes neither all
escaping paths nor all extra cycles.

## What was on file and what is new

[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]]
uses separation at selected dates to count distinct images.
[[theory/g2_divergence/L13884_joint_images_of_affine_inputs/_index|L13884]]
allows a fixed number of edited sites in each map and counts joint
records. Here two different matchings on the same family sharpen
the exponent. Bounding the number of starts per endpoint and
counting the correction schedules allow a different path for each
start. The graph inequality also used in L13799 is proved below.

## Standing

Tier 0. The finite-place theorem is used in fixed dimension before
refining the observations. The two integer checks and the rational
comparisons are part of the proof. The argument does not assume
any conjectural descent or orbit density statement.

## How to verify

Run the [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/evidence/_index|full evidence]].
Check the change of root in the local four-point estimate and the
two lift cases. In the second matching count the last residue in
both the matched alphabet and the graph. Finally check the cost
of the union over schedules after fixing the time horizon.

## Roadmap

The [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|proof]]
gives the two local estimates, constructs one limiting family,
and proves the three inequalities (M1) on that family. The last
section passes from endpoints to starts.
