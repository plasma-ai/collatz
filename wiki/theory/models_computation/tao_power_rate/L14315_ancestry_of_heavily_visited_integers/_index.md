---
name: theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers
desc: |
  In any fixed invariant set of positive density, the scaled
  visitor density at a moving integer target has an inverse
  square tail up to a small power of the scale. Given a large
  value, the last qualifying inverse depth has a normal limit.
  All deepest witnesses follow the same biased bits up to tight
  final lengths. This gives no bound at a prescribed target.
tags: []
sources: []
id: L14315
statement: |
  Use T(2n)=n, T(2n+1)=3n+2 on positive integers. Let lambda(y)
  be the natural density of starts ever visiting y, Q(y)=y lambda(y).
  Let E have fixed positive natural density and x in E iff Tx in E.
  Draw v uniformly from E in (X,2X], optionally of prescribed parity.
  Use natural logs. Put c=ln(4/3)/2, gamma=ln 3-(4/3)ln 2,
  K=C/(2 gamma c^2) with the ordered cross term C of L13779.
  For some absolute a>0, whenever t tends to infinity and t<=X^a,
  Pr(Q(v)>t) is asymptotic to K/t^2. Condition on Q(v)>t.
  Call (n,x) qualifying if n>=0 integral, T^n x=v and v lambda(x)>t.
  Let D be the supremum of qualifying depths n, allowing infinity.
  Put L=ln t, d=(3/4)ln 3-ln 2, sigma^2=(3/16)(ln 3)^2.
  The probability of infinite D tends to zero and
  ((D-L/d)/sqrt(sigma^2 L/d^3), Q(v)/t) converges in law to
  independent standard normal and Pareto with survival u^(-2)
  for u>=1. The same holds with D replaced by the number of
  qualifying pairs.
  Read inverse words from v, with one for an odd predecessor.
  Put S_n=J_n ln 3-n ln 2 for J_n ones through n bits. Stop at
  the first S_n>=L-L^(1/4) or ceil(2L/d), whichever comes first.
  With probability tending to one there is exactly one qualifying
  stopped word. Jointly with the first floor(a ln X) forward
  departure bits at v, its law is within o(1) in total variation
  of independent bits of odd probability 3/4 stopped the same way
  times independent fair forward bits (first bit fixed if prescribed).
  There is a coupling with independent bits of odd probability 3/4
  stopped at tau=first n with S_n>L, in which all deepest witnesses
  match the walk through a common length m<=min(D,tau), with unique
  qualifying prefixes at every depth through m and both D-m and
  tau-m tight. Count failures at infinite D as infinite errors.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13779, L13814]
created: 2026-12-23T00:44:15Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|_proof]]: Approximate visitor densities by positive sums on finite
ternary cylinders. Identify their limit and compare all short
inverse words on one ternary argument. Control the entire
mass off a stopped path and couple nested stopping rules.

***

**At a large value of the scaled visitor density, the last
predecessors retaining a prescribed share of visitors have a
common history. Its odd bits have limiting bias $3/4$.**

## Statement

Use the shortcut $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers.
Let $\lambda(y)$ be the natural density of positive starts whose
path visits $y$ at some date, including date zero. Put
$Q(y)=y\lambda(y)$. Fix a set $E$ of positive natural density with
$x\in E$ exactly when $Tx\in E$. Sample $v$ uniformly from
$E\cap(X,2X]$, optionally restricting to either prescribed parity.

Use natural logarithms unless marked otherwise. With the ordered
cross term $C$ of L13779 put
$$
 c=\tfrac12\ln(4/3),\qquad \gamma=\ln3-\tfrac43\ln2,\qquad
 K=\frac C{2\gamma c^2}.
$$
There is an absolute $a>0$ such that as $t\to\infty$, $t\le X^a$,
$$
                       \Pr(Q(v)>t)\sim K/t^2.                    \tag{1}
$$

The following conclusions use the conditional law given $Q(v)>t$.
A pair $(n,x)$ qualifies if $n\ge0$ is an integer, $T^nx=v$ and
**$v\lambda(x)>t$**. The multiplier stays equal to the target $v$.
Let $D$ be the supremum of the qualifying depths $n$.
A qualifying periodic target gives $D=\infty$, an event of
conditional probability tending to zero. Write
$$
 L=\ln t,\qquad d=\tfrac34\ln3-\ln2>0,\qquad
 \sigma^2=\tfrac3{16}(\ln3)^2.
$$

