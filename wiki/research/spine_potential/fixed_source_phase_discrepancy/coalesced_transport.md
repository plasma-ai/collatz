---
name: research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport
desc: "Literal endpoint maxima remove merged-source multiplicity; exact comparisons survive failed fair norms, while full-phase packing and bit bounds remain open."
tags: []
sources: []
created: 2026-10-28T01:26:30Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|no divergent positive shortcut Collatz orbit]].
The [[research/spine_potential/fixed_source_phase_discrepancy/laplace_residue|summed-source Laplace hierarchy]]
is exact, but its universal integrated sign is
[[theory/models_computation/pair_trace/L7780_integrated_residue_sign/_index|refuted at depth sixteen]].
The replacement here keeps the greatest coefficient entering each actual
endpoint. Its transport and comparison are proved at author-recorded standing.
The estimates needed at unbounded horizons remain open.

## Consumer and fixed ordinary sources

Let $x_n(m)=T^n(m)$, $\lambda_n(m)=3^{o_n(m)}/2^n$ and
$\theta_n(m)=x_n(m)/\lambda_n(m)$. For $s,z>0$, define

$$
E_n(z)=\sum_{m\ge1}\lambda_n(m)^s e^{-z\theta_n(m)}.
$$

Positive carry gives $\theta_n(m)\ge m$ and makes it nondecreasing.
Every horizon uses the same positive ordinary sources.
Under [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's author-recorded bound on distinct prefixes]],
a divergent source has
$\theta_n(m)\le m e^{C_0}$ and $\lambda_n(m)\to\infty$, with
$C_0=8/[3(1-2^{-1/40})]$.
Consequently finite $\liminf_n E_n(z_0)$ at just one fixed $z_0>0$ excludes
divergence: that single source would otherwise give a term tending to infinity.
This works for every fixed $s>0$.

The [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|qualified coefficient-stopping bridge]]
and [[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|original homogeneous consumer]]
then retain the actual intervals, killing, selected cuts, terminal values
and $Np_H-\mu_0$ correction. No new zero mode replaces them.
The one-scale Laplace condition is sufficient; its converse is not proved.
It is not identified with
[[theory/models_computation/pair_trace/L7777_fixed_source_moment_supplier/_index|the fixed-block supplier]],
whose equivalence to L529 is instead established at the recorded L6000 premise.

## What time blocking does and does not pay

Write $a=(3/2)^s$, $b=2^{-s}$, and
$(\mathcal LG)(z)=bG(2z)+(a/3)G(2z/3)$.
For $N_n(x,o)=\#\{m:T^n(m)=x,\ o_n(m)=o\}$, put

$$
B_n(x;u)=\sum_o N_n(x,o)(3^o/2^n)^s e^{-u2^n/3^o}.
$$

The exact cocycle gives

$$
E_{n+k}(z)=\sum_{x\ge1}\lambda_k(x)^s B_n(x;z\theta_k(x)).
\tag{1}
$$

It retains every original source price. Replacing $N_n(x,o)$ by
$\binom{n}{o}/3^o$ gives $\mathcal L^nE_k$, but the corresponding
domination is false. At $s=1/4$ the full sums satisfy

$$
E_{17}(1/100)-(\mathcal LE_{16})(1/100)>1.5181459292.
\tag{2}
$$

The shared checker includes the whole omitted source tail.
In a diagnostic with $s=1/8,z=1/500,k=32$ and the middle endpoint
restricted to $x\le12000$ on both sides, actual/reference ratios exceed
one for $n=1,3,6,10$. This bounded-endpoint observation is not a full-sum
certificate or a stagewise bound. A choice of later blocks made only
after represented families descend would assume the orbit information
the supplier needs to prove.

There is also an exact description of the high-scale boundary left by
the predecessor estimate. Put $z_*=(3/2)\log3$, $z_b=3z_*/2$,
$A_n(z)=zE_n(z)$, and use the two scale multipliers $2,2/3$ with
probabilities $b/(a+b),a/(a+b)$. Let $\tau$ be the first exit below $z_b$,
starting at $z_b$, and

