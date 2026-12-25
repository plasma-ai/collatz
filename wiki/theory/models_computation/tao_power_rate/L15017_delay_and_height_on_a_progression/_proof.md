---
name: theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_proof
desc: |
  Remove the prescribed binary prefix. Use a positive interval
  of delays on the new scale to reproduce a given time and
  height many times.
tags: []
sources: []
created: 2026-12-24T12:19:54Z
updated: 2026-12-24T12:19:54Z
---

# theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_proof

***

For [[theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_index|L15017]]
## Target

When $3\nmid y$ take $w=y$. Otherwise write $y=2^k u$ with
$u$ odd and set $w=2^k(3u+1)$. Since $u\ge3$, both paths first
run for $k+1$ steps without an earlier visit to $1$ and agree
from then on. The early sites from $y$ are at most $y$. Thus

$$
 3\nmid w,\qquad y\le w\le4y,\qquad
 t(w)=t(y),\qquad S(w)\ge S(y).
$$

## Removing the prefix

If two starts differ by $2^j h$, then through step $r\le j$
their values differ by $2^{j-r}3^{i_r}h$, where $i_r$ counts
odd departures up to but excluding time $r$. This follows
inductively because the difference is even for $r<j$. In
particular all starts in $P_N$ share the same first $j$ parities.
On this class $T^j x=3^i x/2^j+U$ with $0\le U\le(3/2)^i-1$,
since deleting halvings cannot decrease the offset.

It follows that $T^j$ maps $P_N$ bijectively onto the members
of one class modulo $Q=3^iq$ in $(QN+U,2QN+U]$. The interval
contains $(3QN/2,2QN]$ for $N\ge2$ since $U\le Q$.
Take $\theta=\log_2 3$, $R=2QN/w$, $L_0=\log_2 R$. Then
$Q\le m^\theta\le N^{B\theta}$, so

$$
 R/Q\ge N^{1-d}/2,\qquad R\le2N^{1+B\theta}.
$$

Thus $Q\le R^{1-\epsilon}$ for some fixed $\epsilon>0$
and all sufficiently large $N$.

## A window above the center

Apply [[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
to the new class and $w$, with upper endpoint $2QN$, lower
fraction $3/4$ and three adjoined to the prime set. The
modulus is odd, so the prefix length in that result is zero
and the balance condition holds with $K=0$. Choose fixed
$u_2>u_1>A\sqrt{\ln 2/(1-d)}$. At least a constant times
$2N/w$ starts in the image first reach $w$ at times $h$ with

$$
 h>L_0/(1-\theta/2)+u_1\sqrt{L_0}
  =\mu\ln R+u_1\sqrt{L_0}
  \ge\mu\ln(QN/y)+A\sqrt{\ln N}.
$$

Indeed $\ln R\ge(1-d)\ln N-\ln 2$ and $R\ge QN/(2y)$,
so the strict margin in $u_1$ absorbs the constant loss.
The path to $w$ stays above $w$ before the visit. The prefix
cannot contain $1$ since it ends above two. Thus each preimage
$x$ has $t(x)=j+h+t(w)$ and $S(x)\ge S(w)$. This proves (i).

## Absorbing the exceptions

For the time test fix $\delta<d<1$ and $A>L\sqrt\delta$.
For the height test take any $A>0$ with the same range of $d$.
If the exceptional count is at most $K' N^{1-\delta}$, fix
$D>K'/\kappa$ and take $N=\lceil(Dy)^{1/\delta}\rceil$.
For all large $y$, we have $y\le N^d$ and
$\kappa N/y>K'N^{1-\delta}$. Thus at least one of the counted
starts satisfies the assumed bound. This gives respectively

$$
 t(y)\le\mu\ln y+C\ln N-A\sqrt{\ln N},\qquad S(y)\le N^C.
$$

Use $\ln N=(\ln y)/\delta+O(1)$. For each remaining $y$, taking
arbitrarily large $N$ proves finiteness. When the time test
counts only visitors, apply the argument to each visitor $y$.
The converses use $x\le2N^{1+B}$ for every $x\in P_N$.
