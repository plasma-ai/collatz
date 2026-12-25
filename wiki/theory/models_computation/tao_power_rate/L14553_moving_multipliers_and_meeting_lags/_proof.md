---
name: theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags/_proof
desc: |
  Vary the time left in a fair comparison to determine the gap
  law. Two bounded visits give the lag on escaping paths. Strip
  the halving steps before applying the comparison to a rounded
  multiplier. Bisect the chain to bound the total error.
tags: []
sources: []
created: 2026-12-24T06:33:42Z
updated: 2026-12-24T07:24:58Z
---

# theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags/_index|L14553]].
Write $J_j$ for the odd count before date $j$. Logs are binary
unless written as $\ln$.

## 1. The moving count gap

First take $v=3^m u$. With fair low bits of $u$ write
$D_j=m+J_j(v)-J_j(u)$ and let $\tau$ be the first simultaneous
agreement in site and adjusted count, so $D_\tau=0$.
For integer $b=B+O(\log B)$ set
$$
 n=\lfloor (b-b^{.90})/\gamma\rfloor,\qquad
 h=c\sqrt\gamma=\lim m/\sqrt n .
$$
By [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]],
for fixed $q\ge0$,
$$
 \Pr(\tau>n+\lfloor qn\rfloor)
        \longrightarrow \operatorname{erf}(h/\sqrt{1+q}).
$$
We claim that on $\tau>n$ the unnormalized law of $D_n/\sqrt n$
tends weakly to $f_h(z)\,dz$ on $z>0$.

At date $j$ the site of higher adjusted count is $3^{|D_j|}$
times the lower one plus an integer $I_j$, breaking ties in
favor of $v$. Write $\Gamma_j^2=|I_j|/(1+3^{|D_j|})$.
By [[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_proof|L14311 §1]]
the lower site's remaining bits are fair, $D_j$ is a
martingale with steps bounded by one and
$\sup_j\mathbb E\Gamma_j\ll1$ uniformly here. Indeed both
initial affine intercepts are zero and the drift coefficient
there is independent of $m$.

The chance of any $\Gamma_j>n^4$ through $n$ is $O(n^{-3})$.
At the first zero of $D$ by $n$ with intercept within this
bound, survival to $n+\lfloor\sqrt n\rfloor$ costs $o(1)$
conditionally by L14135 at zero gap. The survival probabilities
at these two deadlines differ by $o(1)$ by the same theorem.
Thus $D_n>0$ except for $o(1)$ mass on survival.

Since $\mathbb E D_n^2\le m^2+n$, the restricted laws are
tight. We identify the limit by varying the remaining time
as in [[theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_proof|L14548, proof of (5)]].
For $q>0$ condition at $n$ and apply L14135 to the
remaining $\lfloor qn\rfloor$ steps. On bounded scaled gaps
and $\Gamma_n\le n^4$ the error in replacing the conditional
survival probability by $\operatorname{erf}(|D_n|/\sqrt{qn})$
is uniformly $o(1)$ by subsequences. Every limit therefore
has mass $\operatorname{erf}(h)$ and integral
$\operatorname{erf}(h/\sqrt{1+q})$ against
$\operatorname{erf}(z/\sqrt q)$. Odd extension of this test
and convolution with a Gaussian of variance $1/2$ give exactly
these integrals for $f_h$. Its mass is $\operatorname{erf}(h)$.
Differentiating in $1/\sqrt q>0$ determines the integrals
of $z e^{-wz^2}$ for every $w>0$. The integrands of the
derivatives are locally uniformly bounded. Taking positive
integer $w$ gives all polynomial moments in $e^{-z^2}$ after
weighting by $ze^{-z^2}$. Polynomial approximation gives
uniqueness away from zero and the mass fixes the atom there.
This proves the claim.

## 2. The two contributions on integers

Work on a real octave $[2^w,2^{w+1})$ with $b=\lfloor w\rfloor$
as above. Use **Running a pair to the cutoff** in the paper's
`pair_law.tex`, as in
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_proof|L14311 §§3 to 5, (5) to (9)]].
Its initial gap range includes $m=O(\sqrt b)$ with intercept
zero. It compares bounded tests of both futures from
$n+\lfloor b^{.84}\rfloor$ with a restart at $n$ after fair
bits, at unconditional error $O(b^{-.68})$. The common
escaping event and its lag are readable from any equal-date
pair of sites, since advancing both clocks preserves the lag.

The good histories there lose $o(1)$ by the marginal binomial
bounds and the intercept estimate above. The lower site at
restart is uniform on an octave of log height
$$
 W=w-n+\theta\min(J_n(u),m+J_n(v))
      =b^{.90}+O(b^{.54}).
$$
On $\tau\le n$ both sites coincide. The probability of escape
there is $e+o(1)$ uniformly by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a),(b)]]
and subtraction at the octave endpoints. This gives the
atom at zero in (1) for $a=0$.

On survival retain $b^{.48}\le D_n\le b^{.53}$ at cost $o(1)$
by §1. The replacement in L14311 §4 now applies uniformly.
The restarted sites in order $u,v$ can be replaced by
$\lfloor2^W Z\rfloor,\lfloor 2^W 3^{D_n}Z\rfloor$ with
$Z$ uniform on $[1,2)$. The altered path agrees with the
original by $\lfloor W/3\rfloor$ more steps outside an $o(1)$
error. This suffices for the lag and for $H$ at $t$.
Here $D_n/\sqrt W\to\infty$ and $D_n\le2W^{.6}$, so §5
there gives independent limiting component labels uniformly
on the retained histories. The common escaping probability
is $Q+o(1)$.

