---
name: theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock
desc: |
  A Gaussian transition for dependence between initial and final
  residues at odd returns. One bit of timing information can
  change the limit.
tags: []
sources: []
id: L14091
statement: |
  Sample positive odd inputs by natural density first. Take X,Y
  the residues mod 2^a 3^b initially and after t odd returns,
  a>=1, b>=0, t>=1. Put D equal to the total number of halvings
  and F=a-1+b log_2 3. Report a prescribed label L=g(D) with
  at most B values on D>F. The total variation distance of the
  conditional law of (Y,L) given X from the marginal law equals
  1 minus the sum over labels i of min(Pr(D>F,L=i|X),Pr(L=i))
  up to root mean square error O(sqrt(B) t^(-1/8)) over X.
  The constant is uniform in a,b,t,g. With no label the mean
  distance equals Phi((F-2t)/sqrt(2t))+O(t^(-1/8)), where Phi
  is the standard normal distribution function. If a-1=t
  and F=2t+O(1), reporting whether D<=F changes the limiting
  mean distance from 1/2 to 5/8.
  [map: positive odd Syracuse]
status: proved
tier: 0
depends_on: [L13756, L14031]
created: 2026-12-17T23:59:12Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock/_proof|_proof]]: Condition on the visible binary digits, then average the
translated gap measures over the input. Use the lengths
of real sections to control the diagonal terms.

***

**A residue loses information about the start when the number
of halvings passes the bit size of the observation.** Knowing
even one bit about the duration can change the answer.

## Observation

Take the odd part of $3x+1$ at each odd return. For integers
$a\ge1$, $b\ge0$, $t\ge1$, sample by natural density among
all positive odd inputs, including multiples of three. Take
this limit before varying the parameters. Record the residues
$X$ initially and $Y$ after $t$ returns, both modulo $2^a3^b$.
Put
$$
 A=a-1,\qquad \theta=\log_2 3,\qquad F=A+\theta b .
$$
Let $D$ be the number of halvings over the $t$ returns.
Choose a function $g$ of the duration and record $L=g(D)$.
Write $\delta(X)$ for the total variation distance between
the conditional law of $(Y,L)$ given $X$ and the marginal
law of $(Y,L)$. Use the convention with maximum distance one.

## Result

For each label $i$ set
$$
 u_i(X)=\Pr(D>F,L=i\mid X),\qquad v_i=\Pr(L=i).
$$
If $g$ takes at most $B\ge1$ values on integers greater than
$F$, then
$$
 \left\|\delta(X)-1+\sum_i\min\{u_i(X),v_i\}\right\|_{L^2(X)}
       \ll \sqrt B\,t^{-1/8}.                                   \tag{1}
$$
The constant is absolute. The rule may depend on $a,b,t$.
It must be the same for every input. The sum includes all
labels, even those used only for short durations. The error
vanishes for $B=o(t^{1/4})$.

If the label is constant, the approximation to each row in
(1) is $\Pr(D\le F\mid X)$. With $\Phi$ the standard normal
distribution function,
$$
 \mathbb E\delta(X)=
 \Phi\left(\frac{F-2t}{\sqrt{2t}}\right)+O(t^{-1/8}).            \tag{2}
$$
This mean is also the distance of the joint law from the
product of its two marginals. For $a=1$ the same formula holds
with error $O(\sqrt B\,t^{-1/8})$ for every label as in (1).

For $A=t$ and $F=2t+O(1)$ the mean in (2) tends to $1/2$.
Reporting just the flag $D\le F$ makes the mean tend to $5/8$.

## Roadmap

[[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_index|L13793 (2)]] retains the exact total for one
geometric gap word. At $a=1$, $b\ge t$, retaining $D$ would
give its distance in every input row, divided by two. Indeed
the shift at that total is a multiple of $3^t$, and the
reference law fills the digits above $t$ uniformly. The
translation can then be undone separately at each total.
The matching upper bound at the transition for that experiment
remains open here.

The proof uses joint digit mixing from
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, (E2) and (E3)]]
and the average over all addresses in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 2]].
It combines the real spacing argument of Plasma AI with
orthogonality between different durations of one word.
The estimate averages over inputs. It gives no bound for an
individual exceptional starting integer.
