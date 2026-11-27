---
name: theory/g2_divergence/L11330_full_depth_shadow_excursions/_proof
desc: "An explicit common parity word, exact primitive price, and an unconditional tail bound certify the shadow excursion family."
tags: []
sources: []
created: 2026-10-29T04:22:11Z
updated: 2026-10-29T04:22:11Z
---

# theory/g2_divergence/L11330_full_depth_shadow_excursions/_proof

We prove [[theory/g2_divergence/L11330_full_depth_shadow_excursions/_index|the stated ordinary family]].
Let $m\geq1$, $h=5m$ and
$u=5(9^m)^{-1}\pmod {4^m}$, chosen in $1,\ldots,4^m-1$.
This is an odd residue. Put $b=8^mu-5>0$ and
$n=8^m(u+4^m)-5=b+2^h$.

An integer of the form $8v-5$ has shortcut letters $110$, and the
three-step map is $(9x+5)/8$. Induction gives

$$T^{3j}(b)=9^j8^{m-j}u-5,\qquad
T^{3j}(n)=9^j8^{m-j}(u+4^m)-5$$

for $0\leq j\leq m$. The congruence defining $u$ then supplies at
least $2m$ even steps for both integers. Thus their entire first $h$
letters are $(110)^m0^{2m}$.

Both starting depths $v_2(x+1)$ are 2. At the successive phases of each
$110$ block the depths are $2,1,0$; during the following even part the
depth is zero. Therefore every displayed proper prefix satisfies
$3d(T^t(x))-2t\leq6$.

The remaining infinite tail is also paid. For every positive integer $x$,

$$T^j(x)+1\leq(3/2)^j(x+1),$$

so $3d(T^j(x))-2j\leq3\log_2(x+1)+j\log_2(27/32)$ and
$D(x)\leq3\log_2(x+1)$. At time $h$ both terminal values plus one
are at most $3\cdot9^m$. Their cubes are consequently at most
$27\cdot729^m<64\cdot1024^m=2^{2h+6}$. This bounds the entire
unobserved future contribution by 6. The initial depth attains 6, so both
full depths equal 6 without using any convergence assumption.

Since $n-b=2^h$, the original ray $(1,-b)$ has

$$Q=\frac{2^h}{b+1}>1,$$

because $b+1=8^mu-4<32^m$. Along the shared word, with $s_t$ odd
letters,

$$T^t(n)-T^t(b)=3^{s_t}2^{h-t}.$$

The complete local representative of the same original ray is therefore
$(1,-T^t(b))$, already primitive. All shadow states are positive, so its
price is $T^t(b)$. At time $3m$,

$$\frac{T^{3m}(b)}b=\frac{9^mu-5}{8^mu-5}>(9/8)^m.$$

At the endpoint $T^h(b)=(9^mu-5)/4^m<b$. To check the latter and the
corresponding inequality for $n$, it suffices to note
$32^m-9^m>5(4^m-1)$ for $m\geq1$. For example, after division by
$4^m$, $8^m-(9/4)^m\geq8^m-(8^m)(9/32)>5$, already at $m=1$.
The three-step map $(9x+5)/8$ increases a positive value, as do both odd
steps within it; thus the original source floor holds through time $3m$.
It fails by time $h$.

The entire displayed window precedes the entry cut
$\operatorname{bit\_length}(n)=h+1$, since $0<b<2^h$.
This is a family of changing ordinary sources. It does not preserve the
one-source term in a cofinal estimate, and it is not a counterexample to
post-entry literal renewal on a divergent H2 orbit. Its exact obstruction
is the attempted inference from bounded full depth and a small endpoint
price to a uniform bound on intermediate primitive price.