For any fixed small $\zeta>0$, outside probability
$2\zeta+o(1)$ both paths visit bounded sites in
$O_\zeta(b^{.90})$ steps after restart. By (7) there the
second visit date minus the first, in path order, is
$$
                 \theta D_n/\gamma+O_\zeta(b^{.45}).
$$
For each bounded pair in one escaping component fix a
meeting. The further correction to the difference is
$O_\zeta(1)$ by finiteness. Thus $R/\sqrt B$ differs from
$pD_n/\sqrt n$ by $o_\zeta(1)$ uniformly on these histories.
Let $\zeta$ decrease to zero and apply §1. This proves (1)
on the octave for $a=0$.

Both paths have passed the chosen meeting by $t$ for large
$B$. For a common cycle both directions in $H$ then hold,
since the finitely many bounded pairs reach their cycles
in bounded time and the window grows. Different components
give zero and fused histories give zero. The continuous
density has no mass at the cutoffs, so
$$
         \mathbb E H(u,3^m u)\longrightarrow Q\int_0^A f_h(z)\,dz .
                                                               \tag{4}
$$
Sum the first $\lceil2\log B\rceil$ dyadic pieces below $X$,
losing $O(B^{-2})$ mass and negligible rounding errors.
The preceding arguments are uniform by taking sequences
of these octaves.

## 3. Division by a power of two

For the second choice in (1) expose $u=2^\ell w+r$,
$0\le r<2^\ell$. The low bits are fair up to exponentially
small error. By the parity bijection we can restrict to
$j=J_\ell(r)$ with $|j-\ell/2|\le B^{.35}$ at cost $o(1)$.
Here the parity rule extends to zero. Write
$$
 y=T^\ell u=3^j w+C,\qquad v=3^d y+I,\qquad d=m-j .
$$
Indeed $C=T^\ell r\le3^\ell$ by $T(x)+1\le3(x+1)/2$,
and $I=\lfloor3^m r/2^\ell\rfloor+b(r)-3^d C$.
Thus $d/\sqrt B\to\gamma c>0$ and
$\ln(2+|I|)=O(\sqrt B)$. Omitting nonpositive $v$ costs
only a bounded number of inputs.

Given this residue the low $\lfloor B/3\rfloor$ bits of
$3^d y$ are fair up to exponentially small error since the
step is odd. L14135 at zero initial gap shows that $3^d y$
and $v$ coalesce by then except on probability $o(1)$,
including automatic agreement for $I=0$. This preserves
the lag and component. Remove the progression on $y$ by
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
at date $\lceil6B\rceil$ with slopes $1,3^d$ and modulus
$3^j$. Both log slope and log modulus are $O(\sqrt B)$
on an interval of log length $B+O(\sqrt B)$, so there is
a fixed linear time margin. Equal-date sites determine
the test. The omitted lower interval has negligible mass
by the bound on $C$.

Apply the first case to the resulting full interval through
its upper endpoint. Its log cutoff divided by $B$ tends to
one, and the new gap parameter tends to
$\gamma^{3/2}c=(c-a/2)\sqrt\gamma$. Uniformity holds along
every sequence of retained residues. Finally
$R(u,v)=R(y,v)-\ell$, proving (1).

## 4. The chain

For $i<j<k$ a triangle of the three signed comparisons
has zero circulation when any two terminal sites coincide.
Starting with variable $3^i u$, use initial exponents
$0,j-i,k-i$. Its first $\lfloor B/2\rfloor$ bits are fair
up to exponentially small error. Three distinct terminal
sites require no counted agreement by this earlier date.
By [[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552 proof (3)]]
the probability is $O((k-i)^3 B^{-3/2})$. Recursively bisect
the index interval into nearly equal parts. Replacing an
edge by its two children adds one triangle of absolute
value at most three. At level $l$ there are at most $2^l$
triangles of span at most $2m/2^l$. Summing proves (2).

For $0\le i<m=O(\sqrt B)$ apply
[[theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_proof|L14548 §§2 and 3]]
to a single edge with input $3^i u$, log cutoff
$B'=B+\theta i$ and prescribed class zero modulo $3^i$.
For clarity the progression proof there still gives relative
precision. Expose $\lfloor B'/10\rfloor$ bits, leaving
$O(B^{-1/2})$ unfused mass. As in L14548 §3 discard the
binomial tails of exponentially small mass in a power of
$B'$, retaining a count gap of order at most $(B')^{0.7}$.
The extra log modulus is only
$O(\sqrt B)$ in that proof's L14125 comparison, so the
conditional error remains uniformly $o(1)$ on the retained
prefixes. The observation time $6B'+O(\sqrt{B'})$ still
exceeds the bounded visits by a linear margin, and the
rescaled lag cutoff has the same limit. Hence uniformly
$$
 \sqrt B\,\mathbb E H(3^i u,3^{i+1}u)
     \longrightarrow 2\sqrt{\gamma/\pi}(1-e^{-A^2})Q .
$$
Sum and subtract (4) to get (3). Taylor expansion at
$h=0$ gives the coefficient of $Q$ there as
$$
 \frac{2h^3}{3\sqrt\pi}
       \big(1-e^{-A^2}+2A^2 e^{-A^2}\big)+O_A(h^5),
$$
with positive cubic term for every fixed $A>0$.
