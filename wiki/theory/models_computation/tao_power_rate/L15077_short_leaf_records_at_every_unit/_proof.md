---
name: theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_proof
desc: |
  Pull back the leaf test. Recenter the products at
  the observed proportion and compare two nearby layers.
tags: []
sources: []
created: 2026-12-25T01:52:17Z
updated: 2026-12-25T01:52:17Z
---

# theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_proof

***

For [[theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_index|L15077]]
## Test at the cut

By [[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075]]
the unpruned mass at a specified count after $m=H-\ell$
inverse moves puts proportion $3^{-d}$ on a given residue
modulo $3^d$, with an additive error $O(3^{-d}4^d E(m))$
in mass. For a prescribed final word in inverse order
with $r$ ones and desired residue $u$, take $d=b+r$.
Solving the affine formula for the state at the cut
specifies exactly one such residue. Integrality along
the prescribed continuation follows by reduction.
Use $i=j-r$. Multiplying by $q^\ell$ gives the mass
in the normalization of L15052 as
$$
   p^r q^{\ell-r}\nu_b(u)
      \left(b_{m,i}(p)D^0_{m,i}
                  +O(4^{b+r}E(m))\right)
$$
where $D^0$ denotes full densities. Pruning costs the
factor $3/2$, absorbed in $\nu_b$. With $b=0$ for
pruning sum over the two unit residues at precision one.

Summing on $H+aj=K$ leaves the full $Z_{K-\ell-ar}$
inside parentheses with error $O(E(K))$ since $m\ge K/2-\ell$.
This uses small enough $\eta$. Divide by $Z_K$ in the
chosen tree. The uniform positive limits in L15076 give
the relative estimate.

## Conditioning on one count

Use twice the stated central window for this calculation.
Stirling gives $b_{H,j}(p)\gg H^{-1/2}\exp(-C\eta^2\ln^2(H+2))$.
After division by this mass the pruning error and the
terms at length $n>H^{1/4}$ in the binomial convolution of
L15052 still cost $O(E(H))$ by the exponential bound on
increments in L15076, taking $\eta$ small enough.

For $n\le H^{1/4}$ use the centered products $M_d$ from
the proof of L15052. Expanding each factor about $x$
gives
$$
  M_d(p)=\sum_{h=0}^d\binom dh(x-p)^{d-h}M_h(x),
  \qquad |M_d(p)|\le(|x-p|+3\sqrt{n/H})^d\quad(d\le n).
$$
The terms of order $d\ge5$ in the word probability ratio
thus cost $O(n^5(|x-p|+3\sqrt{n/H})^5)$ by the derivative
bound there and a geometric sum. After summing with the
increments of L15076 this is $O(H^{-5/2}\ln^5(H+2))$.
For orders below five the tails of the derivative series
at $n>H^{1/4}$ also cost $O(E(H))$. The polynomial left
after recentering gives
$$
 D_{H,j}=\sum_{h=0}^4 M_h(x) P_y^{(h)}(x)/h!+O(H^{-2})
 =P_y(x)-\frac{x(1-x)}{2(H-1)}P_y''(x)+O(H^{-2})
$$
by the recurrence for the centered products. In particular
$D_{H,j}$ is bounded below uniformly in the unit root.

Now restrict to the stated window so that $(m,i)$ also
lies within the doubled window. Divide the mass at the
cut by $b_{H,j}D_{H,j}$ and then by
$Q(w,u)=p^r q^{\ell-r}\nu_b(u)b_{m,i}/b_{H,j}$.
Choose $\eta$ small enough to absorb $4^{b+r}/b_{m,i}$
into the error. If $V=r-\ell x$ then $i/m=x-V/m$.
The ratio is
$$
  \frac{D^0_{m,i}}{D_{H,j}}+O(E(H))
    =1-\frac{P_y'(x)}{P_y(x)}\frac{V}{m}
                      +O((1+\ell+V^2)/H^2).
$$
The second derivative correction changes by
$O((\ell+|V|)/H^2)$ by bounded derivatives of the polynomial.
Take half the mean absolute deviation of the ratio from
one and use $\mathbb E_Q V^2\le\ell$.

For a single parity without a trit,
$\mathbb E_Q|V|=2x(1-x)$, giving the stated coefficient.
Write $h(y)=pqF_1(y)/F_0(y)$. The forced inverse doubling
at one identifies the shortcut count there with the count
at two at the preceding depth. Thus $h(2)-h(1)=p$ by
the mean formula. The coefficient is at least $1/8$
at one of these roots.
