---
name: theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_proof
desc: |
  Retain the sign at a fair count gap and vary the remaining
  time to recover its distribution. The two bounded visits
  convert the gap to a lag. A stopped martingale bounds the
  mass lost when the observed prefix grows.
tags: []
sources: []
created: 2026-12-24T06:24:44Z
updated: 2026-12-24T06:24:44Z
---

# theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_index|L14548]].
All logs are binary unless written as $\ln$. The limiting
component law is a probability of masses $d_E$ by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a),(b)]].
Each nonempty component has positive mass. Indeed it contains
the first tilted minimum of a start prime to three in it,
which is itself a supported head. One may start just after
an odd departure.

## 1. Sign on fair bits

Let $\tau$ be the first date with equal sites and $D_j=0$.
Equality then persists. In the fair experiment the events
through date $j$ that we use depend only on $u\bmod 2^j$.
At a tie the two sites change equally on changing the lift.
Use
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_proof|L14311 §§1 and 2]].
Writing $p_j=\Pr(\tau>j)$, we have
$$
 \begin{aligned}
 p_j&\sim 2L/\sqrt{\pi j},\qquad 0<L<\infty,\\
 \mathbb E D_j&=a,\qquad
 \mathbb E D_j^2\ll\sqrt{1+j},\qquad
 \sup_j\mathbb E\Gamma_j<\infty .
 \end{aligned}                                                \tag{4}
$$
Here $D_j$ is a martingale with steps of size at most one.
At date $j$ write the site of larger adjusted count as
$3^{g_j}$ times the other plus $I_j$, with $g_j=|D_j|$ and
$\Gamma_j^2=|I_j|/(1+3^{g_j})$. Put the $v$ path first at
a tie. Given the exposed bits the lower site's remaining bits
are fair. Write
$\operatorname{erf}(z)=2\pi^{-1/2}\int_0^z e^{-h^2}\,dh$.

For fixed $0<\eta<1$, $j=\lfloor\eta n\rfloor$, the event
$\tau>n$ with a zero of $D$ in $[j,n]$ costs $o(n^{-1/2})$.
Indeed discard any $\Gamma_i>n^4$ through $n$ at cost
$O(n^{-3})$ by (4). At the first such zero use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with zero gap and at least $\lfloor\sqrt n\rfloor$ further
steps until $n+\lfloor\sqrt n\rfloor$. On the bounded
intercept histories the survival probability is
$O((1+\sqrt{\log n})n^{-1/4})$. Only the bound at the
stopping date is imposed when conditioning. This multiplies
at most $p_j$, and $p_n-p_{n+\lfloor\sqrt n\rfloor}=o(n^{-1/2})$.

Thus, for $\sigma=\pm1$,
$$
 \Pr(\sigma D_n>0)=
 \mathbb E\left[\mathbf1_{\{\sigma D_j>0\}}
      \operatorname{erf}(g_j/\sqrt{n-j})\right]+o_\eta(n^{-1/2}).
$$
Indeed on $g_j\le A\sqrt n$, $\Gamma_j\le n^4$, $\tau>j$,
the moving-offset limit in L14135 is uniform by subsequences.
Its $o(1)$ error multiplies $p_j$. The remaining large gaps
cost $O(1/(A^2\sqrt n))$ by (4), so let $A\to\infty$.
Replacing the error function by $2z/\sqrt\pi$ costs
$O(\sqrt j/(n-j))$ by its $O(z^2)$ remainder.
Since $2\mathbb E(\sigma D_j)_+=\mathbb E|D_j|+\sigma a$,
letting $\eta$ decrease to zero proves
$$
        \sqrt n\,\Pr(\sigma D_n>0)\to (L+\sigma a)/\sqrt\pi .
$$

In fact on $z>0$ we have weak convergence of finite measures
$$
 \sqrt n\,\Pr(\sigma D_n>0,\ g_n/\sqrt n\in dz)
 \ \longrightarrow\
 \frac{L+\sigma a}{\sqrt\pi}\,2z e^{-z^2}\,dz .                \tag{5}
