---
name: theory/g2_divergence/L14340_ternary_precision_and_the_matching_past
desc: |
  Compare the ternary valuation of a return difference with the
  odd count in the matching past. For a fixed lag containing an
  odd step, large excess requires a fall into the matching past.
  At positive limiting growth
  the excess is sublinear even for a range of growing lags.
tags: []
sources: []
id: L14340
statement: |
  For positive shortcut T(2v)=v, T(2v+1)=3v+2 put x_h=T^h x_0,
  b_h=x_h mod 2 and J_h=sum_(0<=s<h) b_s. Take integers i>=0,
  p>=1 with x_0,...,x_i distinct and d=x_(i+p)-x_i nonzero.
  Put r=v_3(d), j=J_(i+p)-J_i, t the least h in [0,i] with
  b_s=b_(s+p) for h<=s<i, m=J_i-J_t and a the least h in [0,i]
  with J_i-J_h<=r. Set sigma=966/1000 and theta=log_2 3.
  Then m<=r, a<=t and min(r,J_i)-m=J_t-J_a<=t-a.
  For j>0 put q=abs(2^p-3^j). Uniformly for a<=h<=t,
  log_2(x_t/x_h)<=C(p+q^sigma) for an absolute C.
  For j>0 also sum_(h=a..t) x_t/x_h=O_p(1) and
  t-a+1=O_p((max_(a<=h<=t) x_h/x_t)^sigma).
  On one fixed positive escape, r<J_i eventually for p=O(log i).
  If log_2 x_n=gamma n+o(n) with gamma>0 then r=m+o(i)
  uniformly for 1<=p<=(1-epsilon)log_3(i)/sigma for each fixed
  0<epsilon<1. For fixed p and delta>0, at all sufficiently late
  dates with max(r,v_2(d))>=delta i, the limiting odd frequency
  (1+gamma)/theta equals j/p. At any irrational limiting odd
  frequency, even with zero growth rate, v_2(d)+r=o(i) for
  fixed p. Separately, if some fixed integer l>=1 satisfies
  3^(J_(h+l)-J_h)>2^l for every h>=0, then r-m=O_(p,l)(1)
  eventually at fixed p. Varying the origin allows arbitrarily
  large i with distinct states through i+19, lag 19, m=0
  and r of order i with r<J_i.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:39:26Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14340_ternary_precision_and_the_matching_past

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14340_ternary_precision_and_the_matching_past/_proof|_proof]]: Lift the periodic rational point backwards through the available
odd steps. Identify first entry at the matching suffix, then
count distinct signed sites to bound the multiplier before entry.

***

**The odd steps of a repeated past explain the ternary precision of
a return up to an error controlled by the fall into that past.**

## Statement

On positive integers use $T(2v)=v$, $T(2v+1)=3v+2$. Put
$x_h=T^h x_0$, $b_h=x_h\bmod 2$ and $J_h=\sum_{0\le s<h} b_s$.
Use binary logs unless a base is shown, and write
$\theta=\log 3$, $\sigma=966/1000$. Take integers $i\ge0$ and
$p\ge1$ with $x_0,\ldots,x_i$ pairwise distinct and
$$
 d=x_{i+p}-x_i\ne0,\qquad r=v_3(d),\qquad j=J_{i+p}-J_i .
$$
Choose the earliest $t\in[0,i]$ such that $b_h=b_{h+p}$ for
$t\le h<i$. This allows the empty match $t=i$. Let
$$
 m=J_i-J_t,\qquad a=\min\{0\le h\le i\mid J_i-J_h\le r\}.
$$
Then $m\le r$, $a\le t$ and
$$
 0\le \min(r,J_i)-m=J_t-J_a\le t-a.                         \tag{1}
$$
If $j>0$, put $q=|2^p-3^j|$. For an absolute constant $C_0$,
$$
 \log(x_t/x_h)\le C_0(p+q^\sigma) \qquad(a\le h\le t).       \tag{2}
$$
Still assuming $j>0$, with constants depending only on $p$,
$$
 \sum_{h=a}^t \frac{x_t}{x_h}\ll_p 1,\qquad
 t-a+1\ll_p\left(\max_{a\le h\le t}\frac{x_h}{x_t}\right)^\sigma .
 \tag{3}
