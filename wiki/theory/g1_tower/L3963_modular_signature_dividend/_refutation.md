---
name: theory/g1_tower/L3963_modular_signature_dividend/_refutation
desc: "Repeated full residue signatures need not survive as maximum primitive content."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:40:00Z
---

# theory/g1_tower/L3963_modular_signature_dividend/_refutation

***

Take $d_n=4+n(n+1)/2$, $m=2$, $N=6$, and boundaries $s=3,t=39$.
Then $S_1=5,S_2=12,S_3=22$ and
$S_{37}=9287,S_{38}=10032,S_{39}=10816$. Both signatures
$(S_s,S_{s-1},S_{s-2})$ equal $(4,0,5)$ modulo six.
The selected modulus is $Q_6=3^6-2^6=665$.

Put $C=(c_0,c_1,c_2)$, where
$c_i=\sum_{k=3}^{38}a_{k-i}$, and let $U=(1,1,1)$ and
$V_i=-\sum_{k=0}^{2-i}a_k$. Column differences give

$$
D_1=c_1-c_0=a_2-a_{38},\qquad
D_2=c_2-c_1=a_1-a_{37}.
$$

The mixed minors with $U$ generate $(D_1,D_2)$. A minor with $V$
is $c_0a_2+D_1\sum_{k=0}^2a_k$. Since $a_2$ is a unit in
$R=\mathbb Z[1/6]$, the full mixed ideal is
$(c_0,D_1,D_2)=(c_0,c_1,c_2)$. Thus $\Gamma=\delta$.

The boundary determinant uses $(a_2,a_1)$ and $(a_{38},a_{37})$.
Their successive depth difference is $d_{38}-d_2=738$, so
its prime-to-six part is $D_0=3^{738}-2^{738}$. Exact integer gcd
arithmetic gives $\delta=133$. A short specification of that finite
calculation is

$$
\gcd_{(6)}(W_0,W_1,W_2)=133,\qquad
W_i=\sum_{k=3}^{38}2^{k-i+S_{k-i}}3^{S_{38}-S_{k-i}},
$$

where $\gcd_{(6)}$ removes all factors two and three. The executable
evidence recomputes these sums through rational row clearing, their gcd,
all mixed minors, and an independent saturated-kernel Smith form. It
also checks $C\equiv(4,4,4)\pmod5$ and
$C\equiv(0,0,0)\pmod7,\pmod{19}$.

L3960 therefore gives

$$
s_1=1,\qquad s_2=\frac{3^{738}-2^{738}}{133},\qquad
\gcd(s_2,665)=5.
$$

The maximum content is not divisible by $665$. The original depth-four
pullback preserves this conclusion away from six. This is a coherent
formal word, not an asserted positive integer orbit. Its role here is
solely to refute the stated algebraic dividend.