$$
\mathcal B_n(z_b)=
 \mathbb E[\kappa^\tau A_{n-\tau}(Z_\tau)1_{\tau\le n}],
\qquad \kappa=(a+b)/2.
$$

For the quarter exponent, the exact finite-substitution boundary obeys

$$
\sup_n\mathcal B_n(z_b)<\infty
\quad\Longleftrightarrow\quad
\sup_n E_n(z_*)<\infty.
\tag{3}
$$

Indeed the first odd branch exits at $z_*$ and contributes
$(a/2)A_{n-1}(z_*)$. Conversely every exit lies in $[z_*,z_b)$,
where $A_j(Z_\tau)\le z_bE_j(z_*)$, and $\kappa^\tau\le1$.
Thus the boundary is an actual unbounded-time value, not a free extra
payment. Equation (3) supplies no bound for it.

## Literal max transport and the paid multiplicity comparison

Define

$$
h_n(x)=\max_{T^n(m)=x}o_n(m),\quad
U_n(x)=3^{h_n(x)}/2^n,\quad \eta_n(x)=x/U_n(x),
\quad C_n(z)=\sum_{x\ge1}U_n(x)^s e^{-z\eta_n(x)}.
$$

[[theory/models_computation/pair_trace/L7781_coalesced_endpoint_transport/_index|L7781 proves]]
that these are literal positive preimages, that $h_n$ is periodic modulo
$3^n$, and that

$$
h_{n+1}(x)=
\max\{h_n(2x),\,1+h_n((2x-1)/3)\text{ when }x\equiv2\pmod3\},
\tag{4}
$$
$$
C_n(z)\le E_n(z)\le\frac{C_n(z/2)}{e^{z/2}-1}.
\tag{5}
$$

The selected maximizing sources can vary with the endpoint and horizon,
but (5) dominates every fixed original source at every horizon.
This is not a changing-realizer replacement of that source.
After a collision, coefficient ratios stay fixed, so the smaller history
can be discarded for all future maxima.
Existence of a finite-liminf scale is equivalent for $C$ and $E$ after
the paid change of scale. No strictly easier equivalent problem is claimed.

Put $v_n(x,z)=U_n(x)^s e^{-z\eta_n(x)}$ and
$q_n(x,z)=e^{-z/(3U_n(x))}$. Forward even transport gives $bv_n$;
forward odd transport gives $av_nq_n$.
Therefore the exact collision identity is

$$
C_{n+1}(z)=\kappa C_n(z)+D_n(z)-A_n(z)-M_n(z),
\tag{6}
$$
$$
D_n=\frac{a-b}{2}\left(\sum_{x\ {\rm odd}}v_n(x,z)
                         -\sum_{x\ {\rm even}}v_n(x,z)\right),
\quad A_n=a\sum_{x\ {\rm odd}}v_n(x,z)(1-q_n(x,z)),
$$
$$
M_n=\sum_{\substack{y\ge1\\y\equiv2\ (3)}}
 \min\{bv_n(2y,z),\,av_n((2y-1)/3,z)q_n((2y-1)/3,z)\}.
$$

Here $A_n,M_n\ge0$; the parity term keeps its sign.
The same formula applies to a finite original cohort with absent states
given zero mass.

## Failed norms and their exact scope

At $s=1/4$, the following inequalities include all source tails:

$$
C_{17}(1/100)>20.2247500964
 >20.0123465612>\kappa C_{16}(1/100),
\tag{7}
$$
$$
C_{62}(3/100)>1.6187552406
 >1.5078160537>\kappa^{48}C_{14}(3/100).
\tag{8}
$$

Neither one-step nor 48-step contraction follows from (6).
Other block sizes or adaptive paid blocks are not refuted.
Coalescing also fails to restore domination by the fair hinge:
with $H_n^{\max}(t)=\sum_xU_n(x)^s(t-\eta_n(x))_+$ and the fair hinge
$\widehat H_n$ from the Laplace hierarchy,

