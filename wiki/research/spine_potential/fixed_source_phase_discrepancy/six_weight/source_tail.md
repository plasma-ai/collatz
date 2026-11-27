---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_tail
desc: "A uniform ordinary-source tail bound proves the first-bit class and reduces larger windows to a cubic source head with exact finite cut certificates."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T06:52:04Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_tail

This is the proof of
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|L7787]]
and a conditional repair of
[[theory/models_computation/pair_trace/L7789_six_weight_window/_index|S6]].
Use the notation of the [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/_index|complete argument]].
Let $\alpha=\log_3 6$. The integer inequality $6^5>3^8$ gives
$\alpha>8/5$.

## One-source bound and the infinite tail

For the window $(n,h,j)$, set $u=3^{o_n(m)-h}$. The normalized contribution
of source $m$ is exactly

$$
\frac{6^{o_n(m)}(R-x_n(m))_+}{R6^h}
=u^\alpha\left(1-\frac{u\theta_n(m)}j\right)_+.
$$

Since $\theta_n(m)\ge m$, this is bounded by
$c_\alpha(j/m)^\alpha$, where
$c_\alpha=\max_{0\le v\le1}v^\alpha(1-v)$.
For $\alpha>3/2$ this maximum is less than $3/16$: the maximum at
exponent $3/2$ occurs at $v=3/5$, and its square is
$108/3125<9/256$. Consequently, for every integer $M\ge1$,

$$
\sum_{m>M}\frac{6^{o_n(m)}(R-x_n(m))_+}{R6^h}
<\frac5{16}j^\alpha M^{1-\alpha}. \tag{TAIL}
$$

Indeed the decreasing integral comparison gives
$\sum_{m>M}m^{-\alpha}\le M^{1-\alpha}/(\alpha-1)$,
and $(3/16)/(\alpha-1)<5/16$.
This estimate is uniform in the horizon. No distribution or typicality
statement has entered: each term belongs to an ordinary positive integer.

For $j=1$, sum from $m=1$ instead. Then

$$
\frac{K_n(R)}{R6^h}
\le c_\alpha\sum_{m\ge1}m^{-\alpha}
\le c_\alpha\left(1+\frac1{\alpha-1}\right)<\frac12.
$$

Thus every first-bit window is proved, at all horizons, without induction.
This conclusion is narrower than S6.

## Cubic head

Taking $M=j^3$ in TAIL gives

$$
\text{tail}<\frac5{16}j^{3-2\alpha}
\le\frac5{16}j^{-1/5}. \tag{CT}
$$

The head is the original finite set $1\le m\le j^3$. For a child horizon
$N=n+1$ and $n\ge10$, it lies in $[1,2^n]$: for $n\ge2$,
$(3/2)^{n+1}<2^n$ implies $j\le n$, while $2^n\ge n^3$ for $n\ge10$.
The last inequality follows from $2^{10}>10^3$ and
$2>((n+1)/n)^3$ for $n\ge10$.

Use the [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/ordered_matching|height-compatible matching]]
with only the source slots $m\le j^3$. Retain the actual fixed-family
sources in this head. For a candidate current phase $(r,3^o,o)$, its
benefit is now only its first endpoint,

$$
a_w^0=6^{o+\epsilon(r)}(R-T(r))_+,
$$

rather than the sum over every positive lift. The actual source $m$ in
this head is its least positive $n$-step representative, so the change
is exact for the literal head. Let $H_n^{\rm head}(R)$ be the maximum
compatible matching benefit plus the fixed contribution.
Conditionally on S6 at depth $n$, literal inclusion gives

$$
\frac{K_{n+1}(R)}{R6^h}
<\frac{H_n^{\rm head}(R)}{R6^h}+\frac5{16}j^{-1/5}.
$$

The sufficient all-depth head estimate is

$$
\frac{H_n^{\rm head}(R)}{R6^h}+\frac5{16}j^{-1/5}<\frac12.
\tag{HEAD}
$$

HEAD is **open** in general. The first-bit theorem supplies $j=1$. Small parent
depths below ten have complete finite S6 checks.
The [[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|certified sector theorem]]
pays HEAD at every horizon for $j\le32$ through its explicit upper price,
and pays the actual S6 windows for $j\le64$. Thus the sufficient
induction now needs HEAD only for $j\ge65$. A growing-$j$ tail estimate
alone does not prove that statement.

## Exact finite upper certificates

For a rational radius $R=A/D$, multiply each head benefit by $D$ to get
an integer. Round every positive integer benefit up to a power of two.
At every resulting benefit level, a threshold vector in the matching
rank formula gives an upper bound on the rank; optimality is unnecessary.
Integrating these finitely many upper bounds proves an upper bound on
the entire head matching value. In particular the checker need not trust
an optimizer, a stored success flag, or the discovery matching.

For the tail, choose a rational $p/1000\ge j^{-1/5}$ by the integer test
$jp^5\ge1000^5$ and use $5p/16000$. The retained upper certificates are:

| Parent $n$ | Child $h$ | $j$ | Head size | Certified head plus tail upper bound |
| --- | --- | --- | --- | --- |
| 16 | 17 | 10 | 1000 | $4227147696678645733/17788993812977673600$ |
| 18 | 18 | 10 | 1000 | $126534374563746221351/480302832950397187200$ |
| 18 | 19 | 12 | 1728 | $2784081326589749301803/12968176489660724054400$ |

Every number is less than $0.264<1/2$.
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|checker]]
reconstructs the candidate cells and ordinary-source slots, checks every
literal assignment and multiplicity, evaluates the stored threshold cuts,
and independently pays the infinite tail by TAIL. These are finite
instances of HEAD, not a uniform theorem.
