---
name: theory/models_computation/L9563_maximum_class_charge_obstructions/_proof
desc: "Native odd runs refute uniform fixed-lag contraction of capped-maximum interval widths, and actual crossing classes refute single-class domination."
tags: []
sources: []
created: 2026-10-28T13:15:00Z
updated: 2026-10-28T13:15:00Z
---

# theory/models_computation/L9563_maximum_class_charge_obstructions/_proof

***

For an integer $B>\ell$ set $N=3^B-1$, $x=2^B-1$ and

$$x_j=3^j2^{B-j}-1\quad(0\le j\le B).$$

The first $B$ inputs are odd, $x_{j+1}=(3x_j+1)/2$, and the sequence
is strictly increasing, ending at $N$. Therefore the cap class is nonempty,
and

$$u_\ell(N)\ge N-(3^\ell2^{B-\ell}-1),\qquad 0<u_0(N)\le N.$$

Dividing by $N$, the lower bound tends to one for fixed $\ell$ as
$B\to\infty$. For every $\rho<1$ it eventually exceeds $\rho$, proving
$u_\ell(N)>\rho u_0(N)$. Monotonicity also gives $u_\ell\le u_0$.
At $m=B-1$ the one tail interval has width $3^{B-1}$ although its
prefix has only $B$ vertices. Thus the disjoint-prefix count of
[[theory/models_computation/L9560_maximum_class_cutoff_union/_index|L9560]]
does not give a uniform constant charge of interval width to witness length.
Since $B$ is proportional to $\log N$, this family leaves estimates after
a logarithmic allowance open.

For the crossing example, the complete capped construction gives

| Class $P$ | $b_{51,N}(P)$ | Minimizing source |
| --- | --- | --- |
| $125252$ | $38546$ | $13137$ |
| $131072$ | $122714$ | $12591$ |

These are the only classes whose intervals meet $(65536,131072]$.
Their clipped intervals are $(65536,125252]$ and $(122714,131072]$.
They overlap and jointly cover the block; neither contains the block.
The [[research/record_depth_duality/escaping_images/cutoff_windows/evidence/_index|complete finite evidence]]
reconstructs all classes, checks the minima and replays both 52-vertex
prefixes. The first source's actual future maximum is $125252$; the second
is only asserted to cross the cap. This suffices to refute domination of
every connected bad-cutoff component by one maximum class.

These are ordinary native odd-run and cutoff examples, not certificates
for a critical mechanical hard-factor floor.
