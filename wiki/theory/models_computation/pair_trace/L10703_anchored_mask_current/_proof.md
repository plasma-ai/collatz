---
name: theory/models_computation/pair_trace/L10703_anchored_mask_current/_proof
desc: "The complete moving-source current has an exact signed telescope and integer odd-count crossing directions."
tags: []
sources: []
created: 2026-10-28T20:15:39Z
updated: 2026-10-28T20:15:39Z
---

# theory/models_computation/pair_trace/L10703_anchored_mask_current/_proof

***

This is an author-recorded exact identity, with a counterexample to two
particular payments. No all-depth estimate is asserted.

Let $T$ be the positive shortcut map. For every ordinary positive integer $j$,
write $x_n(j)=T^n(j)$, let $o_n(j)$ count odd steps before time $n$, and set
$\lambda_n(j)=3^{o_n(j)}/2^n$, $\theta_n(j)=x_n(j)/\lambda_n(j)$,
$w_n(j)=\lambda_n(j)^{1/4}$. Put
$a=(3/2)^{1/4}$, $b=2^{-1/4}$, $\kappa=(a+b)/2$, and $d=(a-b)/2$.
The complete positive-source law of L10696 is

$$
A_n(z)=\sum_{j\ge1,\ j\equiv2\pmod3}
       w_n(j)\mathbf1_{\theta_n(j)\le z}.
$$

Every such sum is finite because $\theta_n(j)\ge j$. Fix one ordinary
positive anchor $m$ throughout, and put $z_n=\theta_n(m)$.
Let $E_n,O_n$ be the old weights in this mask with even and odd endpoint,
respectively, so $A_n(z_n)=E_n+O_n$. Define

$$
X_n=\sum_{\substack{j\equiv2\ (3),\ x_n(j)\text{ odd}\\
          \theta_n(j)\le z_n<\theta_{n+1}(j)}}w_n(j),\qquad
U_n=\sum_{\substack{j\equiv2\ (3)\\
          z_n<\theta_{n+1}(j)\le z_{n+1}}}w_{n+1}(j).
$$

All sources in these sums are positive. Centers are nondecreasing, unchanged
at an even step and increased by $1/(3\lambda_n)$ at an odd step.
The mass at the old cutoff after one step is therefore
$bE_n+aO_n-aX_n$. Moving the cutoff to $z_{n+1}$ adds $U_n$.
With $M_n=U_n-aX_n$, this proves

$$
A_{n+1}(z_{n+1})=\kappa A_n(z_n)+d(O_n-E_n)+M_n,                 \tag{1}
$$
$$
M_n=\sum_{j\ge1,\ j\equiv2\pmod3}w_{n+1}(j)
 \left(\mathbf1_{\theta_{n+1}(j)\le z_{n+1}}
             -\mathbf1_{\theta_n(j)\le z_n}\right).             \tag{2}
$$

When the canonical anchor takes an odd step, its atom occurs in both $X_n$
and $U_n$ and cancels. Neither term can be dropped. Let
$R_n=A_n(z_n)/z_n$ and $\eta_n=(z_{n+1}-z_n)/z_n$.
Then $\eta_n=0$ at an even anchor step and $1/(3x_n(m))$ at an odd step.
Dividing (1) gives

$$
R_{n+1}-\kappa R_n=S_n(m),\qquad
S_n(m)=\frac{d(O_n-E_n)+M_n-\kappa\eta_n A_n(z_n)}{z_{n+1}},    \tag{3}
$$
$$
R_H=\kappa^{H-n_0}R_{n_0}
       +\sum_{t=n_0}^{H-1}\kappa^{H-1-t}S_t(m).                \tag{4}
$$

## Arithmetic direction of crossings

For a companion and the anchor, let $x=x_n(j)$, $y=x_n(m)$ and
$\ell=o_n(j)-o_n(m)$. Old membership is $x\le3^\ell y$.
If both endpoints are even, the test does not change. If both are odd,
the new test is $3x+1\le3^\ell(3y+1)$; it relaxes for $\ell>0$,
tightens for $\ell<0$, and agrees for $\ell=0$.

For $x$ even and $y$ odd the new test is
$x\le3^\ell y+3^{\ell-1}$. If $\ell\le0$, multiplying by
$3^{-\ell}$ leaves an integer on the left bounded by $y+1/3$,
so there is no new member. For $x$ odd and $y$ even the new test is
$x\le3^\ell y-1/3$. If $\ell\ge0$, the only possible loss is
$x=3^\ell y$, which is impossible by parity. Consequently:

- Entry requires $\ell>0$ and an odd anchor endpoint.
- Exit requires $\ell<0$ and an odd companion endpoint.
- At $\ell=0$ membership is unchanged.

These statements use positive carry and ordinary integer endpoints. They
order the current without bounding its size; entering sectors have greater
odd count and hence greater weight at the same time.

## A complete canonical counterexample to local payment

At anchor $m=2$ and time $n=21$,
$z_n=2097152/59049$ and $z_{n+1}=8388608/177147$.
The old complete mask contains only source $2$, with odd count $10$.
Source $41$ enters, no source leaves, and the entering source's old odd-count
lag is $6$ and its new odd count is $16$. All possible companions are at
most $\lfloor z_{n+1}\rfloor=47$; larger sources are excluded by
$\theta_{n+1}(j)\ge j$. Thus

$$
M_{21}=(3^{16}/2^{22})^{1/4}>0,\qquad
M_{21}-\kappa\eta_{21}A_{21}(z_{21})>3/2.                      \tag{5}
$$

The finite evidence certifies the counts and the strict inequality with
outward rational fourth-root intervals. Both $M_n\le0$ and payment of
$M_n$ by query dilation alone are false. No assertion about cumulative
cancellation follows from this single excursion.

For $3x-1$, anchor $5$, companion $6$, and time $4$ give endpoints $7,1$
and odd-count lag $-2$, yet the companion enters. The plus-map ordering
therefore fails this control. The cycle $5,7,10$ also defeats the homogeneous
supplier. For $5x+1$, the fair mean is at least
$(\sqrt5/2)^{1/4}>1$, so fair-reference decay is unavailable without making
any assertion that a five-map orbit diverges.
