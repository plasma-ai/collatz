---
name: theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site
desc: |
  A block of odd starts shares a left site. On their partners
  6x+1 the average of each fixed bounded mark with finitely
  many defects tends in mean square to its ordinary mean.
  First meetings at 8 have a positive limiting mean fraction
  and a conditional uniform law for the difference of dates.
  This applies the separated scales estimate at one block width.
tags: []
sources:
- Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem.
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1).
id: L14216
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. Use T(2n)=n, T(2n+1)=3n+2 on positive integers.
  Fix epsilon>0. As integers L tend to infinity put W=floor(L^(3/5)),
  B=2L+24, Z=2^floor(epsilon L). Use one uniform integer Z<=z<2Z
  for all integers L-W<=m<=L. Put h_m=39+3m,
  x_m=2^(h_m) 3^(B-22-2m) z-241, y_m=6x_m+1, A=3^B z-5
  and Y_m=3^(B+m-2) z-1. Then T^(h_m) x_m=A and T^(h_m+1) y_m=Y_m.
  Fix any bounded real f with f(Tn)=f(n) except at finitely many n.
  Its mean on 1,...,N tends to a limit rho as N tends to infinity.
  For all sufficiently large L, f(x_m)=f(A) for all z,m. E_z f(A)
  tends to rho. For each fixed closed interval I of positive length
  in [0,1], the average of f(y_m) over (L-m)/W in I tends to rho
  in mean square over z.
  Let V_a indicate ever visiting a including time zero and lambda_a
  be its limiting mean. Write tau for the first date at 8. Let E_m
  mean both paths from x_m,y_m visit 8 and their strict prefixes
  before 8 are disjoint. Let M be the fraction of m satisfying E_m.
  Then M-lambda_16 V_5(A)-lambda_5 V_16(A) tends to zero in mean
  square over z, and E_z M tends to 2 lambda_5 lambda_16>0.
  Set theta=log_2 3, gamma=1-theta/2, R_A=log_2(3^B Z) and
  R_m=R_A+theta(m-2). For m uniform independently of z, given E_m,
  (tau(x_m)-h_m-R_A/gamma)/sqrt(L) and
  (tau(y_m)-h_m-1-R_m/gamma)/sqrt(L) are tight.
  Conditional on V_a(A)=1 for either a=5 or a=16,
  the empirical law over m satisfying E_m of
  (tau(y_m)-tau(x_m)-1-theta(L-2)/gamma)/W tends weakly in
  probability to uniform on [-theta/gamma,0]. The probability
  of an empty sample under either conditioning tends to zero.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13795, L14125, L14131, L14135, L14137]
created: 2026-12-22T23:10:53Z
updated: 2026-12-22T23:14:57Z
---

# theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_proof|_proof]]: Lift two signed prefixes, remove one progression for each
pair of partners and use the separated scales lemma at zero
translation. Distinct parents characterize first meetings at
8. The variation of the right height gives the delay law.

[[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence/_index|evidence/]]: Exact signed prefixes, their lifts at 10,752 positive pairs
and a comparison of the entry parents of 8 with the actual
common sites. Quick mode covers 1,536 pairs.

***

**All left paths pass through one site, while the marks on
their partners recover the ordinary mean across a growing block.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
On the positive integers use $T(2n)=n$, $T(2n+1)=3n+2$.
Fix $\epsilon>0$ and let the integer $L$ tend to infinity. Put
$$
 W=\lfloor L^{3/5}\rfloor,\qquad B=2L+24,\qquad
 Z=2^{\lfloor\epsilon L\rfloor}.
$$
Choose one uniform integer $z$ in $[Z,2Z)$. For all integers
$L-W\le m\le L$ use this same $z$ and set
$$
 \begin{aligned}
 h_m&=39+3m,&
 x_m&=2^{h_m}3^{B-22-2m}z-241,& y_m&=6x_m+1,\\
 A&=3^Bz-5,& Y_m&=3^{B+m-2}z-1 .
 \end{aligned}
$$
Then $T^{h_m}x_m=A$ and $T^{h_m+1}y_m=Y_m$.

**Marks.** Fix a bounded real function $f$ on the positive
integers with $f(Tn)=f(n)$ except at finitely many $n$.
Its ordinary mean $\rho=\lim_{N\to\infty}N^{-1}\sum_{n=1}^N f(n)$
exists. For all sufficiently large $L$ we have $f(x_m)=f(A)$
for every $z,m$, and $\mathbb E_z f(A)\to\rho$. For any fixed
closed interval $I\subseteq[0,1]$ of positive length let
$\mathcal M_I=\{m\mid L-W\le m\le L,\ (L-m)/W\in I\}$.
Then
$$
 \mathbb E_z\left|\frac1{|\mathcal M_I|}
       \sum_{m\in\mathcal M_I} f(y_m)-\rho\right|^2\longrightarrow0 .
$$

