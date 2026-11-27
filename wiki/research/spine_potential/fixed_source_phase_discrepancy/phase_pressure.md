---
name: research/spine_potential/fixed_source_phase_discrepancy/phase_pressure
desc: "Exact coalesced Fourier formulas retain positive lifts and cut atoms; complete-period pressure improves while absolute and levelwise energy estimates lose the essential phase."
tags: []
sources: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:26:30Z
---

# research/spine_potential/fixed_source_phase_discrepancy/phase_pressure

***

Use the literal coalesced profile and packing notation from the
[[research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport|endpoint construction]]:
$s=\log_3(4/3)$, $c=4/3$, $b=2^{-s}$, $A=7/6$, $\kappa=bA$,
$q=3^n$ and $L=6^n$.
The [[theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_index|period-pressure theorem]]
proves $P_n=\sum_{r=1}^q4^{h_n(r)}\le\rho^n$ with
$\rho=3(67/25)^{6/7}<7$.
All identities below are author-recorded derivations. Their complete-period
gain does not bound the source phase at the start of that period.

## Exact cumulative phase with every jump cut

Use positive representatives $r=1,\ldots,q$, including $r=q$ for zero.
Counting the endpoint progression of height $h=h_n(r)$ gives

$$
\mathcal J_n(t)=
 \sum_{r=1}^q c^h\left\lfloor t3^h/L+1-r/q\right\rfloor
 =\frac{P_n}{L}t+B_n(t),
\tag{1}
$$
$$
B_n(t)=\sum_{r=1}^q c^h
       \left(1-r/q-\{t3^h/L+1-r/q\}\right).
$$

In particular $B_n(0)=0$ and the fractional part at an integer is zero,
so the whole jump is included. The packing deficit is exactly
$(A^n-P_n/L)t-B_n(t)$.

Write $e(u)=\exp(2\pi iu)$ and
$A_{n,h}(k)=\sum_{r:h_n(r)=h}e(-kr/q)$.
The symmetric sawtooth series gives $B_n(t)$ as the sum over $h$ of
$c^h$ times

$$
\sum_{r:h_n(r)=h}(1/2-r/q)
+\sum_{k\ne0}\frac{A_{n,h}(k)e(kt3^h/L)}{2\pi ik}
+\frac12\#\{r:h_n(r)=h,\ t3^h/L-r/q\in\mathbb Z\}.
\tag{2}
$$

The half-atom term corrects the midpoint value of the symmetric series.
The constant source-phase term also remains. The expression means a
finite sum over levels of symmetric series; absolute convergence is not
asserted.

The absolute estimate
$B_n(t)\le B_n^+=\sum_rc^h(1-r/q)\le R_n(c)$
proves packing only on the all-depth large-threshold region

$$
t\ge\frac{26^n+3\cdot18^n}{7^n-3^n},\qquad n\ge1.
\tag{3}
$$

Indeed L7782 gives slope gap at least $(7^n-3^n)/(4L)$ and
$R_n(c)\le[(13/3)^n+3\cdot3^n]/4$.
At $n=1,t=4/3$ this estimator already fails its required payment:
$B_1^+=10/9$ exceeds the allowed $2/9$, whereas the actual $B_1$ is zero.
This refutes the sufficiency of the absolute estimator, not its upper-bound
inequality or the actual packing assertion.

## Finite Fourier expansion at a fixed Laplace scale

Let $N_{n,h}=\#\{r:h_n(r)=h\}$ and $\alpha_h=z2^n/3^h$.
Summing each positive endpoint progression and then using finite Fourier
inversion gives

$$
C_n(z)=b^n\sum_{r=1}^q
 \frac{c^{h_n(r)}e^{-\alpha_{h_n(r)}r}}
      {1-e^{-\alpha_{h_n(r)}q}}
=\frac{b^n}{q}\sum_hc^h\sum_{k=0}^{q-1}
 \frac{A_{n,h}(k)}{e^{\alpha_h-2\pi ik/q}-1}.
\tag{4}
$$

The geometric series starts at endpoint one, preserving the positive zero
lift. All series in this derivation converge absolutely for $z>0$.
Its zero-frequency term satisfies

$$
0\le M_n(z)\le\frac{b^nP_n}{z6^n}
 \le\frac{\kappa^n}{z}(\rho/7)^n.
\tag{5}
$$

The signed nonzero modes are the remaining arithmetic boundary.

## A valid energy estimate with an insufficient growing upper bound

Set $K_h(k)=(e^{\alpha_h-2\pi ik/q}-1)^{-1}$.
Parseval and the geometric series give exactly

$$
\sum_{k\ne0}|A_{n,h}(k)|^2=qN_{n,h}-N_{n,h}^2,
$$
$$
V_h:=\sum_{k\ne0}|K_h(k)|^2
 =\frac{q\coth(q\alpha_h/2)}{e^{2\alpha_h}-1}
  -\frac1{(e^{\alpha_h}-1)^2}.
\tag{6}
$$

For the second identity, summing over frequencies retains exactly the
pairs of positive geometric-series indices equal modulo $q$.
Consequently

