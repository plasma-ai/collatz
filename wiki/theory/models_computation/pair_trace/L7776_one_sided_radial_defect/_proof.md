---
name: theory/models_computation/pair_trace/L7776_one_sided_radial_defect/_proof
desc: "One-sided projection, exact residue counterexamples, a signed radial correction, and its control-map and source-envelope limits."
tags: []
sources: []
created: 2026-10-27T20:10:53Z
updated: 2026-10-27T20:10:53Z
---

# theory/models_computation/pair_trace/L7776_one_sided_radial_defect/_proof

Set $s=1/4$, $a=(3/2)^s$, $b=2^{-s}$, $c=3^s$, and
$G_t(z)=\sum_{m\ge0}\lambda_t(m)^s z^m$. For each finite $t$ this converges
on the unit disk, since every coefficient lies in $(0,a^t]$. With $Q=2^t$,
periodicity and the Fourier convention of
[[theory/models_computation/pair_trace/L7775_ordered_source_phase_sampling/_index|L7775]]
give

$$
G_t(z)=\frac{\sum_{m<Q}f_t(m)z^m}{1-z^Q}
       =\frac1Q\sum_{\xi\bmod Q}\frac{F_t(\xi)}{1-z e_Q(\xi)}.
$$

The terminal source phase inside $F_t$ is retained. Each original integer
is the same coefficient at every horizon. For a primitive cube root $\omega$,
define

$$
(S_2 g)(z)=\sum_{n=2\bmod3}g_nz^n
         =\frac13\sum_{k=0}^2\omega^k g(\omega^kz).
$$

Splitting sources into $2k$ and $2k+1$, whose images are $k$ and $3k+2$,
gives the exact identity

$$
G_{t+1}(z^3)=bG_t(z^6)+\frac az (S_2 G_t)(z^2).
$$

The apparent singularity is removable. This is a weighted version of the
root-filter composition operator; the derivation above is complete and
does not assume any external analytic boundedness theorem.

## What one-sided projection fixes, and what it does not

For fixed $0<r<1$, the all-odd positive source class $Q-1\pmod Q$
contributes exactly $a^t r^{Q-1}/(1-r^Q)$, tending to zero. Its reflected
negative fixed point corresponds to the positive fixed source 1 for the
minus map, whose contribution is $ra^t$. Thus the joint projection retains
a distinction lost by reflection-invariant magnitudes.

The nonzero-mode absolute majorant of this Cauchy-kernel sum is nonetheless
at least $ra^t-\kappa^t/(1-r)$: the reflected family has the same Fourier
magnitudes and the same kernel magnitudes. Taking absolute values after
replacing the interval kernel therefore still fails.

Each fixed dyadic pole's partial-fraction coefficient decays by
$\kappa^{t-n}$ after its conductor $2^n$ is reached. This follows from
complete extensions and holds for the minus family as well. That family
has $G_t^-(r)\ge ra^t$. Decay at every fixed pole consequently does not
imply a compact bound in the disk; control of the growing pole family is
missing. This is a counterexample to the inference, not to the plus-map
bound itself.

Nor is the composition operator bounded on all inputs with a fixed disk
norm $\|g\|_r=\sup_{|z|\le r}|g(z)|$. For $n=2\pmod3$ the entire
monomial $(z/r)^n$ has norm one, while its odd preimage has norm
$a r^{-(n+1)/3}\to\infty$. This does not decide the particular iterates
starting at $G_0=1/(1-z)$.

## Two exact residue counterexamples

The geometric reference gives residue fraction $q_2(r)=r^2/(1+r+r^2)$.
At $t=2$ the coefficient period divided by $b^2$ is $(1,c,c,c^2)$.
Summing its lifts modulo three gives

$$
(S_2 G_2)(1/2)-\tfrac17G_2(1/2)
 =\frac{76b^2}{4095}(c-1)(8-c)>0.
$$

Removing the auxiliary zero atom gives $G_t^+=G_t-b^t$. The appropriate
positive geometric fraction is now $q_2^+(r)=r/(1+r+r^2)$. That repairs
the displayed two-step example but does not prove
$(S_2 G_t)\le q_2^+G_t^+$.

Here is an exact finite witness for the repaired assertion. At $t=9$, put
$Q=512$ and let $o(m)$ be the actual nine-step odd count for $0\le m<Q$.
Write $k_m=(2-m)Q^{-1}\bmod3$ in $\{0,1,2\}$. Then

$$
(S_2 G_9)(r)=b^9
\frac{\sum_{m<Q}c^{o(m)}r^{m+k_mQ}}{1-r^{3Q}}.
$$

The exact finite computation, reducing $c^4=3$, gives

$$
1+\sum_{m<Q}(1-k_m)c^{o(m)}=-2-14c-11c^2+19c^3=:P(c).
$$

Expanding the two rational generating functions at $r=1$ shows that the
limit of $(S_2 G_9)(r)-q_2^+(r)G_9^+(r)$ is $b^9P(c)/3$.
Indeed the pole terms cancel; if $S=\sum c^{o(m)}$ and
$M=\sum m c^{o(m)}$, the constant term of
$\sum c^{o(m)}r^m/(1-r^Q)$ is $S(Q-1)/(2Q)-M/Q$.
Applying this also to exponents $m+k_mQ$ yields the stated limit.
For $L=329/250$ and $U=1317/1000$, $L^4<3<U^4$ and

