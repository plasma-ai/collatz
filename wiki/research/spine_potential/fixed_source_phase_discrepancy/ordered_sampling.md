---
name: research/spine_potential/fixed_source_phase_discrepancy/ordered_sampling
desc: "A fixed-block moment consumer removes heuristic absorption; exact ordered phase and radial recursions leave one arithmetic signed estimate open."
tags: []
sources: []
created: 2026-10-27T20:10:53Z
updated: 2026-10-27T21:48:57Z
---

# research/spine_potential/fixed_source_phase_discrepancy/ordered_sampling

***

The target is
[[theory/spine_potential/L529_no_divergent_orbit/_index|absence of divergent positive shortcut Collatz orbits]].
The same ordinary positive sources, their original interval endpoints,
and every selected cut are retained at all horizons. Complete residue
means are comparison terms, not substitute sources.

## Complete conditional argument

1. Write $s=1/4$, $\lambda_t(m)=3^{o_t(m)}/2^t$, and
   $A_j(t)=\sum_{0\le m<2^j}\lambda_t(m)^s$. Zero is an auxiliary atom.
   [[theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_index|The block-moment consumer]]
   identifies bounded subsequences of every fixed $A_j$ with L529, subject
   to L6000's author-recorded distinct-prefix carry estimate.
2. [[theory/models_computation/pair_trace/L7775_ordered_source_phase_sampling/_index|The exact conductor expansion]]
   writes $A_j(t)$ as $2^j\kappa^t$ plus a signed phase sum over conductors
   greater than $2^j$. It includes the terminal source phase and the
   literal block kernel. **[GAP 1]** Bound that full expression on an
   unbounded sequence of horizons for each fixed $j$. This is
   [[theory/models_computation/pair_trace/L7777_fixed_source_moment_supplier/_index|the open supplier]],
   equivalent to the win at the stated premise, not a weaker keystone.
3. The ordered Fourier recursion groups the two mixed branches at the same
   lower frequency before absolute values. Its sparse evaluation needs only
   quadratically many states in the depth for a single frequency.
   **[GAP 2]** Couple this recursion to the original source kernel while
   retaining its signed sum. The frequencywise absolute norm is refuted.
4. A one-sided generating projection gives the
   [[theory/models_computation/pair_trace/L7776_one_sided_radial_defect/_index|exact signed radial recurrence]]
   $K_{\alpha,t+1}=L_\alpha K_{\alpha,t}+E_{\alpha,t}$, where $L_1$ and
   $L_{5/4}$ contract. **[GAP 3]** Bound the actual signed payment or its
   propagated sum. A uniform positive-payment bound suffices but is
   equivalent to the corresponding global Abel norm, and imposes a
   polynomial source envelope not derived merely from L529.
5. A successful supplier in step 2, or the stronger one in step 4, invokes
   the consumer in step 1. Then the qualified
   [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|coefficient-stopping bridge]]
   and [[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|original homogeneous discrepancy consumer]]
   remain available on each $I_N$. No selected zero mode is silently
   replaced by $Np_H$.

No independent atom-share or probabilistic absorption lemma is required
on this path. The missing input is the actual same-source moment, not the
logical implication from a small moment. The exact fair exponential rate
$\kappa$ is unnecessary and would also exclude nontrivial positive cycles.
The arbitrary source-dependent constants in GAP 1 remain permitted.

## Realizer-weighted continuation

The [[research/spine_potential/fixed_source_phase_discrepancy/realizer_harmonic|realizer coupling]]
implements GAP 2's signed source kernel with an additional Laplace variable.
[[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|L7778 pays its finite and infinite harmonic boundaries]]
and gives the exact negative feedback $P_{n+1}=(b/2)P_n+(K^nD_0)(2,3)$.
The remaining signed root bound is a sufficient new form of GAP 3, not a
closure of GAP 1. Its exact sign passes through depth twelve, while its
all-horizon bound remains open. A finite residue pole correction fails;
a proved higher-pole supersolution leaves an unbounded numerator unpaid.
These statements retain the original fixed sources and L6000's conditional
standing, with no necessity or strict-weakness claim for the root bound.

## Failed stage induction and its arithmetic repairs