$$
C_n(z)\le M_n(z)+\frac{b^n}{q}
 \sum_h c^h\sqrt{(qN_{n,h}-N_{n,h}^2)V_h}.
\tag{7}
$$

This inequality is valid, but its right side cannot supply a bounded
one-scale estimate. The all-odd height has $N_{n,n}=1$ and sole phase
$r=q-1$. If $\alpha\le1/4$ and $q\alpha\ge8$, then
$e^{2\alpha}-1\le4\alpha$, $e^\alpha-1\ge\alpha$, and
$\coth(q\alpha/2)\ge1$, so $V_h\ge q/(8\alpha)$.
Using $q-1\ge q/2$, the squared contribution of this level to (7),
divided by $(\kappa^n/z)^2$, is at least

$$
\frac z{16}(96/49)^n.
\tag{8}
$$

The actual contribution of that level is instead

$$
\frac{(3/2)^{sn}
 e^{-z[2^n-(2/3)^n]}}{1-e^{-z2^n}},
\tag{9}
$$

which retains the large price of the moving all-odd source.

Removing (9) exactly and applying (7) to the other levels also fails.
For $n\ge2$, the endpoint $r=3^{n-1}-1$ has exactly height $n-1$:
$n-1$ odd inverse branches followed by one even branch realize it,
and it is not the all-odd phase modulo $3^n$.
Thus $N_{n,n-1}\ge1$. Multiples of three have height zero, so
$N_{n,n-1}\le2q/3$. The remaining squared relative estimator is at least

$$
\frac z{128}(96/49)^n.
\tag{10}
$$

Both lower bounds exceed one at $n=22,z=1/100$ and grow thereafter.
The raw upper-estimator terms themselves grow exponentially:
their squared exponential factor is $b^2c^2(3/2)>4/3$, since $s<1/2$.
This rules out the specified sufficient norm, not a signed estimate.
[[theory/models_computation/pair_trace/L7783_few_even_bit_pressure/_index|The few-even arithmetic bound]]
instead pays the top three height layers uniformly at a single scale.
It does not make this same norm adequate for the remaining layers.

## Scope of phase-invariant moment and energy information

For an odd additive constant $B$ coprime to three, define formal inverse
heights $\widetilde h_{n,B}$ by allowing integer preimages of either sign.
Every inverse word congruence scales by $B$, so

$$
\widetilde h_{n,B}(Br\bmod3^n)=h_n(r).
\tag{11}
$$

Hence the full height distribution and all moments $R_n(v)$ are
unchanged. The complete jump measure of (1) on the grid of denominator
$3^{2n}$ is pushed forward by multiplication by $B$ modulo that grid:
at height $h$, its atoms are $(r+jq)3^{n-h}$ and multiplication by the
unit $B$ permutes the available lifts. Its unweighted discrete Fourier
energy is unchanged. An ordered frequency weight need not be invariant.

The positive $3x+13$ map nevertheless has the ordinary cycle

$$
211,323,491,743,1121,1688,844,422,211.
$$

Its five-odd, eight-step packing multiplier is
$6718464/5764801>1$, and 36 repetitions violate (P).
For any prescribed $k\ge1$, let

$$
d=3^{k-1},\quad \ell=8d,\quad o=5d,\quad
B_k=2^\ell-3^o,\quad m_k=3^o-2^o.
$$

Then $B_k>0$ and $B_k\equiv1\pmod{3^k}$.
The latter follows inductively from $2^8\equiv1\pmod3$.
The source $m_k$ takes $o$ odd steps followed by $\ell-o$ even steps
and returns to itself. To check the parity, use
$m_k+B_k=2^o(2^{\ell-o}-1)$: before each of the first $o$ steps this
shifted state is even, so the unshifted state is odd; afterward the
state is $2^{\ell-o}m_k$. All states are positive.
The comparison
$(6718464/5764801)^{36}>3^5$ implies a 36-repetition packing failure
for every $k$, since $m_k<3^{5d}$.
Formal profiles through depth $k$ coincide with those for $+1$.

For $B>1$, these formal profiles can contain negative preimages even
at positive endpoints. They are not claimed to equal the positive
inverse profile there. The cycle witnesses are checked separately as
ordinary positive trajectories.
Thus (11) blocks only an argument replacing the ordered positive lift
by period moments, unweighted Fourier energy, or a fixed finite set of
formal congruence profiles plus the sign of the carry.
It does not refute an estimate retaining the numeric $+1$ positive
boundary or the ordered frequency/phase relation.

## Verification and remaining input

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence]]
reconstructs period masses through depth seven, exact phase identities
at all jumps and intervening midpoints through depth four and selected
initial/final jumps through depth seven, and the unit-dilated formal
profiles and jump measures. It checks every integer constant in the
energy failures and the positive cycle controls.
The analytic identities and the scope of their consequences are proved
above; finite agreement is not substituted for their proofs.

The live input is an ordered phase estimate on the dangerous endpoint
windows of the [[research/spine_potential/fixed_source_phase_discrepancy/bit_pressure|bit-pressure construction]].
Complete-period pressure provides a bulk margin, but the cut-dependent
phase error must be paid jointly with literal collisions.
