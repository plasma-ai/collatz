---
name: theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence
desc: |
  For a fixed affine pair, the probability of never agreeing
  in site and adjusted odd count has an explicit leading constant.
  Conditional on failure, the two eventual meeting components
  have the limiting law of independent samples.
tags: []
sources: []
id: L14311
statement: |
  Use the positive shortcut T(2x)=x, T(2x+1)=3x+2 and let
  J_m count the odd inputs before step m. Fix integers a>=0
  and I with (a,I) different from (0,0). Set v=3^a u+I,
  D_j=a+J_j(v)-J_j(u). Let tau be the first j>=0 with
  D_j=0 and T^j u=T^j v, or infinity if absent. In the
  fair experiment at m sample u modulo 2^m uniformly,
  taking any lifts with both inputs positive. Then
  L=lim E_fair |D_m|=a+sum_(j>=0) Pr_fair(D_j=0,D_(j+1)!=0)
  is finite and positive, and sqrt(m) Pr_fair(tau>m)
  tends to 2L/sqrt(pi). For u uniform on the positive
  integers through X with v>0, put gamma=1-(log_2 3)/2.
  Then Pr(tau=infinity) is asymptotic to
  2L sqrt(gamma/(pi log_2 X)).
  Assume the finite-place rational Subspace Theorem for
  the following conclusions. Let C(x) be the meeting
  component allowing arbitrary time offsets and mu its
  limiting law on uniform positive inputs through X.
  Conditional on tau=infinity
  the joint law of C(u),C(v) tends in total variation to
  mu times mu. Both integer conclusions hold uniformly
  on restricting u to any one residue modulo q<=X^(1-epsilon)
  for each fixed 0<epsilon<1 and q supported on a fixed
  finite set of odd primes.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14125, L14135]
created: 2026-12-23T00:48:48Z
updated: 2026-12-23T03:11:45Z
---

# theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_proof|_proof]]: Estimate the surviving mass on fair low bits and retain
a large count gap at the cut. Two bounded visits rule out
later agreement. Separated scales give the component law.

***

**For two fixed affine starts, the leading constant for permanent
failure of a meeting with equal adjusted counts is determined by
departures from ties on fair low bits.**

## Statement

On positive integers let $T(2x)=x$, $T(2x+1)=3x+2$ and let $J_j(x)$
count the odd inputs $T^i x$ for $0\le i<j$. Put
$\theta=\log_2 3$ and $\gamma=1-\theta/2$.
Fix integers $a\ge0$ and $I$ with $(a,I)\ne(0,0)$. Write
$$
 v=3^a u+I,\qquad D_j=a+J_j(v)-J_j(u),\qquad
 \tau=\inf\{j\ge0:T^j u=T^j v,\ D_j=0\}.
$$
Take $\tau=\infty$ if the set is empty. Both equalities persist
once they hold together.

**Fair bits.** For a test through date $m$ take $u$ uniform
modulo $2^m$, using any positive lifts with $v>0$. The counts and
the event $\tau>m$ depend only on these bits. Then
$$
 \begin{aligned}
 L_{a,I}&=\lim_{m\to\infty}\mathbb E_{\rm fair}|D_m|\\
        &=a+\sum_{j\ge0}\Pr_{\rm fair}(D_j=0,\ D_{j+1}\ne0)
            \ \in(0,\infty),\\
 \sqrt m\,\Pr_{\rm fair}(\tau>m)&\longrightarrow
             2L_{a,I}/\sqrt\pi .                               \tag{1}
 \end{aligned}
$$

**Positive integers.** Take $u$ uniformly from the integers
$1\le u\le X$ with $v>0$. There is no upper cutoff on $v$. Then
$$
       \Pr(\tau=\infty)\sim
            2L_{a,I}\sqrt{\frac{\gamma}{\pi\log_2 X}} .          \tag{2}
$$

