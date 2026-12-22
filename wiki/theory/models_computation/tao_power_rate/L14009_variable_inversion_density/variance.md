---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/variance
title: "Four variance tests and a choice of output digit"
desc: |
  At 6860 trits and 103757 shortcuts the deficit exceeds the required
  662.0205 bits. The resulting exponents are 97425 and 97619.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Four variance tests and a choice of output digit

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [six receiver hypotheses](receivers.md). We will obtain
$\rho>2^{-97425}$ using the central mass assumption and
$A(N)\ge\lfloor N/2^{97619}\rfloor$ for every positive integer $N$
using the timed pack assumption. Logs are binary except for $\ln$.

The shortcut $T$ halves even values and takes odd $x$ to $(3x+1)/2$.
Call an odd inversion a mark. A success at precision $n$ and clock
$C$ is a word of exactly $C$ inverse shortcuts, with $n-q$ marks,
ending in $F_q$ for some $q\in\{2230,2260,2280,2300,2340,2400\}$
with $q\le n$. Every extension of such a receiver to 2400 trits
supplies the appropriate counting input. A witness can select its own $q$.

Write $X(n,C)$ for a lower bound on the negative log of the fraction
failing, separately on each unit digit. It can always be zero.
Our objective is to get $X(n,C)>.055\,n\log 3+64$ at small cost
$C-(n-2400)\log 3+.055\,n\log 3$. The first part of the proof
gets $X$ to almost 12. The long sweeps increase it to more than 662.

## Starting estimates

* The [variance argument](growth.md) controls the same
  set of failures by four tests. In the first test, a displacement
  is expressed by pairs of inputs having a common legal output.
  The output digit can be chosen separately at the crossing of the
  two slices. Averaging the required number of pairs costs at most
  2.435. In the other tests, pad the selected low mask to a fixed
  number of marks and match the same high words across slices.
  The uncertainty in binary carries then depends only on the low
  part of the word. The replay uses both refinements.
* Apply the argument first to the 41-trit address, then to the sets
  at 600 trits with controlled conditional failure. For the passage
  to the six receiver tests take the union of the nested bounds
  and the [quantile bounds](quantiles.md). The latter add
  the [four-mark prefix](quantiles.md)
  to the initial address estimates. Each table entry is used on
  its own. No assumption on independence between the tests occurs.
* The two tables have 1,328,451 and 121,324 entries. For example,
  the first gives $X(2950,14663)\ge524442/65536>8$. The second gives
  $X(3249,18538)\ge785274/65536>11.98$. Use 31-step ticks in
  [both starting calculations](quantiles.md).
  Initial doublings fill any unused time. The same padding rules
  allow up to 12 extra marks per additional tick.

## The long sweeps

For a proposed positive bound $D$ that fails, take the uniform law
on failures on a violating digit. Write the input as $i+3V$,
$M=3^{n-1}$ and $\delta=\log M-H(V)<D$. The density relative to
uniform is at most $2^D$. Start with five doublings, giving the
translated free coordinate $Z=2^5 V+\mathrm{constant}$.
Every allowed prefix from a failure leaves a failure for the
remaining clocks by concatenation.

Use the [phase average](opening.md) with
$T_n=\lceil317(n-1)/200\rceil+15$ after the five doublings.
For nominal duration $d$ and header width $h$ take
$$
\begin{array}{c|rrrrrrr}
 h&54&58&64&70&81&100&132\\
 b&88&88&88&88&110&125&155\\
 D_h&98&66&30&30&20&14&9\\
 65536 e_h&4&4&4&15&4&4&4
\end{array}
$$
After $b-h$ doublings take an initial duration chosen uniformly
from $0,\ldots,d-1$, then durations $d$, shortening the last to
end at $T_n$. Only durations greater than $h$ are active. Put
$$
 S=T_n-(b-h)+d-2h-1,\quad w_j=(d-|S-jd|)_+,\quad
 g=(d-h)\beta/d,\quad C_0=C-31\lceil(5+T_n)/31\rceil .
$$
There are $w_j$ phases with $j$ active rows. Use at most 114 rows
and always require $n-22\lceil S/d\rceil\ge200$.
For each family with fixed $d,h,K,\beta$, set
$$
 z_0(l)=2^{-X(l,C_0)},\quad
 z_{j+1}(l)=\min_a\sum_{r=0}^{22}a_r z_j(l-r),\quad
 H_*=\frac1d\sum_j w_j(-\log z_j(n)).
$$
Here $r$ counts marks in the row and $a$ ranges over verified
weights. The log-sum inequality with actual branch probabilities
$\pi_r$ gives the bound $-\log z_{j+1}(l)$ on the expected sum of
$-\log z_j(l-r)$ and $\log(\pi_r/a_r)$ for a minimizing policy.
The choice can change with the remaining precision.

The [443 policies](evidence/assets/variance.txt) are checked in three groups.

