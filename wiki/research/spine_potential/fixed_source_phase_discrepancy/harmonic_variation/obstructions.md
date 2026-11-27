---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/obstructions
desc: "Exact failures of harmonic monotonicity and wordwise energy delimit the weighted-variation repair without refuting it."
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/obstructions

***

The live target is
[[theory/models_computation/pair_trace/L7799_weighted_harmonic_variation/_index|the weighted variation bound]].
The statements below distinguish false sufficient reductions from that
unproved target. The
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/_index|evidence entry point]]
reconstructs the numerical witnesses; analytic identities are derived here
or in the linked claim proofs.

## Monotonicity and its first repairs

The projected coefficient proposal is $A_{n,k}\le0$ for all $n,k$.
It remains open. A proposed sufficient induction required both
$M_{n,k+1}\le M_{n,k}$ and $M_{n,0}\le0$.
The first requirement is false:

$$
 M_{27,6}-M_{27,5}\ge
 \frac{3872849508218893}{61024956925870080}>\frac{63}{1000}.
$$

The increments at $k=4,6,7$ are positive too.
Equivalently, the proposed covariance estimate
$\operatorname{Cov}_k(o,L)\le(n-k)\log3/4$ fails there.
Here the marked-word distribution has
$\mathbb E_k o=(n+k)/2$, $\operatorname{Var}_k(o)=(n-k)/4$,
and reweighting by $o-k$ gives

$$
 M_{n,k+1}-M_{n,k}
  =\frac{2}{n-k}\operatorname{Cov}_k(o,f).
$$

The coefficient recurrence is still exact:
$F_{n+1,k}=(E+O)F_{n,k}+OF_{n,k-1}$,
where $F_{n,k}=\operatorname{coeff}_{z^k}(E+(1+z)O)^nf$.

The base proposal $M_{n,0}\le0$ also remains open. The sufficient
two-time loss payment $\ell_n+\ell_{n+1}\ge2\log(4/3)$ is false:

$$
 2\log(4/3)-\ell_{24}-\ell_{25}>\frac{39}{10000}.
$$

The exact loss identity consequently gives
$M_{26,0}-M_{24,0}>39/20000$.
The tested base values themselves are still negative.

Two further repairs are false. Requiring each positional average to
decrease fails at $D_{5,0,3}>0$. Requiring only
$M_{n,k}\le M_{n,0}$ fails at

$$
 M_{28,8}-M_{28,0}\ge
 \frac{4295950450511546153}{54678361405579591680}>0.
$$

All four witnesses, their conventions and the finite variation payments
are on
[[theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses/_index|L7796]].
Every $A_{n,k}$ is negative in the exact domains $0\le n\le16$ and
$n=27,28$. No exact coverage of every intervening depth is claimed.

The repair is to pay upward variation after averaging. The exact first
tests give $0<V_{27},V_{28}<1/8$. They do not imply any all-depth bound.

## Stronger orderings fail earlier

Fixing particular marked positions is stronger than symmetrizing them.
At length 16, force positions $1,3,\ldots,15$ odd. The completion
$(EO)^8$ follows the ordinary orbit of 2, ends at $(2,3^9)$, and has
$f\ge3^9/2-9\log3-1$.
Every other completion has $f\ge-17\log3-1$. Thus the sum over the
256 completions is at least
$3^9/2-256(17\log3+1)>4804$.
This refutes an individual-mark-set sign.

A sign for every sharp odd-count tail is also false:

$$
 \sum_{\substack{|w|=19\\o(w)\ge14}}f(w(2,3))
 \ge\frac{8069615565825750360777202163021}
          {4951760157141521099596496896}>1629.
$$

The exact domain contains 16664 words. A sign for these sharp tails
cannot substitute for a binomial marked average.

A pointwise version of the two-time loss payment is false at the
actual descendant $(8,9)$. The next children are $(4,9)$ and $(26,27)$,
and

$$
 \Delta(8,9)+\tfrac12[\Delta(4,9)+\Delta(26,27)]
 \le\frac{33053}{432480}<\frac18<2\log(4/3).
$$

For each state the first series term and the integral bound for the rest give
$\Delta(r,q)\le2q/[y(3y+1)]+1/(3y)$. Substitution gives the stated bound.
It does not refute an averaged payment other than the one separately
refuted above.

## A wordwise square norm cannot pay the repair

