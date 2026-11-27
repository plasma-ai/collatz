---
name: theory/g2_divergence/L4310_nested_coset_stabilization/_proof
title: Divisor stabilization and the complete coset tail limit
desc: |
  A proof using odd genuine generators, residue transport, a fixed content modulus and a uniform height error estimate.
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# Divisor stabilization and the complete coset tail limit

This is the complete author argument for
[[theory/g2_divergence/L4310_nested_coset_stabilization/_index|L4310]].
Use the full prefix convention $2^tz_t=3^{O_t}z_0+E_t$ and the
relation lattices of
[[theory/g2_divergence/L4308_singleton_relation_coset/_index|L4308]].
All values belong to the same ordinary positive integer history.

## Odd generators and stabilization

For three values $u,v,w$, the primitive balanced relation is proportional
to $(v-w,w-u,u-v)$, divided by the gcd of its coordinates. Apply this
to the cuts $(\tau_0,t_1,t_n)$ and $(\tau_1,t_1,t_n)$. In each case
the two differences involving the first value have the same valuation,
strictly smaller than the third difference. The last coefficient of the
primitive relation is odd.

At the common scale $N_n=t_n$, every first-coordinate prefix coefficient
except the last is even, and the last is $3^{O_{N_n}}$, which is odd.
The multiplier of each displayed relation is therefore odd and nonzero.
Consequently both $d_n$ and $d_{{\rm del},n}$ exist and are odd.

Padding an old relation with a zero coefficient multiplies its full
initial polynomial by $2^{N_{n+1}-N_n}$. Thus

$$
d_{n+1}\mid 2^{N_{n+1}-N_n}d_n.
$$

Oddness implies $d_{n+1}\mid d_n$, and the same argument applies after
deletion. Each value-difference gcd also divides its predecessor when a
new cut is added. Four positive integer divisor chains eventually
stabilize. This bounds the number of strict decreases, not their times.

Write their stable values as $d,d_{\rm del},g,g_{\rm del}$. The first
split isolates $\tau_0$ at time $k$; after deleting it, the first split
isolates $\tau_1$ at time $k'$. In particular
$v_2(g)=k$ and $v_2(g_{\rm del})=k'$. L4308 gives

$$
q=\frac{g_{\rm del}d_{\rm del}}{gd},\qquad
v_2(q)=e=k'-k,\qquad
\frac{d_{\rm del}}d=\frac q{\gcd(q,r_n)}.
$$

The ratio on the right is odd, so $2^e\mid r_n$.
Pad a multiplier-$d$ relation from $B_n$ into $B_{n+1}$ and subtract
$2^{N_{n+1}-N_n}$ times a new multiplier-$d$ relation. The result is a
formal zero relation. Its singleton coordinate is divisible by $q$,
which proves

$$
r_n\equiv2^{N_{n+1}-N_n}r_{n+1}\pmod q.
\tag{1}
$$

## Exact equality of full image sets

At a fixed stabilized scale $N_*$ put $s=\tau_0+k$ and

$$
W_*=2^{N_*+k}(2P_s,2R_s-1),\qquad
P_s=3^{O_s}/2^s,\quad R_s=E_s/2^s.
$$

Then $w=W_*(z_0)=2^{N_*+k}(2z_s-1)>0$. With the fixed sign and
branch multiplier of L4308, $a=\beta3^od$ is odd and the coset is
$F_y=a(1,-z_0)+\epsilon yW_*$, $y\in r_*+q\mathbb Z$.
At a later stabilized scale $N_*+\Delta$, the branch form is
$2^\Delta W_*$ and $a$ is unchanged. Equation (1) proves

$$
\{a(1,-z_0)+\epsilon y_N2^\Delta W_*:y_N\in r_N+q\mathbb Z\}
=\{F_y:y\in r_*+q\mathbb Z,\ 2^{e+\Delta}\mid y\}.
\tag{2}
$$

For the forward inclusion take $y=2^\Delta y_N$. For the reverse,
$y/2^\Delta$ is divisible by $2^e$ and, by (1), has residue $r_N$
modulo the odd part of $q$. These coprime moduli give the full required
residue modulo $q$. This proves equality of realized image sets, not
merely containment in a catalog of possible forms. Their nonzero
primitive optima are therefore nonincreasing after stabilization.

## Every content class recurs in every tail

Every $F_y$ has odd first coefficient. Its full content $g_y$ is odd
and divides the fixed integer

$$
D_0=\operatorname{odd}(a w),
$$

because $\det(F_y,W_*)=a w$. For $y\ne0$, define
$m_y=\operatorname{odd}(|y|w/g_y)$ and let $m_*=\min m_y$ over
the allowed nonzero $y$. This is a nonempty set of positive odd integers.

Choose $h>0$ with $2^h\equiv1\pmod{\operatorname{lcm}(q_{\rm odd},D_0)}$.
Replacing $y$ by $2^hy$ preserves its allowed residue modulo $q$:
both residues vanish modulo $2^e$. It also preserves $g_y$, since
the two full coefficients are unchanged modulo $D_0$ and their gcd
divides $D_0$. The odd part of $y$ is unchanged. Thus $m_y$ is unchanged
while $v_2(y)$ increases by $h$. In particular the least cofactor occurs
arbitrarily far out in every tail in (2).

## Uniform height estimate

Put $H_y=\|F_y\|_1$, $U_y=|y|\|W_*\|_1$, and
$D=a(1+z_0)$. The triangle inequality gives

$$
|H_y-U_y|\le D,\qquad
\left|\frac{|y|w/H_y}{w/\|W_*\|_1}-1\right|
\le\frac D{U_y-D}\quad(U_y>D).
\tag{3}
$$

The primitive precision-to-height ratio is exactly
$|y|w/(m_yH_y)$. Nonzero members of the later image (2) have
$|y|\ge2^{e+\Delta}$, so (3) tends uniformly to zero there. Since
$m_y\ge m_*$, it gives the required upper limit; recurrence of the
least cofactor gives the lower limit. Therefore

$$
\lim_n\mathcal Q(B_n)=\frac{w}{\|W_*\|_1m_*}.
$$

No conclusion is taken about banks whose front cuts move, other initial
multiplier classes, or coupled failure times. The algebra alone gives
no distinction from the corresponding signed or quinary controls.
