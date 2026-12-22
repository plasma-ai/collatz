---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/native
title: "Preparing the receiver tests and bounding variation"
desc: |
  The native prefix integrals and two binary cutoffs give the score
  comparisons for every extension of a successful residue.
tags: []
sources: []
created: 2026-12-20T20:10:44Z
updated: 2026-12-20T20:10:44Z
---

# Preparing the receiver tests and bounding variation

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

The preparation here and the [one at 456 trits](coarse.md)
supply two versions of the receiver test. Both use the
[early forecast](early.md) at threshold $4.352$ on its revised
calendar. The preparation at 600 trits also applies at threshold
$4.755$ on the original calendar for the [six-state proof](six.md).

This page derives the bounds from the indicated outside laws
on profiles, signed transfer, histograms, renewal and spectral
bands. The [finite check](evidence/util/preparations.py) computes
the mass and cost inequalities. The analytic laws themselves
are inputs from the linked development. Write $\rho$ locally
for the multiplier $.88521066643466$.
All logs are binary.

## The enlarged family

Use the [verified grid](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeVerifyAll.lean), the original clocks and the
native address $r=23967703934892055739$ modulo $M=3^{41}$.
For each $67\le t\le143$ let $a=59\cdot2^{t-6}$ and
$b=a+2^{t-67}$. For every positive odd integer $c$ with
$$
 a-8192 M<c\le b,\qquad c\equiv2^t r\pmod M,
$$
attempt to recover a length-$t$ head ending with its 41st mark.
Its numerator has the form
$$
  c=3^{40}2^{e_0}+3^{39}2^{e_1}+\cdots+2^{e_{40}},
  \qquad 0=e_0<e_1<\cdots<e_{40}<t.
$$
Starting with $c$, at step $j$ let $2^{e_j}$ be the exact power of
two dividing the remainder and subtract $3^{40-j}2^{e_j}$. Accept
if the first 40 remainders are positive and the last is zero.
Success gives the displayed representation since each subtraction
increases the valuation if a positive remainder remains, and
$c<2^t$. By [the binary numerator formula](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativePrefix.lean) the head has its
marks $e_j$ bits before the end. No two accepted pairs $(t,c)$ have
the same head. All heads are prefix-free since they end at the same
mark count.

Keep the heads with positive integer credit below. Extend each by
all suffixes to 1,028 bits passing the same count and offset tests
in [NativeSeed.ext](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeBridge.lean). The resulting union $P$ is a native
preparation. Each of its first 41-trit residues is $r$ by the
congruence and the head residue rule.

## Charging one head

The cut time $t\le143$ is below $\mathrm{nativeCut}(41)=152$.
The remaining offset must lie in $(l,l+w]$ where
$l=(a-c)/M$ and $w=2^{t-67}/M$. By [NativeReady.lower](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeBound.lean)
and [nativeLaw](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeBridge.lean), the probability of passing the remaining
tests including the stop at the 2,044th mark is at least the grid
charge on $[l+w/128,l+127w/128]$. Indeed the 1,028-bit preparation
and subsequent clock have joint probability exactly the expectation
of the survival probability given the 1,028-bit count, with the
offset and count tests imposed as in [Valid.ext_sum](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeBridge.lean).
Summing these bounds weighted by $2^{-t}$ is valid by prefix
disjointness. This proves the same inequality as [Valid.income](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeBridge.lean)
for any finite list of these heads. The original choice of 576
heads enters none of the per-head estimates.

The grid charge dominates the integral of
$\mathrm{posR}(41,t)F-\mathrm{negR}(41,t)H$ on that interval by
[the signed density bound](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeTransfer.lean). Both profiles vanish outside
$[0,8192]$. Clip each endpoint to that interval. For an endpoint $z$
the script uses the integer coordinate $A=2^{15}\mathrm{unit}\,z$,
where $\mathrm{unit}=2^{74}M$. Columns $(x,f,h,u,v)$ are the
[grid fields](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeGrid.lean) in each 432-bit [tape record](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Data/NativeData.lean).
For $x_i\mathrm{unit}\le A\le x_{i+1}\mathrm{unit}$ set
$$
  U(A)=\mathrm{unit}\,u_i+(A-x_i\mathrm{unit})f_i,\qquad
  V(A)=\mathrm{unit}\,v_i+(A-x_i\mathrm{unit})h_i.
$$
At the last node use its stored integral. These functions divided
by $2^{75}\mathrm{unit}$ are the two integrals from zero by
[primitive_point](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativePaid.lean). With the [price numerators and denominator](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativePrice.lean)
at $(41,t)$ the scaled contribution is therefore at least
$$
 \frac{3\big(\mathrm{posN}\,\Delta U-\mathrm{negN}\,\Delta V\big)}
 {2^{84+t}\mathrm{denN}}.