**Depth and size.** We have
$$
 \left(\frac{D-L/d}{\sqrt{\sigma^2L/d^3}},\frac{Q(v)}t\right)
              \ \Longrightarrow\ (Z,V),                         \tag{2}
$$
where $Z$ is standard normal, $\Pr(V>u)=u^{-2}$ for $u\ge1$,
and $Z,V$ are independent. This holds also with the total number
of qualifying pairs in place of $D$.

**The stopped history.** Read an inverse word from $v$, one bit
for each predecessor, with one for odd. A word qualifies when its
length and final predecessor form a qualifying pair. Put
$S_n=J_n\ln3-n\ln2$ for $J_n$ ones in the first $n$ bits.
Stop each word at
$$
 \inf\{n\ge0\mid S_n\ge L-L^{1/4}\}\ \wedge\ \lceil2L/d\rceil.     \tag{3}
$$
With probability tending to one there is exactly one qualifying
stopped word. Its law together with the first $\lfloor a\ln X\rfloor$
forward departure bits starting at $v$ differs in total variation
by $o(1)$ from the following product law. Use independent bits
of odd probability $3/4$ stopped by (3) for the inverse word.
Independently take fair forward bits, fixing the first to the
prescribed parity when present. The exceptional samples may be
assigned a failure symbol.

**All deepest witnesses.** Couple the conditional sample to a
sequence of independent bits of odd probability $3/4$, now stopped
at $\tau=\inf\{n\ge0\mid S_n>L\}$. A coupling exists with a common
prefix of length $m\le\min(D,\tau)$ shared by this word and every
qualifying word at depth $D$ when $D$ is finite. At each depth
through $m$ this prefix is the unique qualifying word, and
$$
                      D-m=O_{\Pr}(1),\qquad \tau-m=O_{\Pr}(1).     \tag{4}
$$
Both errors count as infinite when $D$ is infinite. Tightness
means that for any tolerance the upper limiting probability of
exceeding a sufficiently large fixed bound is below that tolerance.

## What it says

The last qualifying depth is typically about $(\ln t)/d$ shortcut
steps. Two parent weights may be dependent. Their sum over a
stopped inverse tree still controls how much weight can be outside
one branch. The argument transfers this control from ternary digits
to actual integer targets with error smaller than the probability
in (1). It applies even within the basin of one.

## What it does not give

There is no assertion of uniqueness at the final depth, convergence
of depth moments, or a bound at a fixed exceptional target.
The range in (1) ends at a small power of $X$. Neither a cycle
nor an escape is excluded by these distributional conclusions.

## What was on file and what is new

L13779 gives the inverse square constant for Haar measure on the
ternary integers. [[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
bounds the chance of two large parent weights there.
[[theory/models_computation/tao_power_rate/L13835_depth_of_large_ternary_residuals/_index|L13835]]
obtains a normal transition for the first appearance of a large
offset. Its tilted gaps of mass $3\cdot4^{-g}$ are the spacings
between ones of the biased bits above.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
samples an inverse history at a fixed target, and
[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187]]
counts components by reciprocal mass in a graph stopped at a height.
Here the target is an ordinary integer sampled in a moving interval
and the depth is the **last** one above a visitor density threshold.

**The search behind "new".** The search on 2026-12-23 covered the
ledger, theory, research and library pages for visitor densities,
heavy visitors, ternary density tails, last qualifying depth and
large parent weights. The comparison is with the results above.
No outside literature search was made.

## Standing

Recorded at tier 0. The statement and argument come from working
notes on visitor densities and their inverse histories. Two Astra
readers separate from the writers and this card's author checked
the argument independently, one reconstructing it and the other
challenging the transfer and stopping steps. The card's author
derived the visitor decomposition, the positive approximation,
the conditional laws and the coupling. The following inputs are
used at tier 0 without rederiving their proofs. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives convergence in total variation at the first tilted minimum
and bounds its limiting weights.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) to (3)]]
gives strict arrival counts, their reciprocal sums and the
progression law for the invariant set.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]]
supplies the limiting ternary density and its tail constant.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|proof]]
check the end of the weak tilt tests, the correction on a cycle,
and the uniform margins for homogeneous word tests. Identify the
limit on the same ternary argument at every parent. Compare the
combined exceptional probability with $t^{-2}$ before conditioning.
Finally check the excess over threshold on the whole stopped tree
and the nesting of the partitions in the coupling. No numerical
input is needed.

## Roadmap

Controlling selected targets with unusually large visitor mass
would require an estimate that retains the exceptional paths from
the tilted minima. Their contribution here is small only outside
an exceptional set.