**Components and progressions.** Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
for the following conclusions. Put $x,y$ in the same component
if $T^i x=T^j y$ for some $i,j\ge0$. Denote the component by
$C(x)$ and the natural probability law on components by $\mu$.
For the sample in (2),
$$
 \mathcal L(C(u),C(v)\mid\tau=\infty)
      \ \longrightarrow\ \mu\otimes\mu
          \quad\text{in total variation}.                     \tag{3}
$$
Both (2) and (3) hold uniformly on restricting $u$ to one
prescribed class modulo $q\le X^{1-\epsilon}$, for any fixed
$0<\epsilon<1$ and fixed finite set of odd primes containing
all prime divisors of $q$.

## What it says

At fixed shift $k>0$ the number of $u\le X$ for which $u,u+k$
never agree simultaneously in site and odd count is asymptotic
to $2\sqrt{\gamma/\pi}\,L_{0,k}X/\sqrt{\log_2 X}$. This remains
true if all positive inputs reach one. For example $1,4$ both
reach two at date one with odd counts one and zero. Their counts
remain different forever.

By (3), among permanent failures the limiting probability that
the two inputs are in different components is
$1-\sum_A\mu(A)^2$, summing over the components $A$.

## What it does not give

The theorem leaves the support of $\mu$ open. It supplies no
uniform asymptotic for parameters $a,I$ varying with $X$ and
no criterion for a given pair to agree at a later date.

## What was on file and what is new

L13875 gives the factor $L_{0,k}$ for comparison of unequal
outputs at one common date. L14135 gives bounds and a limit for
a moving count offset on fair bits. L14181 concerns the first
agreement among at least three paths on a common random binary
input. In `paper/parts/p02_two_starts/pair_law.tex` the remark
**The constant for a shift** gives the coefficient at $a=0$,
$I>0$. Theorem **Permanent disagreement** and
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
allow the parameters to grow and give the conditional law of
completed labels. Here (2) and (3) give the fixed-parameter law
on a wider range of progressions.

**The search behind "new".** The search on 2026-12-23 covered the
ledger, theory, research and library pages for permanent failure,
disagreement, balanced fusion, moving offsets, fixed shifts and
separated scales. It also covered the two-start paper's comparison
of fair bits and integer paths. No outside literature search was made.

## Standing

Proved, tier 0. The statement and argument come from working notes
on two affine paths. Two Astra readers independent of the writer
and the card's author reconstructed and challenged the permanent
failure estimate and the conditional law, including progressions.
The card's author derived (1) to (3) using the estimates below.
The paper inputs were checked for scope and used as stated.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives the finite-time bounds and error-function limit for (1)
and controls a translation after the cut in (2) and (3).
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives the component law by mapping the minimizing site to its
component.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes the two odd moduli after exposing a common binary prefix.

In `paper/parts/p02_two_starts/pair_law.tex` the lemma
`pair_law_cutoff` compares bounded tests of both delayed paths
and `pair_law_visit` in the proof of `pair_law_continuation`
supplies visits to a bounded set. In the same directory
`shifts_and_residues.tex`, `lem_separated_scales`, supplies the
centered two-row estimate for (3). The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is imported with the statement checked in the library. For the
separated scales estimate, `lem_occupied_cells` uses fixed
rational forms at infinity, two and three. For the progression
comparison the places also include the fixed prime support of $q$.
These applications use fixed dimension at each fixed tolerance.
The unrestricted probability in (2) requires neither comparison.

## How to verify

In the [proof](_proof.md) check the factor two in the tangent of
the error function and the replacement of the fair duration by
$\log_2 X/\gamma$. Check that the restart comparison is used on
unconditional means. The later errors from separating the two
scales and removing a progression each multiply the probability
of surviving a prefix.

## Roadmap

It remains to determine whether $\mu$ is concentrated on the
component of one. Positive probability of permanent failure for
large samples is compatible with that conclusion.