$$
For details, first take any subsequential weak limit on
$[0,\infty)$, using (4) for tightness. Apply the preceding
survival comparison from $n$ to $n+\lfloor h n\rfloor$ with
fixed $h>0$. The integral of $\operatorname{erf}(z/\sqrt h)$
against the limit is $(L+\sigma a)/\sqrt{\pi(1+h)}$.
Integration by parts gives exactly this answer for (5).
These integrals determine the measure. Differentiating in
$1/\sqrt h>0$ gives the Laplace transform in $z^2$ of the
measure multiplied by $z$, with bounded differentiated
integrand locally in the parameter. Equivalently, weight by
$z e^{-z^2}$ and take polynomial moments in $e^{-z^2}$ on
$[0,1]$. Polynomial approximation determines the weighted
measure. The total mass fixes the atom at zero, here zero.

## 2. A late comparison on integers

Work first on a real octave $[2^w,2^{w+1})$, $b=\lfloor w\rfloor$
with $b=B+O(\log B)$. The argument also permits any integer
$t=6B+O(1)$. Use the comparison in
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_proof|L14311 §§3 to 5, (5) to (9)]].
We specify the retained quantities since the needed test
includes actual sites. Put
$$
 n=\lfloor(b-b^{0.90})/\gamma\rfloor,\qquad
 l=\lfloor b^{0.84}\rfloor .
$$
Then $t>n+l$. Equation (5) there compares any bounded
indicator of the future from $n+l$ on with a restart at
$n$ after fair bits, at absolute error $O(b^{-0.68})$.
On histories fused by $n$ the comparison gives $H=0$.
Apart from $o(b^{-1/2})$ mass the remaining histories satisfy
the good event of that proof and
$$
 b^{0.48}\le g_n\le b^{0.53},\qquad
 W=w-n+\theta\min(a+J_n(v),J_n(u))=b^{0.90}+O(b^{0.54}).
$$

Fix such a history. The path $A$ of higher adjusted count
is $v$ when $D_n>0$ and $u$ otherwise. Write $B'$ for the
other path. By the replacement in §4 there, the restarted
sites in order $B',A$ can be taken to be
$$
         \lfloor2^W Z\rfloor,\qquad
         \lfloor2^W3^{g_n} Z\rfloor,\qquad
         Z\ \text{uniform on }[1,2).
$$
The conditional error is $o(1)$ uniformly. The replacement
agrees in site by $\lfloor W/3\rfloor$ further steps except
on this error set, earlier than the comparison at $t$.
By §5 there the two component labels converge jointly to
independent copies of the component law, uniformly on these
histories. This uses the finite-place rational Subspace
Theorem. In particular the probability of a common escaping
component is $Q+o(1)$.

For any fixed $\zeta>0$, apart from conditional probability
at most $2\zeta+o(1)$, the two restarted paths visit sites
bounded in terms of $\zeta$ at dates $h_A,h_{B'}$ from
restart, each $O_\zeta(b^{0.90})$, with
$$
         h_A-h_{B'}=\theta g_n/\gamma+O_\zeta(b^{0.45})
$$
by (7) there. The time $t-n$ exceeds these dates by an amount
tending to infinity. There are only finitely many ordered
pairs of bounded sites. In different components both tests
fail. In one cyclic component both tests pass for large $B$,
since the lag interval eventually covers a period and both
paths have entered the cycle. This requires no bound over
all cycles simultaneously.

In one escaping component choose fixed durations from the
two bounded sites to a common site. Adding these durations
to the visit dates changes their difference by $O_\zeta(1)$.
At time $t$ both paths have passed this common site. Since
there is no repetition, the only possible positive lag is
the extra time needed by $A$ to reach the site of $B'$,
and equals
$$
       \theta g_n/\gamma+O_\zeta(b^{0.45}+1)>0 .
$$
Thus its sign in $H$ is $\operatorname{sgn}D_n$. After
division by $\sqrt B$ its size is
$(\theta/\gamma^{3/2})g_n/\sqrt n+o_\zeta(1)$ uniformly,
using the upper cutoff for $g_n$.

All conditional errors multiply $O(b^{-1/2})$ by (4).
The endpoints of the scaled lag interval have zero limiting
mass by (5). Taking the limit and then sending $\zeta$ to
zero gives
$$
 \begin{aligned}
 \lim\sqrt B\,\Pr(H=\sigma)
  &=\sqrt{\gamma/\pi}(L+\sigma a)Q
     \int_{r\gamma^{3/2}/\theta}^{s\gamma^{3/2}/\theta}
                     2z e^{-z^2}\,dz\\
  &=(L+\sigma a)KQ .
 \end{aligned}
$$
Uniformity for the indicated octaves follows by taking
sequences. Sum over the first $\lceil2\log B\rceil$ dyadic
pieces below $X$. The remaining fraction is $O(B^{-2})$,
and rounding and the positivity condition affect only
$O_I(1+\log B)$ inputs. This proves (1).

## 3. Fixed binary classes

First (1) also holds on any fixed residue class modulo a
power of three. To see the needed precision, apply the
progression argument of
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_proof|L14311 §6]]
through the first $j=\lfloor B/10\rfloor$ bits. The two
prefix laws differ from fair bits by exponentially little.
Fused prefixes give $H=0$, leaving mass $O(B^{-1/2})$.
Discard the binomial exceptions there so the count gap is
$O(B^{0.7})$. On each remaining prefix let $p$ be the smaller
adjusted count. The lower site ranges over a progression
of step $3^p$ on an interval of binary log length
$W'=B-j+\theta p+o(1)$, with the extra prescription
multiplying the step by the fixed modulus. The other site
is the affine function with slope $3^{g_j}$ there.
The two progression laws of the pair of sites at $t$ differ
by $o(1)$, uniformly by
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]].
Indeed both log moduli are at most $\theta j+O(1)$,
$W'\ge B-j+o(1)$, and $t-j$ exceeds the log modulus divided
by $\gamma$ plus $W'$. All future tests are functions of
these two sites. The error thus costs $o(B^{-1/2})$.

