---
name: theory/models_computation/pair_trace/L10718_periodic_pole_content/_proof
desc: "Complete source content for a single native periodic pole is exactly paid by backward carry agreement."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:50:00Z
---

# theory/models_computation/pair_trace/L10718_periodic_pole_content/_proof

***

The families are $(9,8,\{5,7\})$, $(243,128,\{251,287\})$, and
$(2187,2048,\{2363,2491\})$. They have
$(p,d_3)=(2,0),(5,2),(7,0)$ respectively.
For periodic word $d_0,\ldots,d_{b-1}$, its pole is

$$
\gamma=\frac{\sum_{j<b}Q^jP^{b-1-j}d_j}{P^b-Q^b}=s/t.
$$

The reduced denominator $t$ is coprime to $3Q$. Put
$A=tP^h$, $B=tB_h+Q^hs$. Since $\gcd(t,B)=1$,

$$
\gcd(A,B)=\gcd(P^h,B)=\gcd(P^h,tx_h+s).
$$

Rotate the pole backwards, with $\gamma_j$ denoting its phase at index $j$.
The recurrence gives

$$
Q(x_j+\gamma_j)=P(x_{j-1}+\gamma_{j-1})
                         +(C_{j-1}-d_{j-1}).
$$

All rotated denominators are coprime to three. At a matching carry the
3-adic valuation therefore increases by $p$. At the first mismatch the
last difference has valuation $d_3<p$, while the other term has valuation
at least $p$. They cannot cancel. After $k$ backward matches the valuation
is $pk+d_3$. If all $h$ carries match, it is at least $ph$, which is the
cap in the gcd. This proves the formula, including $h=0$.

The proof controls neither denominators nor source content after mixing
different poles. Exact positive mixtures with larger content are retained
in the linked research evidence.