The tilted complete-source images are not equidistributed at the original
block scale. L7775 proves that every fixed nonzero character of
$T^j(m)/2^j$ tends to one under the weights
$\lambda_j(m)^s/(2^j\kappa^j)$. Rescaling by the actual $3^{o_j}$ repairs
the low-frequency carry error, but leaves the growing frequency factor
needed for the next parity observable. The correct next-stage expression
is the signed covariance with the transported original weights.
The scalar question $A_j(2j)/(2^j\kappa^{2j})\to1$ is not refuted by the
failure of raw image fairness; it remains open here.

Carry-record renewal cannot omit the terminal excursion. An infinite
coefficient survivor has $\lambda_v\ge1$ always, so no strict running
minimum follows time zero. Even-injection minima are also finite, since
L6000 and L6001 force $\lambda_v\to\infty$ on that hypothetical survivor.
There is no resulting sequence of fresh fair starts. At horizon 55 the
actual coefficient-surviving sources in $I_{16}$ are 27 and 31, at states
122 and 46; both next parities are even.

Negative average drift by itself does not bound a relaxed carry. Concatenate
formal blocks $0^{3k}1^{4k}$ for $k=1,2,\ldots$. The logarithmic coefficient
slope tends to $(4\log3-7\log2)/7$, strictly between
$\log(\sqrt3/2)$ and zero: block multipliers are $(81/128)^k$, and
within-block fluctuations are $O(k)$ over elapsed time of order $k^2$.
At the end of the $k$th odd run, the preceding even injection contributes
at least $(1/2)(3/2)^{4k}$ to the shifted carry. It is unbounded even though
$\lambda_t(m+1)\to0$. This is a formal-word countermodel only. Starting
from 8 realizes its first three evens and first odd, then reaches 2 when
the word demands odd at time four. Actual positive integers supply the
distinct-prefix hypothesis used by L7774, which repairs absorption.

The Green construction has a separate scope distinction. The minimal
nonnegative Green series exists as an extended-valued object for any
positive source weight. Finiteness is not automatic: with $v(m)=m^s$,
the all-even ancestor $2^t x$ contributes $x^s$ at every depth, so the
Green series is infinite at each positive endpoint. By contrast,
[[theory/models_computation/pair_trace/L7772_fractional_green_boundary/_index|L7772 proves genuine pointwise finiteness for its particular summable weight]].
Its [[theory/models_computation/pair_trace/L7773_fractional_green_summability/_index|global summability gap]]
is sufficient for L529 and a polynomial stopping estimate; necessity and
strict weakness are not established. Dropping that global weight leads
to the weaker fixed-block supplier above, not to a proof of it.

## The radial repair and its limits

The functional-equation viewpoint has background in
[[../library/berg_meinardus_1994_functional_equations/_index|the unweighted root-filter formulation]]
and [[../library/neklyudov_2021_functional_analysis_collatz/_index|analytic operator formulations]].
These are contextual connections only. The weighted operator and all
identities used here are re-derived in L7776; no external normal-family
or boundedness assertion is consumed.

The one-sided projection suppresses the moving positive representative of
the negative all-odd fixed point before taking magnitudes. Absolute values
of its Cauchy-kernel terms still fail. Fixed-pole decay also does not imply
compact boundedness: the minus-map family has that decay and a growing
positive coefficient. Fixed disk operator norms fail on explicit entire
monomials, which does not decide the orbit of the specified initial function.

Geometric residue domination fails at two steps and radius $1/2$.
Removing the zero source and using the positive geometric reference repairs
that example but fails at nine steps and radius $999/1000$. Both exact
witnesses are in L7776. The surviving identity retains the defect, with
no assumed sign. A bounded positive envelope is unrefuted; proving it
would be proving the corresponding uniform Abel norm. The ordered signed
sum may retain cancellations that such an envelope loses.

For $3x-1$ the same contracting radial reference occurs, but the residue-one
defect is at least $(3/14)a^t-(2/7)b^t$ at radius $1/2$. The cycle $5,7,10$
has coefficient $9/8$. For $5x+1$, the radial reference row sum near the
boundary exceeds one. These locate the missing sign-sensitive arithmetic
and the loss of fair-reference decay without assuming a divergent five-map
integer orbit.

## Finite evidence and continuation