$$
392507.381650929
 <\frac{H_{44}^{\max}(187)-\widehat H_{44}(187)}{b^{44}}
 <392507.381650935.
\tag{9}
$$

This is an exact sign in $\mathbb Q(3^{1/4})$; only original sources
$m\le187$ can contribute. The failures show that deleting merged-source
multiplicity does not by itself pay the remaining ordered phase.

## A cumulative packing construction

Let $s_*=\log_3(4/3)$, $c=4/3$, $b=2^{-s_*}$,
$A=7/6$ and $\kappa=bA<1$. Define

$$
\mathcal J_n(t)=
 \sum_{\substack{x\ge1\\2^nx/3^{h_n(x)}\le t}}(4/3)^{h_n(x)}.
$$

The candidate

$$
\mathcal J_n(t)\le A^nt\quad(n\ge0,\ t\ge0)
\tag{P}
$$

is open. It would give $C_n(z)\le\kappa^n/z$ by integration of its
cumulative measure. Its source dependence is retained in the realizer.

For $q=3^n,L=6^n$, a residue $r\in\{1,\ldots,q\}$ of height $h$ gives
realizer spacing $L/3^h$. Its first realizer is in $(0,L/3^h]$.
There are exactly $3^h$ of its atoms in $(0,L]$. Thus, with
$P_n=\sum_{r=1}^q4^{h_n(r)}$ and
$\Delta_n(t)=A^nt-\mathcal J_n(t)$,

$$
\mathcal J_n(t+L)=\mathcal J_n(t)+P_n,\qquad
\Delta_n(t+L)=\Delta_n(t)+7^n-P_n.
\tag{10}
$$

The zero class has representative $q$, not zero.
[[theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_index|The complete-period pressure theorem]]
gives $P_n\le\rho^n<7^n$ for $n>0$.
This does not control the beginning of the first period.

Exact evidence proves (P) on two domains:

- Every real $t\ge0$ at $0\le n\le8$. At depth eight all 557,685
  first-period jumps are checked. The period mass is 2,498,043 and
  the fair numerator is 5,764,801; (10) completes all later periods.
- Every horizon at $0\le t\le20000$. Start from the same sources
  $1,\ldots,20000$, coalesce exact endpoints, and remove a state only
  when $\eta>20000$. Positive carry prevents re-entry; discarded
  smaller coefficients never overtake their retained maximizer.
  No source outside the band can enter. The set is empty at horizon
  175, so all later checks are empty. All 229,272 prior jumps pass.

For exact checking at a depth, let $O$ be the maximum retained height,
sort keys $k=x3^{O-h}$, and assign integer weights $4^h3^{O-h}$.
Combine equal keys. If $W$ is cumulative weight, the required comparison
is $W3^n\le7^nk$. This checks every jump, not an integer threshold grid.
The largest ratio for $n\ge2$ in the bounded band is $45/49$, at
$n=2,t=32/9$. The unchecked domain of (P) is $n\ge9,t>20000$.

At depth one,

$$
\mathcal J_1(t)=\frac43\lfloor t/2+1/3\rfloor
              +\lfloor t/6\rfloor+\lfloor(t+4)/6\rfloor.
$$

At its first-period jump points
$0,4/3,2,10/3,16/3,6$ the deficits are
$0,2/9,0,2/9,11/9,1$; between jumps they increase.
This gives a direct base case.

## Why packing has not been propagated

A selected atom can be viewed as a job with deadline $\eta=x/U$ and
length $p=U^{s_*}/\kappa^n$. Initially deadlines are the positive integers
and lengths are one. Even steps multiply length by $6/7$ and keep the
deadline; odd steps multiply length by $8/7$ and add $1/(3U)$ to the
deadline. A collision deletes the smaller job, whose deadline is later.
Condition (P) is exactly feasibility of packing these jobs consecutively
in deadline order.

