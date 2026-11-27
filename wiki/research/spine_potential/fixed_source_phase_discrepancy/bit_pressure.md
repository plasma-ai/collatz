---
name: research/spine_potential/fixed_source_phase_discrepancy/bit_pressure
desc: "A one-scale realizer bit bound has an exact conditional consumer, a proved few-even class and finite complete domains; its ordered-window induction remains open at the coupled bit-crossing payment."
tags: []
sources: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:26:30Z
---

# research/spine_potential/fixed_source_phase_discrepancy/bit_pressure

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|no divergent positive shortcut Collatz orbit]].
The [[research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport|literal coalesced construction]]
retains the maximum coefficient $U_n(x)=3^{h_n(x)}/2^n$ and
its realizer $\eta_n(x)=x/U_n(x)$.
The sufficient bit and window bounds below are open. Their conditional
consumer and stated finite and few-even domains are author-recorded results.
No claim of strict weakening or independent verification is made.

## Bit bound and its one-scale consumer

Define

$$
j_n(h)=\max(0,\lceil\log_2(3^h/2^n)\rceil).
$$

For $3^h>2^n$ this equals
$\operatorname{bit\_length}(3^h)-n$ exactly.
The candidate is
[[theory/models_computation/pair_trace/L7784_realizer_bit_bound/_index|L7784]]:

$$
\eta_n(x)\ge j_n(h_n(x)).
\tag{BP}
$$

Since $h_n$ is periodic modulo $3^n$ and $\eta_n$ increases along
positive lifts, it is enough to check the least positive endpoint
$r_{n,h}$ of each actual height:

$$
2^nr_{n,h}\ge j_n(h)3^h.
\tag{1}
$$

For any original source, $\lambda_n(m)\le U_n(x_n(m))$ and
$\theta_n(m)\ge\eta_n(x_n(m))$.
Monotonicity of $j$ transfers (BP) to that same source, yielding
$\lambda_n(m)\le2^{\theta_n(m)}$; the case $\lambda_n\le1$ is automatic.
Since $\log2<1$ and $\theta_n(m)\ge m$, at exponent $1/4$,

$$
\lambda_n(m)^{1/4}e^{-\theta_n(m)}
 \le e^{-3\theta_n(m)/4}\le e^{-3m/4},
\qquad E_n(1)\le\frac1{e^{3/4}-1}.
\tag{2}
$$

The [[research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport|one-scale consumer]]
then excludes divergence under
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's author-recorded distinct-prefix carry bound]].
L6001 and L7501 retain the coefficient-stopping bridge and the original
homogeneous supplier, with every endpoint and selected cut.

No fair exponential decay in the horizon is required in (2).
Positive cycles have period coefficient below one, so repetition makes
their realizer increase and does not automatically contradict (BP).
The displayed $3x+13$ cycle in the phase analysis satisfies this bit
bound at every prefix: its coefficient is at most $(3/2)^5$ whereas
its realizer is at least 211. This is a comparison of strength, not
an assertion of (BP) for the whole 13-map.

## Complete finite domains and the all-depth few-even class

Exact full-period profiles verify (BP) for every positive endpoint
at each $n\le12$. The largest ratio $j/\eta$ is $3/4$, at
$(n,h,r)=(1,1,2)$.
A second certificate covers every horizon at $\eta\le20000$.
It advances the same original sources $1,\ldots,20000$ with exact
coalescence and removes a retained state only when its realizer exceeds
20000. Positive carry forbids re-entry. A discarded smaller coefficient
cannot overtake its same-endpoint maximizer, and sources above 20000
cannot enter. The active set is empty at horizon 175; all 91,517
retained atoms with $U>1$ satisfy (BP).

This also certifies every positive source through horizon 34190.
For every height $h\le n$,
$j_n(h)\le\lceil n\log_2(3/2)\rceil$, and exact bit lengths give

$$
\lceil34190\log_2(3/2)\rceil\le20000,\qquad
\lceil34191\log_2(3/2)\rceil>20000.
$$

Any violation through horizon 34190 would have
$\eta<j\le20000$ and would already occur in the exhaustive realizer band.
The remaining domain is $n>34190$ and $\eta>20000$.
This extension concerns (BP), not the stronger window inequality below.
The fixed starts 27 and 31 at horizons 22,55 and their longer prefixes
are included without changing the source.

[[theory/models_computation/pair_trace/L7783_few_even_bit_pressure/_index|L7783 proves (BP) for every ordinary prefix with at most two even steps]],
at every horizon. Its proof uses divisibility at the start of each odd
run, the bound
$o\le(2^{e+1}-1)\log_2(m+1)$ for $e$ even steps, and an exact reduction
of the remaining lengths below forty to 10,699 parity words.
The realizer of every positive lift increases by the source period.
Thus the top three selected height layers $h_n(x)\ge n-2$ are paid
uniformly at $z=1,s=1/4$ by (2) and the distinct selected sources.

When $e$ grows with $n$, the factor $2^{e+1}-1$ does not give the
required bit bound. This is the exact gap in extending that class proof.

## A truncated scalar cone fails before it becomes literal data

The bit bound plus the separate suffix-count constraints
$h\le n-k+h_k(x)$ for $k=1,2,3$ is not invariant for arbitrary atoms.
At $n=8,x=7,h=6$,

$$
U=729/256,\quad\eta=1792/729\ge2=j.
$$