### Time Abel means retain an equivalent gap

Time discounting gives another expression for the fixed-block supplier.
Here $r$ is a discount on the time index, separate from the radial source
variable in $K_{\alpha,t}$. Define the extended-valued nonnegative sum

$$
B_j(r)=(1-r)\sum_{t\ge0}r^t A_j(t),\qquad 0<r<1.
$$

For any nonnegative sequence $a_t$,

$$
\liminf_{t\to\infty}a_t
\le \liminf_{r\to1^-}(1-r)\sum_{t\ge0}r^t a_t.
$$

Indeed, if $a_t\ge M$ for $t\ge t_0$, the right-hand expression before
the limit is at least $Mr^{t_0}$. Let $r$ tend to one and then let $M$
approach the limit inferior, including the case of an infinite limit
inferior. No finiteness assumption on the discounted sum is needed.

Thus finite $\liminf_{r\to1^-}B_j(r)$ for every $j$ implies L7777.
Conversely, L529 gives block-dependent exponential decay by L7774, so
$B_j(r)\to0$. This time-Abel condition is equivalent to L529 at L7774's
recorded carry premise. It supplies no missing signed estimate and is
not a strictly weaker keystone.

The unconditional bound $A_j(t)\le2^j a^t$, with $a=(3/2)^{1/4}$, proves
convergence only for $r<1/a$. A geometric formula continued beyond its
convergence radius cannot stand for the nonnegative sum. Nor does a
fixed finite time cutoff test the limiting condition: for every finite
$T$, $(1-r)\sum_{t=0}^T r^t A_j(t)\to0$, even for the expanding
minus-cycle control.

A growing cutoff repairs this diagnostic without presupposing an
infinite series. Set

$$
r_k=1-2^{-k},\qquad T_k=2^k,\qquad
C_j(k)=2^{-k}\sum_{t=0}^{2^k}r_k^t A_j(t).
$$

For an arbitrary nonnegative sequence with $a_t\ge M$ eventually, the
corresponding finite mean is at least
$M(r_k^{t_0}-r_k^{T_k+1})$ for large $k$. Consequently

$$
\liminf_{k\to\infty}C(k)
\ge (1-e^{-1})\liminf_{t\to\infty}a_t.
$$

Finite $\liminf_k C_j(k)$ for each fixed $j$ therefore suffices for
L7777. L529 implies $C_j(k)\to0$, so this alternative is again
win-equivalent at the same premise. It makes the finite diagnostic
honest without resolving the estimate for arbitrary original blocks.

### Receiving endpoints do not bound a fixed source

L7772's pointwise theorem bounds

$$
W(x)=\sum_{t\ge0}\sum_{m:T^t(m)=x}
       v(m)\lambda_t(m)^{1/4}
$$

at every fixed receiving endpoint $x$. The fixed-source expression
$\sum_t r^t\lambda_t(m)^{1/4}$ instead follows one source over all its
receiving endpoints. Pointwise finiteness of $W$ does not bound that
sum.

The inference fails for a general positive transfer kernel even on
ordinary positive integers. Take $S(m)=2m$, multiplicative coefficient
two, and $v(m)=2^{-m}$. A fixed endpoint $x$ has only the predecessor
depths $0\le t\le v_2(x)$, so its Green sum is finite. But every fixed
source has Green sum $\sum_t2^{t/4}=\infty$; the discounted sum is
infinite for $r\ge2^{-1/4}$. This is a counterexample to the inference
between kernel quantities, not a Collatz orbit or a refutation of
L7772. Retaining the missing endpoint total returns to L7773; estimating
the original-source time means independently returns to the open
fixed-block supplier.

### Exact finite time-discount tests

For $j=4,5$ and every $1\le k\le10$, the replay evaluates $C_j(k)$ and
$B_j(r_k)$ on the same sources throughout. Every source in these two
blocks is directly checked to enter a cycle with coefficient
$\rho<1$. If entry occurs at time $L$ with period $p$, its full
discounted sum is

$$
\sum_{t<L}r^t f_t+
\frac{\sum_{h=0}^{p-1}r^{L+h}f_{L+h}}
     {1-r^p\rho^{1/4}},
\qquad f_t=\lambda_t(m)^{1/4}.
$$