$$
This includes the weight $2^{-t}$ and scale $3\cdot2^{65}M$.
Floor each positive contribution in units of $10^{-12}$, using
the multipliers for the appropriate preparation below. The same
argument with the terminal count changed works at 800 bits.

## Changing the terminal prices

Use the profiles $F,H$ on the [verified grid](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeVerifyAll.lean), including their
original normalization as panels on $[0,8192]$. Replace the two
multipliers $.563,.425$ in the [transfer bound](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeEnvelope.lean) by
$.55480,.40445$. The transfer inequalities are separate and
homogeneous in the profiles, so both hold after these positive
rescalings. In [the original notation](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeTransfer.lean) the signed density
at count $j$ and duration $t$ is now $P F-N H$ where
$$
 P=.55480(.994)^j(.9966654)^{-t},\qquad
 N=.40445(1.09)^j(1.0451048)^{-t}.
$$

For $41\le j\le400$ let
$t_j=88+\lfloor\log_2(3^j)\rfloor$ and $n_j=1028-t_j$. The
narrowed analogue of [nativeJoint](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeClockDefs.lean) at the cut is
$$
 J_j=\sum_{i=450}^{519}
  2^{-n_j}\binom{n_j}{i-j}p(1028,i),
$$
where $p(1028,i)$ is the [suffix clock probability](native.md).
For $P,N$ evaluated at $(j,t_j)$ the script checks
$$
 \frac{512(2P-N)_++489(2P-3N)_+}{2000}
        \le \max(0,J_j-1/2000).                                    \tag{1}
$$
Here $x_+=\max(x,0)$. The probabilities $p(1028,i)$ have common
denominator $2^{3195}$. With $P,N$ stored over a common denominator
$d$, the left numerator in (1) over $2000d$ is `bill`.
When this numerator is positive the check multiplies through by
$2000d\cdot2^{3195+n_j}$. Also $2P\le N$ at $(400,t_{400})$,
and hence for all smaller durations at count 400, since $P/N$
increases with duration.

For clarity, the integral of $(PF-NH)_+$ is at most the left
side of (1). Put $L=(3F-2H)_+$. The grid gives $F\le2H$, so
$0\le L\le2F$ and $H\ge(3F-L)/2$. Splitting $F$ into $L/2$ and
$F-L/2$ yields
$$
 (PF-NH)_+\le
 (P-N/2)_+L/2+(P-3N/2)_+(F-L/2).
$$
The grid bounds the two component integrals by $.512$ and $.489$
respectively, as in [the envelope calculation](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeEnvelope.lean).
The positive part vanishes at count 400 for every allowed duration.

## Applying the new prices

At time $t_j$ an offset interval containing $[0,8192]$ with negative
left endpoint gives success probability at least $J_j-1/2000$.
Indeed the binomial sum gives the exact count and clock probability
and [nativeOver_cap](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeTail.lean) bounds the possible loss from the offset.
This is the [terminal inequality](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeFuture.lean) with the restricted count
range. The argument of [NativeReady.lower](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeBound.lean) now applies
using (1) in place of the original floor test. The width, clipping
fraction, binary recursion and cutoff are unchanged. In particular,
if the tightened interval sees the profile at the cut then the full
interval contains $[0,8192]$ with negative left endpoint up to
zero-integral boundary cases.

Use the [prefix enumeration](native.md) with these two multipliers
and keep its 49,806 positive terms. For each prefix use only
extensions passing the narrower mark range, the original offset
test and the original clock. Their total in units of $10^{-12}$ is
8,475,399,427,924 after rounding the grid contributions down.
The 1,028-bit preparation is still a NativePrep since its new mark
range is contained in the original one. In particular the original
band estimates remain valid with the same normalized mean, square
and remainder estimates.

## Scores and weights

Use the 1028-bit preparation with counts 450 through 519.
Use the notation $P$ from [native_entrance_credit](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/Native.lean). Put
$K=3\cdot2^{65}$, $a=59/64$, $c=2^{-67}$.
Let $A$ be [frameWords P 4223](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectFrames.lean) and let $I$ be
[nativeInitial P](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/NativeDefs.lean), before the final upper offset test.
Write $L(J)$ for the [fine forecast](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/Offers.lean) on the native cylinder
for a family $J$ with all weights one. Write $P_j$ for averaging with
the first $j$ trits fixed, including the 41 native trits.
With $\mathcal D$ the [native score operator](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectScore.lean),
$$
\begin{split}
 \mathcal D&=1-.19\big(.217702461085 P_{2044}
             +.196355326703 P_{2156}+.190096599398 P_{2276}\big),\\
 \rho&=.88521066643466,\qquad P_{600}\mathcal D=\rho P_{600},\\
 0<\theta&=\frac{8.2}{K\,3^{41}\operatorname{bmass}(I)}
      \le \alpha=\frac{8.2}{8.475}<1.
