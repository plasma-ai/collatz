---
name: theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_proof
desc: |
  Prescribe the terminal data and replace successive extra
  trits by uniform ones. Average the errors before passing
  to almost every root.
tags: []
sources: []
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_proof

***

For [[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_index|L15054]]
we use the notation of the statement.

## Retain the root

Use inverse order. Fix the last $\ell$ letters, with $r$ ones,
and a leaf residue $u$ of positive reference mass. For pruning
at $b=0$ work first at $b=1$ and then forget that digit.
Write $m=H-\ell$, $i=j-r$. Given a uniform first portion
of length $m$ with $i$ ones and offset $Y_i$, the legal root
is uniform on the cylinder

$$
        y\equiv Y_i+3^i2^{-m}V+3^j2^{-H}u
                           \pmod {3^{j+b}},
$$

where $V$ is the offset of the prescribed part. This follows
by composing the inverse affine maps. All admissible residues
have equal prior mass. Call the resulting root density
$D^{w,u}_{H,j}$ with $w$ the given word in forward order.

For $j/H$ in an interior compact interval below $p_*$, let
$D^0$ be the full count density. Uniformly in the prescribed
record and $\ell+b=O(H^{1-\delta})$,

$$
   \|D^{w,u}_{H,j}-D^0_{m,i}\|_1\ll_A H^{-A}
$$

for all $A>0$. Retain the time $s$ of the $i$th one.
Outside exponentially small mass it is at least
$(1-\eta)m$ for small fixed $\eta>0$. Given it, the $i$
gaps form a uniform composition of $s$. The added translation
fixes the first $i$ trits. Replace the other trits by uniform
independent digits, starting at the highest one. By L14506
the cost is bounded by a constant times

$$
  (\ell+b+1)((\ell+b+1)/H)^B
$$

for every $B$. This leaves only the full test on the first
portion.

## Condition on the odd count

The conditional mass at a root is
$Q_y(w,u)=Q(w,u)D^{w,u}_{H,j}(y)/D_{H,j}(y)$. Sum the errors
above with weights $Q(w,u)$ before passing to almost every
root. No factor for the number of records is needed. The
resulting integrated bounds remain summable after any fixed
power and summation over the polynomial list of $j,\ell,b$.
Use a countable exhaustion of the parameter intervals.
With $v=r-\ell x$ one has $i/m=x-v/m$. The expansion of
L15052 and Taylor's formula now give

$$
 D^0_{m,i}(y)-D_{H,j}(y)
           =-(v/m) f'_x(y)+O_y((v^2+\ell+1)/H^2).
$$

The first three derivatives are bounded on the compact
interval and $f_x(y)$ stays bounded below as $x\to p$.
Use $\mathbb E_Q v^2\le\ell$, the reverse triangle inequality
and $D_{H,j}=f_x+O_y(1/H)$ to get the formula.

## Sum over counts

The unnormalized mass of $(w,u)$ equals

$$
  p^r(1-p)^{\ell-r}\nu_b(u)
     \sum_{m+ai=K-\ell-ar}b_{m,i}(p)D^{w,u}_{m+\ell,i+r}.
$$

Replacing the densities by $D^0_{m,i}$ again costs every
inverse power after summing over records, almost everywhere.
Counts outside a compact neighborhood of $p$ have exponentially
small total binomial weight, and both densities integrate to
one. For the others use the first estimate and summability.
The replacement sum is the full $Z_{K-\ell-ar}$. Both this
and the original $Z_K$ agree with $f_p/(1+ap)$ to every
order by L15052. Division gives the product law since
$f_p>0$ almost everywhere on units. On logarithmic windows
every reference atom has at least inverse polynomial mass.
