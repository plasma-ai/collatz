---
name: theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_proof
desc: "Proof of L7792 with the exact quantifiers and source qualifications retained."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_proof

Write $t=N-2$, $y=T^t(m)$, $p=o_t(m)$ and
$\lambda_t=3^p/2^t$. The head reduction has $j^3\le2^{N-1}$ for $N\ge11$.
For completeness, $\log_2(3/2)<3/5$ gives $j\le\lceil3N/5\rceil$.
For $11\le N\le14$ the four bounds are checked directly. For $N\ge15$,
$(3N/5+1)^3\le2^{N-1}$ starts at $N=15$ and persists since
$((N+1+5/3)/(N+5/3))^3<2$.
Thus every head source is a first positive source representative at
time $N-1$.

For a parity word at that time its first positive endpoint lies in
$1,\ldots,3^{o_{N-1}}$. This follows directly from the positive phase
recurrence: if $1\le r\le q$ with odd $q$, then
$(r+q\mathbf1_{r\ {\rm odd}})/2$ lies in $[1,q]$, and
$(3(r+q\mathbf1_{r\ {\rm even}})+1)/2$ lies in $[1,3q]$.
The recurrence also gives first source labels by adding either zero or
$2^k$ at step $k$; these labels permute $1,\ldots,2^{N-1}$.

Take the actual next parity $a$ at time $t$, and the actual parity $\eta$
at time $N-1$. The actual intermediate endpoint is
$$
r_{\rm act}=(3^a y+a)/2.
$$
It has the required positive representative range. Once an odd step
has occurred, the endpoint is nonzero modulo three: the odd branch
produces residue two, and halving preserves being nonzero. Hence it is
eligible for the price definition. The least eligible $r$ of its parity
is no larger than $r_{\rm act}$, and its child benefit is no smaller.
The actual two-step contribution is therefore at most $P_m(R)$.

For the matching construction, a job of height $p+a$ can be assigned
to this source slot only if its first realizer is at least the
preceding realizer, plus $2^t/3^{p+1}$ when $a=1$.
Multiplying this condition by $3^{p+a}/2^{N-1}$ gives exactly
$$
r\ge(3^a y+a)/2.
$$
Thus every job assigned to this slot is bounded by $P_m(R)$ in its
own parity class. Each slot is used at most once, so summing bounds the
matching optimum, including the fixed actual jobs. This consumes
[[theory/models_computation/pair_trace/L7788_height_compatible_matching/_index|the source-slot incidence conditions]];
it does not require the matching to be found computationally.
The original inclusion of literal words in the filtered matching keeps
its parent-window qualification. The independent literal domination
proved above has no such qualification.

For each virtual choice, let
$x'=(3^\eta r+\eta)/2$ and
$\lambda'=3^{p+a+\eta}/2^N$. Then
$$
\frac{x'}{\lambda'}
 \ge\frac{y}{\lambda_t}=\theta_t(m)\ge m.
$$
Both positive carries and upward rounding have the indicated sign.
Writing $u=3^{p+a+\eta-h}$ therefore bounds its normalized value by
$c_\alpha(j/m)^\alpha$, exactly as in
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|the source maximum]].
The maximum over the four choices has the same bound.
For $j=1$, the head contains only $m=1$, and
$\mathcal U_{N,h}(1)+5/16\le c_\alpha+5/16<1/2$.

All endpoints, heights and slots in this argument come from the same
ordinary positive source at the preceding horizon. The alternatives are
an explicit upper relaxation, not independent CRT realizers substituted
for that source. The theorem supplies no uniform payment at larger $j$.