The scalar packing cone is not invariant for arbitrary profiles.
At $n=2$, the single atom $x=3,h=2$ has maximal length/deadline ratio
$144/147<1$. Its odd successor has ratio $1728/1715>1$.
Its formal two-odd source is $7/9$, so it is not literal integer data.
The example only rules out a proof forgetting the full inverse phase.

Even for literal data, paying every length increase only from its new
carry fails: source $7$ at depth two has $x=17,U=9/4$, and the next
odd step adds length $64/343$ but deadline only $4/27<64/343$.
Existing ordered slack must participate.

The global fair-rate packing also asks for more cycle information than
the no-divergence consumer needs. Every source through ten reaches the
$1,2$ cycle, so any other positive cycle has minimum at least eleven.
For its length $\ell$ and odd count $o$,

$$
2^\ell=\prod_{\rm odd}(3+1/x)\le(34/11)^o.
$$

The integer comparisons $34^{49}<2^{80}11^{49}$ and
$4^{49}3^{80}>7^{80}$ imply $o/\ell>49/80$ and
$3^\ell4^o/7^\ell>1$.
Repeated returns to a fixed cycle state $x$ force the single-source
packing ratio $(3^\ell4^o/7^\ell)^k/x$ to infinity.
Thus (P), or any uniform constant multiple of it, would exclude such
cycles too. No cycle is excluded unconditionally by this argument.

More generally an all-scale estimate $E_n(z)\le C_s\kappa_s^n/z$
would, at L6000, force an $O_s(\log m)$ first-repeat time:
choose $z=1/\theta_n(m)$ and use
$\lambda_n^s\le C_s e\kappa_s^n\theta_n$ and
$1\le x_n=\lambda_n\theta_n$.
Before a repeat this yields

$$
n\le\frac{(1+s)\log m+(1+s)C_0+\log(C_se)}
                 {-\log\kappa_s}.
$$

The optimal leading constant in this formula satisfies
$H(p)=p\log3$ with $p=3^s/(1+3^s)$, where $H$ is binary entropy in
natural logarithms. The approximate value $p\simeq0.60909$ also marks
the sign change of the binomial exponent in $\binom{n}{o}/3^o$.
This is different from $\log2/\log3$.
These are quantitative requirements, not proved strict implications
between the open no-divergence statements.

## Controls and the next arithmetic bound

For $3x-1$, source five returns after $3k$ steps with coefficient
$(9/8)^k$. Its packing ratio is $(432/343)^k/5>1$ already at $k=7$.
Coalescing dominates this source and cannot hide the cycle.
For $5x+1$, every $s>0$ gives
$\kappa_5\ge(5/4)^{s/2}>1$; the fair reference loses decay.
No divergent five-map orbit is assumed.
For a moving all-odd source $2^H-1$,
$\theta_H=2^H-(2/3)^H$ and its packing ratio is
$(4/7)^H/(1-3^{-H})$, which tends to zero.
Its original large source price is never translated away.

The [[research/spine_potential/fixed_source_phase_discrepancy/phase_pressure|exact phase expansion]]
locates the missing ordered boundary and refutes the tested absolute
and Cauchy estimates. The
[[research/spine_potential/fixed_source_phase_discrepancy/bit_pressure|bit-pressure repair]]
asks for a bound at one scale instead of the global fair-rate packing.
Its live induction couples the full ternary phase, even-parent reserve
and collision minimum at an explicit bit-crossing cut.
Neither open bound is an independently confirmed weaker keystone.

## Evidence and standing

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared entry point]]
calls the coalesced module for the exact counterexamples, complete-tail
Laplace inequalities, and cumulative packing domains.
The tail bound uses
$e^{-z}\le(1+z)^{-1}$ and
$\lambda_n(m)^s\le(3/2)^n$ at $s=1/4$.
For coalesced tails, fibrewise
$\max(A\cup B)\le\max(A)+\sum B$ pays all omitted sources.
Quartic signs use exact rational coefficients and the displayed fourth-root
enclosure; Laplace signs use outward Decimal arithmetic.
No cached output, bounded endpoint diagnostic, or finite first test
supplies an infinite-horizon assertion.