1. The first 105 use the [earlier expansion estimates](peak.md).
2. The next 16 use the [four-bit comparison](fourbits.md).
3. The remaining 322 use [both output digits](digits.md).
   For each positive mark count use half the reference weight on
   each digit. Translate the two output functions to put the
   shifts of each low mask in the same position. The fractions
   of input slices accepting a specified digit and accepting either
   digit then give two different ranks in the sorted input values.
   This bounds their average by a weighted combination of minima
   at several radii. The [conditional mask counts](masks.md)
   give an additional estimate for small sets. Keep the chosen
   digit in the history. Its conditional relative entropy to the
   equal split is nonnegative, and the continuation works on
   either digit. Thus the same recursion applies.

## Capped comparisons with exact binary positions

Here is the passage from these comparisons to the sweep inequality.
Use the [integer representation](lift.md) with $T=T_n$,
an independent uniform $W_0\in[0,2^T)$ and the label
$O=2^T Z-W_0\bmod M$. At elapsed time $a$ after $r$ marks,
the current integer $W$ represents the free coordinate $Y$ by
$$
              (O+W)/3^r\equiv 2^{T-a}Y \pmod{M/3^r}.
$$
A row of duration $d'$ and translation $t$ adds
$2^{T-a-d'}3^r t$ to $W$. Hence all remaining low bits agree with
those of $W_0$. As in the lift, conditional on $O$ and the history,
the row gains $\beta\,\mathbb E\log u$ for any nonnegative test
of uniform mean at most one on its active bits $[a+h,a+d')$
given the later bits. In the capped case impose $u\le 2^K$.

To apply the [tangent lemma](tangent.md)
without an extra normalization factor, let $p_s$ be the **joint**
density of $(O,W_0\bmod 2^{T-s})$ relative to uniform on its
product space. All $p_s$ are at most $2^D$. For $s=0$ this follows
from bijectivity in $Z$ at fixed $W_0$, and marginalization averages
densities. Write $\Phi_\tau$ for $x\ln x$ replaced below $\tau$
by its tangent, and put $R_s=\mathbb E_{\rm unif}\Phi_\tau(p_s)/\ln2$.
Take $\tau=2^{-j}$ for $D\le K-j$, $2\le j\le12$, or $\tau=0$
when $K\ge d-h$.

On each fiber with fixed label and later bits, choose the test
from the variational lemma with $x=p_{a+h}$. The uniform average
of $x$ over the active coordinates is $p_{a+d'}$.
Use this same test on all histories at that position. Averaging
the gains returns exactly the original joint law on the unused
bits, so the gain is at least $\beta(R_{a+h}-R_{a+d'})$.
For $\tau=0$ the density ratio on a fiber is automatically at
most $2^{d-h}$. Each position from $b$ to $T-1$ occurs $d-h$
times across the $d$ phases. Thus the average gain is at least
$g(R_b-R_T)$.

Let $P_b=H(2^b Z+U_{2^b})-H(Z)$ with fresh independent uniform noise,
and let $\delta_O=\log M-H(O)$. Since the low bits of $W_0$ are
uniform before conditioning, the ordinary joint deficits at $b,T$
are $\delta-P_b,\delta_O$ respectively. The tangent is below $x\ln x$
by at most $\tau$. Therefore
$$
       R_b-R_T\ge\delta-P_b-\delta_O-\tau/\ln2.
$$
For clarity, let $B=T-r\log 3-H(W)$ denote the deficit at one
history, with $O$ fixed. The entropy minimization in the lift gives
$$
 B_{\rm in}\ge
 \mathbb E\big[B_{\rm out}+\log(\pi_s/a_s)\big]
             +\beta\,\mathbb E\log u,
$$
where $s$ is the number of new marks. When the output digit is also
chosen, we have discarded its nonnegative relative entropy here.
At the start the average deficit is $\delta-\delta_O$.
At the end the [count of representatives](lift.md)
costs at most
$$
 \frac{1}{\ln2}\left(2^{-15}
            +\frac{(D_h+1)2^{h-b}}{1-2^{-20}}\right)< e_h.
$$
In fact $M/2^T<2^{-15}$. The variable part of each translation has
span at most $(D_h+1)2^{d'}$ by the
[header estimate](opening.md).
Each active row uses at least $h+1$ positions and multiplies the
scale by at most $3^{22}<2^{35}$, giving the geometric series.
The checker allows all the additional high masks of the two-digit
comparison as well. Summing the row inequalities and using the
recursion for the terminal deficit plus the log terms gives
$$
\delta-\delta_O\ge H_*-e_h+
                    g(\delta-P_b-\delta_O-\tau/\ln2).
$$
Dropping $(1-g)\delta_O\ge0$ gives
$$
          (1-g)\delta\ge H_*-gP_b-e_h-1.444g\tau .
$$

## Opening and integer update

Use the [26-bit test](near.md) at clock 31, then the
[branch-specific carry estimates](charged.md)
at clocks 62 and $b+5$. The latter tests charge for carries in
their reference weights. No further carry debit is due.
The [opening table](evidence/assets/charged.txt) contains 148 policies with
endpoints 62, 93, 115, 130 and 160.
For the two later tests write $\beta_i,K_i,d_i$ for their own
parameters and use
$$
 W_i=-\log\sum_r a_{i,r}2^{-X(n-r,C-31\lceil d_i/31\rceil)}.
$$
With $D\le D_0=\min(900,\lfloor X(n,C-31)\rfloor+3)$, take
$K_i\ge D_0$ or an uncapped test. Then
$$
 P_b\le4.124(\delta-X(n-5,C-31))+.0018+
       \sum_i\left((\delta-W_i)/\beta_i+
                        .532\,2^{D_0-K_i}\right),
$$
omitting the last term for each uncapped test. Insert this upper
bound into the sweep inequality and solve for $\delta$. Any
admissible $D$ at most the result contradicts $\delta<D$.

[The integer replay](evidence/util/opening.cpp) uses the [previous rounding rules](sweep.md)
with $U=65536$. It rounds upper probabilities up and lower deficits
down. For the opening, each difference multiplied by a rounded-up
coefficient is nonnegative, since each prefix preserves failure and
one fixed word per slice maps uniform input to uniform output.
The code can restrict the search in both clocks and trit counts,
or use only some of the available policies. No optimality is needed. In the implementation the exponent
$D_0-K_i$ in the opening surcharge is rounded up to at least $-20$,
which can only increase the charge. The queue has 389 slots, and
each scheduled delay is at most 388 ticks. For the opening tests the precision
is at least 2500, so the 26-bit comparison applies on the
original group. Later rows may reach precisions below 2230, where
the available deficit is simply zero. Each successful word has the
specified duration regardless of its receiver precision.

## From the replay to the count

The [replay](evidence/util/opening.cpp) with `-DVARIANCE` gives $n=6860$, $C=103757$ and
$$
 X(n,C)\ge\frac{43387383}{65536}=662.0389251708984375
           > 64+.055\cdot1.585\cdot6860=662.0205.
$$
Set $Q=3^{6860}$ and $H=\log(24Q)$, so $10876<H<10879$.
The [paired tree](paired.md) with the
[sum over segments](segments.md) supplies pairwise
incomparable digit-two crossings $24Q\le u<1536Q$. On a subset
of mass greater than $.16$ the visiting probabilities $m_u$ satisfy
$$
            m_u\le 2^{62}u^{-.945},\qquad J(u)\le6000+8H/3.
$$
There are at most $(Q/3)2^{-X(n,C)}$ failing residues on that digit.
For each one, the [crossing sum](paired.md)
over the permitted $u=v+kQ$ gives $\sum_k k^{-.945}<.873$.
The lost mass is at most
$$
     (Q/3)2^{-X(n,C)}\,2^{62}Q^{-.945}\cdot.873<.873/12.
$$
This leaves more than $1/12$.

Choose a single lift $t$ for each retained $u$, with $T^C t=u$.
Use the [same incomparability and size argument](opening.md).
The crossing paths are nonperiodic, and a relation between two
lifts would give one between the crossings by applying $T^C$.
The number $R$ of marks and the size of $t$ satisfy
$$
 4460\le R\le4630,\qquad 2^{C-2R}u\le t\le2^C3^{-R}u.
$$
Since $1536^{.055}<3/2$ and
$1/u\ge m_u\,2^{-62}(1536Q)^{-.055}$, we obtain
$$
          \sum_t 1/t>2^{-C}3^{4460}Q^{-.055}2^{-62}/18.
$$

For the [timed input](inputs.md), $105373<\log t<C+3815$. Counting the last odd
departure from five gives $r\le4630+6001+8H/3<39700$ odd departures
to one. Thus $70500+.416r<87016<.861\log t$. The ordinary count is
at most $\log t+3r$ by tracking log size at each step.

For $\log N\ge C+3815+399922=507494$, apply the [timed pack and count](inputs.md)
under the [six receiver hypotheses](receivers.md). The disjoint sum is
$A(N)\ge N2^{-266}\sum_t1/t$. Using $1.58496<\log3<1.585$ and
$\log18<4.17$ gives exponent cost strictly below
$$
 103757-1.58496\cdot4460+.055\cdot1.585\cdot6860+
       62+4.17+266=97618.2689 .
$$
For smaller $N$ the [direct count](band.md) supplies
exponent 65536 through $\log N=769037$. The
[limiting estimate](limit.md) with the [late forecast](inputs.md) instead
gives $\rho\ge2^{-72}\sum_t1/t$, saving 194 bits. Thus the limiting
cost is strictly below $97424.2689<97425$ and the timed cost is
strictly below $97619$.