**First meeting at 8.** Let $V_a$ indicate visiting $a$ at
a nonnegative date and write $\lambda_a$ for its ordinary mean.
Let $\tau$ be the first date at 8, infinite on a miss. Write
$E_m$ for the event that both $x_m,y_m$ visit 8 and their paths
strictly before those visits are disjoint. The dates may differ.
For the fraction $M=(W+1)^{-1}\sum_m 1_{E_m}$,
$$
 \begin{aligned}
 M-\lambda_{16}V_5(A)-\lambda_5 V_{16}(A)
   &\longrightarrow0\quad\text{in mean square over }z,\\
 \mathbb E_z M&\longrightarrow2\lambda_5\lambda_{16}>0 .
 \end{aligned}
$$

**Arrival times.** Put $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$R_A=\log_2(3^B Z)$ and $R_m=R_A+\theta(m-2)$.
Choose $m$ uniformly in the block independently of $z$.
Conditional on $E_m$,
$$
 \begin{aligned}
 \tau(x_m)&=h_m+R_A/\gamma+O_{\Pr}(\sqrt L),\\
 \tau(y_m)&=h_m+1+R_m/\gamma+O_{\Pr}(\sqrt L).
 \end{aligned}
$$
Each error divided by $\sqrt L$ is tight. In particular the two
dates divided by $L$ tend in probability to
$3+(2\theta+\epsilon)/\gamma$ and $3+(3\theta+\epsilon)/\gamma$,
respectively.

Now condition on $V_a(A)=1$ for either $a=5$ or $a=16$.
For the sampled $z$, give equal mass to each $m$ satisfying
$E_m$. The empirical distribution of
$$
 \frac{\tau(y_m)-\tau(x_m)-1-\theta(L-2)/\gamma}{W}
$$
tends weakly in probability to the uniform law on
$[-\theta/\gamma,0]$. That is, the empirical mean of each
fixed bounded continuous test tends in probability to its
integral against that law. The probability of no such $m$
tends to zero, so one may use a point mass at zero in that case.

## What it says

Each $x_m$ is odd and $2\bmod9$. Adjacent left starts join early,
with $T^{18}x_{m+1}=T^{15}x_m$ for $m<L$. The right heights vary
across the block by more than the scale of the individual time
errors. First meetings at 8 require opposite entries through 5
and 16. Visits through 5 on one path and 85 on the other give
a subfamily, since 85 reaches 16.

## What it does not give

The time bounds concern a uniform index. There is no simultaneous
bound on the largest error. The mean square assertion covers fixed
bounded marks and the stated unweighted intervals. It gives no
joint independence of the partner list. All pairs meeting at 8
reach one. The indicator of visiting 5 already has just one
defect and can disagree on these pairs. No conclusion forces
different eventual components or convergence of every start.

## What was on file and what is new

The separated scales lemma in
`paper/parts/p02_two_starts/shifts_and_residues.tex`,
used in [[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_proof|L14137, proof §4]],
already covers the required real products at zero translation.
L14137 and L14165 treat macroscopic additive shifts. L14138
holds the polynomial inputs fixed. L14141 gives an almost sure
average at ratio three over the first $N$ indices. An error
$o(N)$ in that sum need not be small on a moving block of length
comparable to $N^{3/5}$. The application here chooses integer
pairs with one exact left site, transfers the right block to
those real products and counts first meetings with both dates.

**The search behind "new".** The comparison on 2026-12-22
covered the ledger, theory, research and library pages for
shared or common left sites, first meetings at 8, $-1445$,
$39+3m$, $6x_m+1$, geometric sampling and separated scales.
It includes the accompanying paper's two-start estimates.
There was no outside literature search or priority assessment.

## Standing

Proved at tier 0 on the stated input, recorded by Plasma AI.
The construction and timing argument come from work on marks
with finitely many defects. A separate reader (Astra), independent
of the writer and the author of this card, checked the argument
at this width, including the use of the separated scales lemma,
the two parents and the conditional distribution of dates.
The [[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_proof|proof]]
derives the prefix identities, the mean square estimate and
the meeting and time laws from the following inputs. It takes
the analytic estimates as stated. No independent verification
record or formal proof is filed.

**Dependency roles.** All five claims below are used at tier 0.
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
gives the limiting law for a mark. Its proof identifies the
completed labels and the paper's `lem_separated_scales`,
which supplies the centered products in (3) of the proof here.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes a power-of-three progression for one input or a pair.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the error of rounding to the common real sample.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives positive densities once existence is known, using odd
targets 5 and 85.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
controls the first date at the fixed target 8 on hits.

The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem on p. 741 of Corvaja and Zannier]]
enters L14125 with modulus supported at three. The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|form in Evertse and Ferretti (1.1)]]
enters the paper's separation of frequencies through the bound
on occupied cells. Both use fixed systems over $\mathbb Q$
at $\infty,2,3$. The library checked the statements against the
print and imports the theorem without verification of its proof.

## How to verify

In the proof check the extra right step, the slope bound for
each pair of right inputs, the incomplete binary period, and
the range of (3). For the delay law check the normalization by
the number of actual meetings. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence/_index|integer checks]]
cover the signed prefixes, 10,752 positive pairs and the
criterion for first meeting at 8 on those pairs. The limiting
arguments require the proof.

## Roadmap

The block and clock assertions hold on the stated input.
For a binary invariant of mean strictly between zero and one,
the right average stays away from both possible left values
with probability tending to one. A further step would be to
force component agreement for all but a vanishing fraction
of partners on a positive fraction of the parameters.