Now fix the class $z$ modulo $2^m$. At date $m$ the lower
site runs through one progression of step $3^p$ for a fixed
$p$, and the other equals $3^{|D_m(z)|}$ times it plus a fixed
integer. The upper endpoint of this progression has logarithm
$B+O_m(1)$, and a fixed initial omission is harmless. Apply
the preceding result with time $t-m$. The lag cutoffs still
have the same scaled limits by continuity in (5).
If $D_m(z)<0$ the two labels have been interchanged.
At a count tie the signed limit is zero, including the
already fused case. Consequently
$$
        \sqrt B\,\mathbb E(H\mid u\equiv z\bmod 2^m)
               \to 2KQ D_m(z).
$$
The neighbor case uses $D_1(u)=(-1)^u$.

By (1) the signed measures have bounded total variation.
The cylinder limits therefore give weak convergence on
$\mathbb Z_2$ by uniform approximation of continuous
functions by locally constant functions. The norm of the
limit is the supremum of its absolute mass sums over the
binary partitions, namely $2KQ\lim_m\mathbb E_{\rm fair}|D_m|$.
On any cylinder fused at finite time every sufficiently
fine subcylinder has zero limiting mass. The union of the
fused cylinders has full Haar probability by (4). This
proves (2), allowing also the zero measure.

## 4. Growing prefixes

Fix $k$ and put $j=\lfloor B/2\rfloor$, $l=\lfloor B/4\rfloor$.
On the original inputs $H\ne0$ requires $\tau>j+l$.
Up to date $j+l$ fair bits cost only exponentially small
absolute error by counting residues. Let $A$ be the event
that $D_i=0$ at some $k\le i\le j$. Stopping the martingale
at the first such zero or $j$ gives
$$
 \mathbb E_{\rm fair}(|D_j|\mathbf1_A)
          =\mathbb E_{\rm fair}|D_j|-\mathbb E_{\rm fair}|D_k|.
$$
Indeed the signed gap cannot change sign before that zero,
so the stopped absolute value has expectation
$\mathbb E_{\rm fair}|D_k|$.

Apply L14135 to the remaining $l$ fair steps on $\tau>j$.
The conditional survival bound is
$O((1+g_j+\sqrt{\ln(2+\Gamma_j^2)})/\sqrt B)$.
The constant and logarithmic terms have expectation $o(1)$
on $\tau>j$ by (4) and Cauchy-Schwarz. Hence
$$
 \limsup_{X\to\infty}\sqrt B\,\Pr(A,\ H\ne0)
       \ll L-\mathbb E_{\rm fair}|D_k|.
$$
For $k\le m\le j$ the two signs at $k,m$ agree outside $A$.
For fixed $k$ the signed limit weighted by
$\operatorname{sgn}D_k$ is $2KQ\mathbb E_{\rm fair}|D_k|$
by (2). Send $k$ to infinity to obtain (3).
