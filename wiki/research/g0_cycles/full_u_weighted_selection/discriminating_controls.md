---
name: research/g0_cycles/full_u_weighted_selection/discriminating_controls
desc: "Two compressed full-U sources reach large minimum and small occupancy, yet exact long-context cuts repair every minimum root."
tags: []
sources: []
created: 2026-10-29T02:45:00Z
updated: 2026-10-29T02:45:00Z
---

# research/g0_cycles/full_u_weighted_selection/discriminating_controls

***

Use the literal A/B data of [the circuit account](circuits.md). Write
$\lambda=p/r<1$, $b=P/R>1$, $f=q/(r-p)$, $c_B=Q/(P-R)$,
$G=2^{17}3^{31}$, $s=\min S$ and $O=\sum s/S$ over boundaries.
The [evidence](evidence/circuit_controls/_index.md) retains two exact
compressed words. Its rational logarithm enclosures certify every count
and comparison below; no enormous word or full closed numerator is expanded.
These are two individual witnesses, not an asserted infinite family.

The general [occupancy bound](occupancy.md) requires, on an ordinary
primitive source, for every integer $L\ge0$,

$$
O\le2^L\left(1+\frac{sH_{J-1}}{G3^{27L}}\right).       \tag{1}
$$

The examples meet (1) even with $sH_{J-1}>G$. They nevertheless fail the
actual word-context divisors. Their ordinary unit S is absent; they do
not refute the complete mixed/context supplier.

## Calibration without extrapolating finite samples

For
[[theory/g0_cycles/L11058_bounded_occupancy_many_valleys/_index|the bounded-occupancy many-valley family]],
let $c_{\mathrm{pair}}$ be the magnitude of the negative fixed point of
AB, and keep its notation for the terminal A run. Its closed expression
gives the uniform bound

$$
s\le\frac{f+\lambda^2c_{\mathrm{pair}}}{1-\lambda^2}<2735.
$$

The numerical occupancy bound $563/20$ applies only to three tested
members and is not used as a uniform estimate. A sufficiently immense
J could still make $sH_{J-1}>G$, but s remains small and its near-minimum
ordinary spacing already fails. The positive near cell $(15601,24727)$
likewise retains its [explicit context repair](local_contexts.md).
Neither calibration supplies a large-minimum ordinary candidate.

## One valley at a large positive near cell

Choose the retained upper convergent $p'/q'$ of $\log_2 3$ and set

$$
t=16q',\quad a=16p',\quad J=p'-q',\quad
m=43q'-27p',\quad n=28p'-44q'.
$$

The exact first witness has

$$
\begin{aligned}
t&=383206370834106484110286604829887528909399939926833642082512,\\
a&=607367727809504141421119803552344912281791963545557088611456.
\end{aligned}
$$

It satisfies $2^{-210}<\delta:=a-t\log_2 3<2^{-184}$,
$J>2^{187}$, $m,n>0$, odd J and $\gcd(J,m)=1$.
The word is $B^mA^n$. Odd J pays the full U seam. In the literal template
H attains 12 exactly once per block; the spacings between these markers
are 27 or 28 and distinguish A from B. A physical-word repetition would
repeat H and these spacings, so its repetition count divides both 2J
and 2m. Coprime counts leave only a repetition count of two, but period
t would give h identically zero. Thus the physical word is primitive.

With $\Lambda=\lambda^nb^m=2^{-\delta}$, the minimum before the B run is

$$
s=\frac{c_B\Lambda+f-(c_B+f)\lambda^n}{1-\Lambda}.     \tag{2}
$$

The exact constants give $\lambda^n<1/8$ and numerator between 100 and
512. Since $\delta/2<1-2^{-\delta}<\delta$ on the stated tiny interval,
$2^{190}<s<2^{220}$. Geometric sums forward along B and backward
along A give

$$
O<\frac b{b-1}+\frac{1001}{1000}\frac{\lambda}{1-\lambda}<11.
$$

Here $H_{J-1}>128$ and $G<2^{67}$, so $sH_{J-1}/G>2^{130}$.
For $L\le3$, substitution of this lower bound makes the right side of
(1) greater than 11; for $L\ge4$ it is at least 16. Thus every retained
harmonic inequality holds.