\end{split}
$$
The normalized score for this preparation is
$S=\theta\mathcal D L(A)$. Let $M=P_{600}S$. By
[frameLaw_mean](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectFrames.lean), [prep_mass and the offset estimate](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectFinish.lean),
$K\,3^{41}\operatorname{bmass}(I\setminus A)\le4\cdot10^{-10}$,
so
$$
 \mathbb E M\ge m=\rho(8.2-4\cdot10^{-10}).
$$
By [NativeBandBounds.score](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectJoin.lean), $S-M=X+R$ with
$\|X\|_2\le\sigma=.041750169$ and $\|R\|_1\le10^{-9}$,
all norms taken on the uniform native cylinder.
Let $\tau$ be the applicable threshold above. We need
$\mathcal D L(J)\ge\tau$ for every accepted extension. Here
$J$ is a family of seeds with unit weights.

## A countwise histogram bound

Cut the binary words at length $h$. For $i$ marks in the first $h$
bits write $k=2044-i$. Let $T_i$ consist of all suffixes ending in
their $k$th mark with length between $4088-h$ and $4223-h$. This
is a prefix-free family of fair-bit probability
$$
 p(h,i)=\Pr(\operatorname{Bin}(4223-h,1/2)\ge k)
        -\Pr(\operatorname{Bin}(4087-h,1/2)\ge k).
$$
We use only $1\le k\le4223-h$. Write $f_i$ for
[refHead](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorBands.lean) of $T_i$ at depth $D=2400-i$. This nonnegative
function has mean $p(h,i)$.

Suppose $J$ consists of all concatenations of heads in $W_i$ with
tails in $T_i$ for the respective counts $i$. Suppose each such head
has offset in $[a,a+w]$. Fix $t$ in the native cylinder, and form
a histogram $g_i$ on the $D$-trit group. For each $u\in W_i$ with
integral inverse source
$$
 z=\frac{2^h t-2^h\operatorname{boff}(u)}{3^i}
$$
add $K3^{2400}/2^h$ at $z\bmod 3^D$. Then
$$
 0\le g_i\le \gamma(h,w,d):=K(w+3^d/2^h),\qquad d=2400.
$$
Indeed the integer numerators $2^h\operatorname{boff}(u)$ in one
bucket lie in a single residue class modulo $3^{2400}$ in an interval
of length $2^h w$. They are distinct by [strip_sum_le](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/LateSpacing.lean),
or by decoding the least occupied bit successively at fixed count.
The same bound with $d=j$ holds for the histogram averaged on its
first $j-i$ trits, for $i\le j\le2400$. This just changes the
congruence to one modulo $3^j$ and each contribution to $K3^j/2^h$.

The head and tail decomposition of the binary transfer gives
$L(J)(t)=\sum_i\mathbb E_z g_i(z)f_i(z)$. In fact a valid head
contributes $K3^i2^{-h}f_i(z)$ and an invalid head contributes zero.
For $j\ge i$, adjoining $3^j v$ to $t$ shifts $z$ by
$3^{j-i}2^h v$, a uniform extension when $v$ is uniform.
Consequently $P_j$ on a summand averages $f_i$ at depth $j-i$,
or equivalently averages $g_i$ there. Denote this latter projection
on the $D$-trit group by $Q_{j-i}$.

In particular $I$ has just this form with $h=1028$, $W_i$ the
prepared heads with count $450\le i\le519$, and $w=c$.
Since $L(A)\le L(I)$, the preceding argument at $j=600$ gives
$$
 M\le A_0:=\alpha\rho\gamma(1028,c,600)
                \sum_{i=450}^{519}p(1028,i).
$$
The mean is used at full suffix depth $2400-i$ even though $600-i$
can be less than the remaining number of marks.

## Uniform guarantee on all extensions

For $2276\le q<2400$ put $h=3881$ and use
$J=\{u\in I:\operatorname{boff}(u_{[1,h]})\le a+c+2^{-80}\}$.
Its head condition includes the fixed preparation of the first
1,028 bits. Every suffix of length at most $4223-h$ has offset
at most $3^{4223-h}$ by the elementary binary recursion. The offset
increment after the cut is at most $3^{2044}2^{-h}3^{4223-h}\le
2^{-80}$, so $J\subseteq A$. Also
$$
 K3^{41}\operatorname{bmass}(A\setminus J)\le8\cdot10^{-10}.
$$
For this last bound, any removed word has final offset greater than
$a+c+2^{-80}$. After its first 1,028 bits the suffix $v$ must satisfy
$1\le 2^{80}3^{519}2^{-1028}\operatorname{boff}(v)
\le 2\cdot10^{-20}\operatorname{boff}(v)$.
Summing over suffixes as in [native_offset_tail](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectOffset.lean) and
using [prep_mass](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectFinish.lean) gives the bound
$.751\cdot86\cdot2\cdot10^{-20}\cdot4224\cdot4223/4$.