Let $J_c=(E+cO)/(1+c)$ with $c=3^{1/4}$ and $b=2^{-1/4}$.
The actual word $(EO)^h$ has length $2h$, ends at $(2,3^{h+1})$,
and has $J_c$-probability $c^h/(1+c)^{2h}$.
For $h\ge2$, $U\le1$ and $\log3<11/10$ give

$$
 f(2,3^{h+1})\ge 3^{h+1}/4.
$$

For the last inequality it suffices to check $h=2$ and then note that
the exponential lower bound triples while the logarithmic payment
increases linearly. Therefore

$$
 \kappa^{2h}\bigl(J_c^{2h}f^2(2,3)\bigr)^{1/2}
 \ge\frac34
 \left[\frac{3b^2(1+c)\sqrt c}{4}\right]^h
 >\frac34\left(\frac{5313}{4000}\right)^h\longrightarrow\infty.
$$

The last rational bound uses $b^2>7/10$, $c>13/10$ and
$\sqrt c>11/10$, each checked by integer powers.
This rules out taking a wordwise Cauchy--Schwarz norm before the
ordered averages. It does not rule out an energy of the residual
current after cancellation. The same single word's weighted first-moment
factor is $(3cb^2/4)^h<1$, so the square-norm failure does not refute
the required first-moment estimate.

## Singleton occupancy leaves signed cancellation available

For the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/_index|six-weight windows]],
write $U=3^h/2^n>1$, $j=\lceil\log_2U\rceil$, $R=jU$ and
$\mathcal N_n(h)=K_n(R)/(R6^h)$.
Since $U\le(3/2)^n$, $n>(j-1)/\log_2(3/2)$.
For $j\ge4$ this implies $2^n>j^3-1$: at $j=4$, $n\ge6$,
and each next integer lower bound for $n$ increases by at least one,
whereas $((j+1)/j)^3\le125/64<2$.
Hence every source cylinder in $[1,j^3]$ is a singleton.
At $j=3$, the unrestricted version fails: $n=h=4$, sources 1 and 17
have the same word $1010$ and both contribute below $R=243/16$.
Their odd counts are below $h$.

The
[[theory/models_computation/pair_trace/L7786_six_weight_phase_identity/_index|signed phase identity]]
still reads $K_n(R)=3^nR^2/2+RA_n+Q_n(R)$.
At $n=h=15$, $j=9$, all head cylinders are singletons, but

$$
 \frac{RA_n}{R6^h}=-\frac{31331404261}{34828517376},\qquad
 \frac{Q_n(R)}{R6^h}=
 \frac{131809605330429951638023}{147382613147155571933184},
$$

$$
 \mathcal N_n(h)=
 \frac{123421340747956873}{2248880205492486144}.
$$

At $n=h=6$, $j=4$, the mass $804269/3779136$ is smaller than
the bulk $729/2048$, so the total signed correction can be negative.
Singleton occupancy does not exclude weighted phase cancellation.

Writing $S_n=\sum_w6^{o(w)}(-1)^{r_w+1}$ for the actual positive
terminal representatives gives the exact global recurrence

$$
 A_{n+1}=\tfrac72A_n+\tfrac54S_n-3^n.
$$

The branch calculation is checked through depth 15. Closing this
recurrence requires the ordered weighted endpoint parity; a sign or
bound for $S_n$ has not been supplied. The local first-moment identity
does not close the growing-scale source estimate.

For a source with $o_n\ge h$ contributing to a window, let $v$ be
the last index with $\lambda_v\le1$. Every nonempty remaining suffix
has coefficient greater than one and, by positive affine carry,
$T^k(T^v(m))>T^v(m)$. Also
$\theta_{n-v}(T^v(m))=\lambda_v\theta_n(m)\le\theta_n(m)$.
This is a valid reduction to an ordinary suffix, not a bound on its
future excursion. It omits terms with $o_n<h$, which can matter to
the aggregate window.

The necessary own-source half-bit law is not an established equivalent
of the whole aggregate half budget. Assuming that law at scales through
$j\ge2$, a failure at $j+1$ has carry in
$(j/2,(j+1)/2]$, by the last preceding crossing of $2^j$ and monotonic
positive carry. This locates a necessary band; it does not pay its
multiplicity or exclude a new ordered relation. The
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|all-horizon sector through scale 64]]
remains valid, with its larger-scale extension open.