All three constraints pass, but its odd successor at $n=9,x=11,h=7$
has $\eta=5632/2187<3=j'$.
The actual $h_8(7)$ is three, so this is nonliteral and does not refute
(BP) or every joint cone retaining three ternary levels.
It shows that independent truncated height bounds lose the remaining
joint phase.

A new bit cannot always be paid only from its fresh carry even on an
actual source. Source three has $U=3/2,j=1$ after one step and
$U'=9/4,j'=2$ after two, while its realizer increases by only $2/9$.
Existing source or ordered slack is necessary.

## Ordered dangerous windows and the exact unpaid term

For real $R$, write

$$
V_n(R)=\sum_{1\le x\le\lfloor R\rfloor}4^{h_n(x)},\qquad
W_n(R)=\sum_{\substack{1\le x\le R\\x\ {\rm even}}}4^{h_n(x)}
       -\sum_{\substack{1\le x\le R\\x\ {\rm odd}}}4^{h_n(x)}.
$$

For $n\ge1,0\le h\le n,U=3^h/2^n>1$, let $j=j_n(h)$ and

$$
R_{n,h}=\lceil jU\rceil-1
       =\left\lfloor\frac{j3^h-1}{2^n}\right\rfloor.
$$

These windows lie inside the first ternary period:
$R_{n,h}<n(3/2)^n<3^n$.
The sufficient candidate is
[[theory/models_computation/pair_trace/L7785_ordered_endpoint_window/_index|L7785]]:

$$
V_n(R_{n,h})<4^h.
\tag{OW}
$$

A violating endpoint for (BP) would belong to this window at its
actual height and contribute $4^h$ by itself.
All 35 windows at $n\le12$ pass the first test, with largest ratio
$13/16$ at $(n,h,j,R)=(2,2,2,4)$.
This finite agreement does not prove arbitrary-depth induction.

Put $S=(2R-1)/3$ and let $V_n^{\rm even},V_n^{\rm odd}$ denote the
two parity-restricted sums. The max recurrence gives exactly

$$
V_{n+1}(R)=V_n^{\rm even}(2R)+4V_n^{\rm odd}(S)-L_n(R)
=\tfrac12V_n(2R)+2V_n(S)
 +\tfrac12W_n(2R)-2W_n(S)-L_n(R),
\tag{3}
$$
$$
L_n(R)=
\sum_{\substack{1\le x\le\lfloor R\rfloor\\x\equiv2\ (3)}}
\min\{4^{h_n(2x)},\,4^{1+h_n((2x-1)/3)}\}.
$$

Every floor and the original $-1/3$ odd cut are retained.
The identity is checked at 2,523 initial-window cut points.
Dropping its signed correction as nonpositive is false:
at $n=1,R=1$, $W_1(2)=3$, $W_1(1/3)=0$, $L_1(1)=0$, so that
correction equals $3/2>0$.

For a child coefficient $U$ and bit cost $j$, the even parent has
coefficient $2U$ and cost $j+1$. Before the integer rounding, its
dangerous window extends $2U$ beyond the doubled child window.
The odd parent has coefficient $U'=2U/3$ and cost either $j$ or $j-1$.
In the first case $S$ fits its old dangerous window. In the second
case it overshoots that window by approximately $U'$, with the exact
$-1/3$ cut still present. A zero parent bit cost has an empty old
dangerous window and gives no free bound beyond it.

Applying the parent bounds separately can pay two copies of $4^h$.
It does not prove (OW). The remaining input is a joint inequality
using the even-parent reserve, signed parity term, exact odd cut and
collision minimum to pay that bit-crossing debt. No such inequality
has been proved here. The positive correction witness and the
nonliteral $n=8$ atom are minimal tests for a proposed induction.

The complete-period gain supplies a bulk margin, not this missing
arithmetic estimate. A hypothetical uniform distribution of period
weight, at a window $R<jU$, would give

$$
\frac{R}{3^n}\frac{P_n}{4^h}
 <\frac{j}{U^{s_*}}(\kappa\rho/7)^n.
\tag{4}
$$

Treating (4) as an upper bound for the actual initial window is the
unproved phase step. It motivates retaining joint ternary information
before taking absolute values; it is not evidence for that step.
The few-even theorem is a proved boundary class for such an attempt.
If (OW) fails, the weaker bit bound remains a separate question.

## Controls, evidence and the complete sketch

For $3x-1$, source five at $n=17$ has $x=10,o=12$ and
$\theta=1310720/531441<3=j$, so the analogous (BP) fails.
Its negative carry also invalidates $\theta\ge m$ and the monotone
source-band pruning proof.
For $5x+1$, source seven already fails the analogous inequality at
$n=11,x=1433,o=8$, with
$\theta=2934784/390625<8=j$.
This is a finite ordinary trajectory, not an assumed divergent orbit.
The fair factor also satisfies $\kappa_5>1$.
Moving all-odd sources retain
$\theta_H=2^H-(2/3)^H$ in the few-even proof and phase formulas.

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence entry point]]
reconstructs every declared finite profile and band from ordinary
integers. It uses exact integer bit lengths and Fraction comparisons,
not floating logarithm signs. No cached success output is a premise.

The complete conditional route is: literal max transport; the joint
ordered-window estimate (OW), open at (3); the bit bound (BP);
the uniform one-scale estimate (2); no divergence under L6000;
and the coefficient-stopping and original homogeneous consumers.
The full target remains open. The next analytic attempt is the joint
bit-crossing payment in (3), preserving the actual ternary phase and
collision minimum rather than only enlarging the finite census.