$$

Now fix one $x_0$ with $x_n\to\infty$. Eventually $r<J_i$
uniformly for $p\le C\log i$ for each fixed $C>0$.
If $\log x_n=\gamma n+o(n)$ with $\gamma>0$, then for every
fixed $0<\epsilon<1$,
$$
 r=m+o(i)\quad\text{uniformly for}\quad
 1\le p\le (1-\epsilon)\frac{\log_3 i}{\sigma}.              \tag{4}
$$
In this case, for each fixed $p$ and $\delta>0$, every sufficiently
late date with $\max(r,v_2(d))\ge\delta i$ satisfies
$$
 \lim_{n\to\infty}J_n/n=(1+\gamma)/\theta=j/p .             \tag{5}
$$
Whenever the limiting odd frequency exists and is irrational,
$v_2(d)+v_3(d)=o(i)$ for each fixed $p$, including at zero
limiting growth.

Alternatively, if for some fixed integer $\ell\ge1$ one has
$3^{J_{h+\ell}-J_h}>2^\ell$ for every $h\ge0$, then
$r-m=O_{p,\ell}(1)$ eventually at fixed $p$. This needs no
limiting frequency.

With varying $x_0$ there are arbitrarily large $i$ at lag $19$
with distinct states through $i+19$, $m=0$, $r<J_i$ and
$r\asymp i$.

## What it says

At fixed lag a large excess in (1) requires an earlier state
larger than $x_t$ by a factor at least a constant times
$(\min(r,J_i)-m)^{1/\sigma}$ when $j>0$. The fall ends at $t$,
which can be much earlier than $i$. In (4), a return with
$r\ge\delta i$ forces a preceding interval of length at least
$\delta i-o(i)$ on which the bits match their shifts by $p$.

## What it does not give

The bounds do not force any particular return difference or
rule out an escaping orbit. Formula (5) requires a fixed lag.
Large precision alone on changing starts need not give any
matching past.

## What was on file and what is new

[[theory/g0_cycles/L11688_seam_paid_window_separation/_index|L11688]]
gives divisibility from matching clocks on a cycle.
[[theory/g0_cycles/L11680_binary_phase_difference_valuations/_proof|L11680]]
gives equality for gaps one and two and explains why unequal
incoming gaps of the same parity may leave an extra factor of
three. [[theory/g2_divergence/L9438_past_block_valuation_identity/_index|L9438]]
computes the valuation for blocks $10$ and $110$ away from the
initial boundary. L9152 and L10718 also use restricted alphabets.
Here the bits are unrestricted. A signed rational orbit first
enters its cycle exactly at the start of the match. Controlling
the product before that entry uniformly in the denominator
allows the lag in (4) to grow.

**The search behind "new".** On 2026-12-23 the search of the
ledger, theory, research and library pages included “matching
past”, “common past”, “past block”, “backward match”, “ternary
precision”, “ternary valuation” and variants of “v3(x_(i+p)”.
The comparisons concern the corpus. No literature search or
priority assessment was made.

## Standing

Proved at tier 0, recorded by Plasma AI. Working arguments on
return differences gave the backward lift and the uniform
estimate for signed paths. Separate Astra readers independent
of the writers and the card author checked the entry date, the
exponent, the lag range and the varying-origin example. The
card author derived the full argument here, including the cap
in (1). No independent verification record is filed.

**Dependency roles.** The proof is elementary and self-contained.
The signed counting argument includes the positive reciprocal
estimate it needs, following the method of
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]].
The other claims above are comparisons.

## How to verify

In the [[theory/g2_divergence/L14340_ternary_precision_and_the_matching_past/_proof|proof]],
check the first mismatched predecessor even when the lag word
is a power. In the signed product check the two possible small
landings and which counting constant is independent of $q$.
For (4) use (2) before specializing the lag. The final section
gives the exact arithmetic for the finite examples.

## Roadmap

To obtain a restriction on irregular growth from (3) one would
need additional control of the falls ending at the matching
intervals.
