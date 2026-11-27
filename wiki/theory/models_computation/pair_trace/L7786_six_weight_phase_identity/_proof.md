---
name: theory/models_computation/pair_trace/L7786_six_weight_phase_identity/_proof
desc: "Proof of L7786: An exact Bernoulli expansion retains the ordered phase and positive lift of every six-weight Collatz source fibre."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# theory/models_computation/pair_trace/L7786_six_weight_phase_identity/_proof

For the empty word the positive endpoints are $1,2,3,\ldots$.
Assume a word's endpoints are $r+q\ell$, $\ell\ge0$, with $q=3^o$ odd
and $1\le r\le q$. Its even endpoints occur first at
$r+q\mathbf1_{r\text{ odd}}$, then every $2q$; halving gives first
endpoint $(r+q\mathbf1_{r\text{ odd}})/2$ and step $q$.
Its odd endpoints occur first at $r+q\mathbf1_{r\text{ even}}$;
applying $(3x+1)/2$ gives first endpoint
$[3(r+q\mathbf1_{r\text{ even}})+1]/2$ and step $3q$.
Both new representatives lie in their respective positive fundamental
intervals. This inductively enumerates all ordinary positive sources,
with each source belonging to exactly one word.

For a single progression set $t=(R-r)/q\ge-1$ and $u=\{t\}$.
Direct finite summation, including $-1\le t\le0$, gives

$$
\sum_{\ell\ge0}(R-r-q\ell)_+
=\frac q2(t^2+t+u-u^2).
$$

Substitute $t=(R-r)/q$ and
$B_2(t)=u^2-u+1/6$. The result is

$$
\frac{R^2}{2q}+R\left(\frac12-\frac rq\right)
+\frac q2\left[B_2(r/q)-B_2((R-r)/q)\right].
$$

At $r=q,R=0$ this remains valid, so the positive zero lift is included.
Sum over the $2^n$ words with their weights $6^o$. The coefficient of
$R^2/2$ is $\sum_w6^o/3^o=\sum_w2^o=(1+2)^n=3^n$;
the remaining two terms are exactly $RA_n$ and $Q_n(R)$.
The original source sum is finite because $T^n(m)\ge m/2^n$.
No averaging or absolute-value estimate is used.
