---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/strength
desc: "The six-weight bound has a conditional no-divergence consumer; a pointwise finite realizer envelope alone is vacuous without local boundedness."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T06:52:04Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/strength

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/_index|six-weight sketch]]
is sufficient for L529 at
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's author standing]].
It is not established as equivalent to L529 or as a strictly weaker
keystone. The source-head matching majorant is a further sufficient
relaxation, not a necessary condition for no divergence.

The [[theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence/_index|rate audit]]
locates a weaker quantitative boundary: a uniform $N_n(h)=o(j^\alpha)$,
where $\alpha=\log_3 6$, is equivalent to no divergence at the stated
L6000 premise. A fixed finite source set has bounded window payments
if and only if its orbits are bounded, with the same qualification in
the necessary direction. A subcritical power budget gives a
stretched-exponential excursion bound, and an excursion bound of that
type gives some subcritical power budget. None of these equivalences
constructs a supplier, proves the numerical S6 budget, or excludes a
proof using the full ordered arithmetic history.

## Pointwise finite is insufficient

The statement that there is a pointwise finite $F$ with
$\lambda_n(m)\le F(\theta_n(m))$ is already true without solving the
problem. If a prefix has $o>0$ odd steps, its final endpoint is coprime
to three: this holds after the last odd step and survives each later
halving. Thus the reduced denominator of
$\theta=2^n x_n/3^o$ is exactly $3^o$. Define $D(t)$ to be this denominator
when $t$ is a rational with power-of-three denominator, and one otherwise.
Then $\lambda\le D(\theta)$; for $o=0$, $\lambda\le1$ as well.
The function $D$ is finite at every point but not locally bounded.

A bounded sequence of arguments need not have bounded $F$ values:
$t_k=2-3^{-k}$ and $v_k=3^k$ give a simple abstract example with
$v_k=D(t_k)$. These are a logical counterexample to the implication about
functions, not an asserted Collatz orbit.

By contrast, existence of a finite nondecreasing envelope $F$ is
win-equivalent at L6000's standing. If no orbit diverges, every ordinary
integer orbit is bounded. Otherwise an unbounded deterministic orbit
could not repeat, and would eventually leave every finite set, hence
diverge. Let $B_m=\sup_n T^n(m)<\infty$. The finite nondecreasing function

$$
F(t)=\max\left(1,\max_{1\le m\le\lfloor t\rfloor}\frac{B_m}{m}\right)
$$

bounds $\lambda_n=x_n/\theta_n\le B_m/m$. Conversely a divergent orbit
has bounded $\theta_n$ and unbounded $\lambda_n$ at L6000, contradicting
such an envelope. Local boundedness of $F$ would suffice for the converse.
This equivalence supplies no method for constructing $F$.

## Minimal violators and preimages

For a nondecreasing $F$, call $(m,n)$ a violator when
$\lambda_n(m)>F(\theta_n(m))$. If $n$ is the least violating horizon,
then $\lambda_v(m)>1$ for every $1\le v<n$. Otherwise the ordinary
suffix source $x_v=T^v(m)$ satisfies
$$
\lambda_{n-v}(x_v)=\lambda_n(m)/\lambda_v(m)\ge\lambda_n(m),
\qquad
\theta_{n-v}(x_v)=\lambda_v(m)\theta_n(m)\le\theta_n(m),
$$
and violates at the smaller horizon $n-v$.

If $T^a(m')=m$ for a **positive** length $a$ with
$\lambda_a(m')\ge1$, then a violation at $(m,n)$ propagates to
$(m',a+n)$:
$$
\lambda_{a+n}(m')=\lambda_a(m')\lambda_n(m),\qquad
\theta_{a+n}(m')=\theta_n(m)/\lambda_a(m').
$$
Such a prefix must contain an odd step, so its affine carry is positive
and $m=\lambda_a(m')m'+b_a>m'$. Hence a least violating source has no
positive-length preimage with coefficient at least one. In particular
it cannot be $2$ modulo three: $(2m-1)/3$ is then a smaller positive odd
preimage, with coefficient $3/2$. Length zero would not give the strict
source reduction.

These reductions use affine composition, positive carry and ordinary
integer sources. Their analogues also hold for $5x+1$, so they do not
by themselves supply the missing three-specific estimate.

## Descent and run reductions

If $m'=T^\tau(m)<m$, then $\lambda_\tau<1$. For a continuation of length
$k$, affine composition gives

$$
\lambda_{\tau+k}=\lambda_\tau\lambda'_k<\lambda'_k,
\qquad
\theta_{\tau+k}=\theta_\tau+
\frac{\theta'_k-m'}{\lambda_\tau}>\theta'_k.
$$

The strict last inequality follows from $\theta_\tau\ge m>m'$ and
$\theta'_k\ge m'$. A bit bound inherited from the smaller source therefore
holds after its first descent. The pre-descent segment remains unbounded
in length and is the missing input; this is no complete induction.

The [[theory/models_computation/pair_trace/L7783_few_even_bit_pressure/_index|few-even theorem]]
supplies the top three actual layers in the matching construction.
A more general odd-run argument bounds $x_n+1$ by
$(m+1)^{(\log_2 3)^r}$ when the prefix has $r$ odd runs, using divisibility
of $x+1$ at the start of each odd run and the decreases during even runs.
Its dependence on $r$ does not bound unrestricted prefixes. Examples
with many runs refute using a fixed run count to cover all prefixes;
they do not prove that every possible many-run estimate is false.

The stronger bit inequality $\theta\ge\lceil\log_2\lambda\rceil$
implies $\lambda\le2^\theta$. The converse is not literally the same
statement because of the ceiling. The six-weight argument uses only
its weaker half-bit consequence.