At a fixed $t$ apply the histogram calculation to $J$ with
$w=c+2^{-80}$. For $d_i=q-i$ the error of replacing $f_i$ by
$Q_{d_i}f_i$ in the pairing is bounded by
$$
 \gamma(h,w,2400)\,\frac{\|f_i-Q_{d_i} f_i\|_1}{2}.
$$
The factor $1/2$ follows since the difference has mean zero and the
histogram is between zero and $\gamma$. The variation factor is at
most $p(h,i)$ by positivity. When $100k\le67d_i$ it is also at most
$V(d_i)$ from [ForecastHit](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastHit.lean). To see this apply
[Ledger.valid](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorChain.lean) with [ForecastRenew.ledger](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastRenew.lean) and
[Renew.verify](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorRenew.lean) on the same MixedProfile input as in the
forecast. The hypotheses of [Holds](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorVariation.lean) are met by $T_i$ on
the ambient group of depth $d_i+2500$, since the suffixes form
a prefix-free family ending in a mark. As
$d_i\le D\le d_i+320$, [variation_short](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorVariation.lean) shortens its
second projection to $D$, then [refHead_proj](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorProject.lean) identifies
the resulting function with $f_i$ lifted from depth $D$.

It follows that $|L(J)-P_qL(J)|\le v_q$ everywhere, where
$$
 v_q=\gamma(h,w,2400)\sum_{i=2044-(4223-h)}^{2043}
 \begin{cases}
  \min(p(h,i),V(q-i)) & 100(2044-i)\le67(q-i),\\
  p(h,i)&\text{otherwise}.
 \end{cases}
$$
For $q=2400$ use $J=A$ and $v_q=0$. Since $q\ge2276$ all three
debits are fixed by $P_q$. Put $U_q=P_q(\theta\mathcal D L(J))$.
Define $F_q$ by the native condition and
$U_q\ge s_q=\alpha(\tau+v_q)$. Every lift then has
$\mathcal D L(J)\ge U_q/\theta-v_q\ge\tau$, as asserted.

## Counting the surviving coarse classes

Let $X'=P_q(X-P_{600}X)$. We have $P_{600}X'=0$ and
$\|X'\|_2\le\sigma$. Also $U_q-M=X'+R'$ where
$$
 \|R'\|_1\le 2\cdot10^{-9}+(2-\rho)\,8\cdot10^{-10}
 \le 3\cdot10^{-9}=:\eta.
$$
Here centering the earlier remainder costs at most twice its norm,
$P_q$ is a contraction, and $\|\mathcal D\|_{1\to1}\le2-\rho$.

## Two cuts for the 600-trit test below 2276

Choose an intermediate depth $2276<n<2400$ and
$h=77+\lfloor n\log_2 3\rfloor$. In the [shorter test](native.md)
define the family $J$ with the head offset cutoff $a+c+2^{-80}$
at this $h$. For the two choices of $n$ below
$$
  3^{2044}2^{-h}(3/2)^{4223-h}\le 2^{-80}.
$$
Indeed a length-$l$ suffix has offset at most $(3/2)^l-1$ by
induction on its first bit. Thus the family is still a subset of
$A$, with the same bound on discarded mass as before.

For $u<v$ let $B(u,v,H)$ be the variation bound from
[the histogram estimate](native.md)
with binary cut $H$, width $c+2^{-79}$, lower projection $u$
and upper projection $v$. Explicitly, use $\gamma(H,c+2^{-79},v)$
times the sum over $i$ of $p(H,i)$ capped by $V(u-i)$ whenever
$100(2044-i)\le67(u-i)$. This bounds
$|(P_v-P_u)L(J)|$ when $H=h$ or $H=3881$.
For both choices membership in $J$ only needs the first $H$ bits
besides the clock, and those heads have offset at most $a+c+2^{-79}$.
Averaging the histogram to depth $v-i$ is valid because the two
suffix projections depend only on those trits.

With $\beta=.19\cdot .190096599398$, use the identity
$$
 (1-P_q)\mathcal D=
 (1-P_n)+(1-\beta)(P_n-P_q)+\beta(P_n-P_{2276}).
$$
Consequently the uniform charge in the shorter test can be taken as
$$
 B(n,2400,3881)+(1-\beta)B(q,n,h)+\beta B(2276,n,h).
$$
All three terms concern the same family. The gain comes from using
the shorter binary prefix $h$ for the lower band. For $q=2230,2260$ choose $n=2320,2330$ respectively.
Define $U_q$ and $F_q$ as above using this charge and the
corresponding family. With $B=D_{79}$ these are exactly the
[receiver cutoffs](receivers.md) at the chosen threshold.