Boundaries 0 and 1 share $m-1$ forward B symbols. On an ordinary source,

$$
d=G2^{44(m-1)}\mid S_1-S_0.
$$

But this rational source has $0<S_1-S_0<s<2^{220}<d$. This proves that
its full S numerator is nonzero modulo D; it is not a numerical evaluation
of an astronomically large numerator.

For every surviving physical minimum root, take the scalar bound
$B_*=2^{420}$. The exact inequality
$t/(3B_*)<\delta\log2$ implies
$(3B_*+1)^{2t}<2^{2a}B_*^{2t}$. The
[positive-affine mass lemma](local_contexts.md) then gives a common
multiplier $K_*=\max(1,B_*/m_*)<2^{237}$ because
$m_*>(s-15)/64>2^{183}$. Since $S_0+S_1<2^{222}$ and $d>2^{800}$,
the all-root paired majorant is

$$
K_*\frac{S_0+S_1}{d}<2^{-341}.                        \tag{3}
$$

## Many short runs satisfy the real residual bounds

The second retained convergent gives
$2^{-660}<\delta<2^{-600}$ and $J>2^{595}$, with the same definitions
of t, a and m. Put

$$
d_0=J\bmod3,\qquad k=m-(J-d_0)/3,\qquad
l=2(J-d_0)/3-m,\qquad C=BBA,\quad E=BAA.
$$

The complete compressed word is $C^kE^lA^{d_0}$, with $k,l>128$,
odd J and $\gcd(J,m)=1$. Every B-run has length at most two and every
A-run at most four. The exact counts are in the symbolic_short_runs
certificate; they uniquely specify the word.

C has slope $\lambda_C>1$ and negative fixed point $-c_C$.
E has slope $0<\lambda_E<1$ and positive fixed point $f_E$.
Set $w=\lambda^{d_0}$. Direct closure at the minimum before C gives

$$
s(1-\Lambda)=\Lambda c_C+wf_E+(1-w)f
-w\lambda_E^l(c_C+f_E).                              \tag{4}
$$

The exact certificate has $\lambda_E^{128}<1/8$ and bounds the numerator
between 100 and $2^{15}$. Consequently $2^{606}<s<2^{676}$.
Forward C, backward E and the at-most-two A tail give

$$
O\le\frac3{1-1/\lambda_C}
+\frac{3(1001/1000)}{1-\lambda_E}+2<256.
$$

Thus $sH_{J-1}/G>2^{539}$ and every inequality (1) holds:
check $L\le7$ exactly, then use $2^L\ge256$.
The V minimum exceeds $2^{581}$. Each run residual from
[the circuit equations](circuits.md) obeys

$$
y_i=V_i/2^{44\beta_i}>1,\qquad
\nu_i=(cV_i-\kappa)/3^{27\alpha_i}>1
$$

because $\beta_i\le2$ and $\alpha_i\le4$. These are real inequalities;
the residuals remain rational, not ordinary integers. The exact circuit
and valley-peak identities also hold. Thus those real conditions alone
cannot produce an ordinary exclusion.

Actual contexts still repair the source. Boundaries 0 and 3 share $k-1$
full C blocks, giving divisor $d=G2^{131(k-1)}$. Their nonzero difference
is below s. The scalar certificate $B_*=2^{1400}$, physical minimum
$m_*>2^{599}$, $S_0+S_3<2^{678}$ and $d>2^{2000}$ give

$$
K_*\frac{S_0+S_3}{d}<2^{-521}
$$

at every surviving root. In particular ordinary S is absent.

The repair from one long B-run to many short runs passes the previously
failing real run bounds, but its repeated macros create longer contexts.
No conclusion sorts an arbitrary admitted source into this order or gives
it bounded word complexity. The unknown input remains a selector using
complete ordinary admission on arbitrary actual orders, or a legal target
constructed from those same equations. The explicit target of
[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|L11059 closes least-source descent on the whole literal alphabet]],
while this all-root selection question and arbitrary-source coverage
remain separate.