$$
P(c)\ge-2-14U-11U^2+19L^3=473243553/125000000>0.
$$

The explicit radius $r=p/q=999/1000$ is checked without taking a limit.
Define polynomials modulo $c^4-3$ by

$$
A(c)=\sum_{m<Q}c^{o(m)}p^m q^{Q-m},\qquad
B(c)=\sum_{m<Q}c^{o(m)}p^{m+k_mQ}q^{3Q-m-k_mQ}.
$$

After division by the positive $b^9$, a positive common denominator leaves
the numerator

$$
B(c)(q^2+pq+p^2)
-pq\bigl(A(c)-(q^Q-p^Q)\bigr)
       \bigl(q^{2Q}+(pq)^Q+p^{2Q}\bigr).
$$

The retained exact replay evaluates this degree-three polynomial on
$1316074012952492/10^{15}<c<1316074012952493/10^{15}$ by rational interval
arithmetic and obtains a positive lower bound. It also checks both
fourth-power endpoints. This finite witness, not a floating approximation,
certifies the second counterexample.

## Keep the signed payment

Define $\Delta_t(u)=(S_2 G_t)(u)-q_2(u)G_t(u)$ and
$K_{\alpha,t}(r)=(1-r)^\alpha G_t(r)$. The root-filter identity gives

$$
K_{\alpha,t+1}=L_\alpha K_{\alpha,t}+E_{\alpha,t},
$$

where

$$
(L_\alpha h)(r)=\frac b{(1+r)^\alpha}h(r^2)
 +\frac{ar}{1+r}\left(\frac{1-r}{1-r^{2/3}}\right)^{\alpha-1}
 h(r^{2/3}),\qquad
E_{\alpha,t}(r)=a(1-r)^\alpha r^{-1/3}\Delta_t(r^{2/3}).
$$

All terms extend continuously to the endpoints at each finite horizon.
At $\alpha=1$ the row sum is $(b+ar)/(1+r)\le\kappa_{1/4}<1$.
At $\alpha=5/4$, concavity gives $(1-r)/(1-r^{2/3})\le3/2$.
The row sum is at most

$$
h(r)=\frac b{(1+r)^{5/4}}+C\frac r{1+r},\qquad C=\sqrt{3/2}.
$$

Its derivative has the sign of $C(1+r)^{1/4}-(5/4)b$, which is positive
because $C^4=9/4>(5/4)^4/2$. Hence

$$
\|L_{5/4}\|\le h(1)=\frac{1+\sqrt3}{2\sqrt2}
                   =\kappa_{1/2}<1.
$$

Iteration retains every signed payment:

$$
K_{\alpha,t}=L_\alpha^tK_{\alpha,0}
       +\sum_{v=0}^{t-1}L_\alpha^{t-1-v}E_{\alpha,v}.
$$

If $D_\alpha=\sup_{t,r}(E_{\alpha,t}(r))_+<\infty$, positivity and
contraction give $\sup_t\|K_{\alpha,t}\|\le1+D_\alpha/(1-\|L_\alpha\|)$.
Conversely $E_{\alpha,t}^+\le K_{\alpha,t+1}$, since $L_\alpha$ is
positive. Thus the two uniform bounds are equivalent. Neither is supplied
by the contracting reference alone.

A bound $\|K_{\alpha,t}\|\le M$ preserves every positive atom and gives
$f_t(m)\le Mr^{-m}(1-r)^{-\alpha}$. Choosing $r=m/(m+\alpha)$ yields

$$
f_t(m)\le M e^\alpha(1+m/\alpha)^\alpha.
$$

In particular each fixed block moment is bounded, and
[[theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_index|L7774 excludes divergence]].
The uniform radial condition imposes this polynomial source envelope;
necessity for L529 and a strict-strength separation are both unknown.
Even a uniform bound at one fixed positive radius imposes an exponential
source envelope. The original arbitrary source-dependent constants must
not be silently replaced by either stronger quantitative requirement.

## Controls

For $3x-1$, the odd term is $ar^{1/3}(S_1 G_t^-)(r^{2/3})$ and its
geometric fraction is $u/(1+u+u^2)$. This produces exactly the same
$L_\alpha$. The selected residue and the defect retain the arithmetic sign.
Since $f_t^-(1)=a^t$, $f_t^-(0)=b^t$, and all other coefficients are at
most $a^t$, at $u=1/2$ one has

$$
\Delta_t^-(1/2)\ge\tfrac3{14}a^t-\tfrac27b^t\to\infty.
$$

Its multiplier in $E_{\alpha,t}^-$ is positive at $r=2^{-3/2}$.
The cycle $5,7,10$ separately gives coefficient $9/8$ per period. Thus
the minus control defeats the defect bound, despite the common contraction.

For $5x+1$, the filter selects residue three modulo five and uses
$a_5r^{-1/5}(S_3 G_t)(r^{2/5})$, $a_5=(5/2)^s$. The radial reference row
sum near one is $(1+5^\beta)/2^{\beta+1}$, with
$\beta=\alpha+s-1>0$. It is at least $(5/4)^{\beta/2}>1$.
Reference contraction itself fails; no divergent ordinary five-map orbit
is assumed. These calculations locate the exact control failures.