Rational fourth-root enclosures on a mesh of size $2^{-64}$ bound
the full tails. Each reported full block mean has enclosure width
below $4\cdot10^{-18}$. Selected values below are rounded approximations.

| Block exponent $j$ | $k=1$ | $k=5$ | $k=8$ | $k=10$ |
|---|---:|---:|---:|---:|
| 4 | 15.55078720 | 6.76394499 | 1.36217008 | 0.36531628 |
| 5 | 31.14740798 | 15.44825553 | 3.36619698 | 0.91183120 |

At $k=8$ the coupled finite means are approximately $1.36212562$ and
$3.36608077$. The known cyclic tails of these finite blocks do not
prove the arbitrary-$j$ bound.

For $3x-1$, source 5 cycles through $5,7,10$ with coefficient
$\rho=9/8$ every three steps. Its discounted series diverges exactly
when $r^{12}(9/8)\ge1$. Among the tested discounts this begins at
$k=7$, by rational comparison. Its coupled finite means at
$k=7,8,9,10$ are approximately $1.26005211$, $2.57884501$,
$15.07299406$, and $1038.87223860$. These means tend to infinity:
the terminal third of the sum contains an exponentially growing
coefficient while $r_k^{T_k}$ stays bounded away from zero.
Thus the homogeneous supplier fails on the required cyclic control.

For $5x+1$, AM--GM gives
$\kappa_5\ge(5/4)^{1/8}>1$, so fair-reference decay is unavailable.
The finite samples 1 and 5 reach cycles with period coefficients
$25/32$ and $125/128$. Source 7 has no repeat through 1024 steps
and its coupled finite mean at $k=10$ is approximately
$9.23144\cdot10^9$; no infinite ordinary survivor is inferred.
For translated all-odd sources $m=2^H-1$, the terminal contribution
at $T=H$ and $r=1-1/H$ is $(1-r)r^H a^H$, which grows without bound.
This moving-source obstruction does not refute a fixed-block bound.

The temporal cutoff and endpoint/source distinctions are necessary
repairs to the proposed diagnostic. Neither pays the original signed
source pairing; the four arithmetic gaps remain open.

### Phase and radial tests

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|retained replay]]
checks the inverse source phase and complete parity polynomials through
depth ten; actual starts 27/31 through 100, 63728127 through 375, and
moving all-odd starts through 22 and 55; the exact two residue witnesses;
and rational enclosures used in the analytic inequalities. It also evaluates
the signed transported covariance through $j=14$ and rescaled characters
through $j=18$, as floating diagnostics. The original unequal cuts remain
$(10,8)$ at horizon 22 and $(11,8)$ at horizon 55, with dip terminals 59
and 56. No common image sample replaces those cut terms.

Representative diagnostic values of $R(j,2j)-1$ are approximately
$-0.01178765$, $0.01936267$, $0.00138276$, and $0.00103012$ for
$j=8,10,12,14$. The corresponding absolute covariances are approximately
$0.465499$, $0.523132$, $0.548549$, and $0.565747$. Small signed values
are not an asymptotic theorem. Sparse Fourier evaluation at depth 55 gives
approximately $1.88\cdot10^{-10}$ at frequency one but $0.00186833$ at
frequency $3^{31}$, while the grouped upper bounds are much larger.
No high-depth rounding certificate is asserted.

The radial diagnostics retain the same sources $0\le m<4096$ through
time 192. At any finite horizon the omitted contribution is at most
$a^t r^{4096}/(1-r)$; this controls truncation, not floating roundoff.
At $(t,r)=(22,1/2),(55,1/2),(192,1/2)$, $K_{1,t}$ is approximately
$0.231442$, $0.0697990$, $0.000487810$, and the signed payments are
approximately $0.0543352$, $0.0128315$, $0.000126939$.
At radius $0.9$, the displayed payments at those horizons are negative.
These values do not bound all horizons or the boundary $r\to1$.

The next mathematical move is a signed source-kernel estimate using the
ordered recursion, or a paid bound for the actual radial defect.
The first tests of both constructions are retained. Larger source censuses,
individual-frequency decay followed by absolute summation, and a fresh-law
assumption at records do not address the exact gap. L529 remains open.
