---
name: theory/models_computation/pair_trace/L10711_local_slack_feature_obstruction/_proof
desc: "Repeated 110 blocks preserve the stated exact local data while their coefficient grows."
tags: []
sources: []
created: 2026-10-29T01:50:00Z
updated: 2026-10-29T01:50:00Z
---

# theory/models_computation/pair_trace/L10711_local_slack_feature_obstruction/_proof

Fix $R\ge1$, $K\ge0$, and choose $L\ge K+1$. Set

$$
m=2^{3L+3}3^R-5,\qquad z=m+5.
$$

The shortcut word $110$ has affine map $(9x+5)/8$ and positive pole 5.
For $0\le k\le L$ its actual block endpoints are

$$
x_{3k}=2^{3L+3-3k}3^{R+2k}-5,\quad
\lambda_{3k}=(9/8)^k,\quad y_{3k}=\lambda_{3k}z-x_{3k}=5.       \tag{1}
$$

To check the native parity rather than only its affine formula, write a
block input as $x=2^d M-5$, with $d\ge3$ and odd $M$. Its next two states
are $3\cdot2^{d-1}M-7$ and $9\cdot2^{d-2}M-10$, which are odd and even,
respectively. The third is $9\cdot2^{d-3}M-5$. This proves the $110$
parities and (1) by induction. At every displayed endpoint
$v_2(x+1)=2$ and $x\equiv-5\pmod{3^R}$. The same fixed source and cut thus
give identical feature triples at times 0 and 3, while the weight grows
by $(9/8)^{1/4}>1$.

The slack along each block is $5,7,10,5$, so all states survive. If at least
$h$ such blocks remain, the mandatory-even recurrence of L10707 gives

$$
\phi_h(x)=\frac59+\frac89\phi_{h-1}(T^3x)
=5-4(8/9)^h<5.                                               \tag{2}
$$

Here $\phi_0=1$. Our choice of $L$ supplies enough blocks to use (2) for
every $h\le K$ at both times 0 and 3. Along an odd input the gap
$\phi_h-y$ multiplies by $3/2$, so it remains negative at the two
intermediate states too. Thus the entire three-step comparison is within
the asserted unpaid domain. A fixed source-dependent parameter in $f$ is
unchanged during it. Nonincrease on its three transitions would imply

$$
f_{m,z}(2,-5\bmod3^R,5)
\ge(9/8)^{1/4}f_{m,z}(2,-5\bmod3^R,5),
$$

which contradicts finiteness and $f\ge1$.

The source may depend on $R,K$ when testing the universal local claim; it is
one unchanged positive integer throughout each test. This is not a limit of
finite realizers and does not presume a divergent orbit. Its slack 5 is not
asserted to be the true infinite shadow of that source. Consequently the
proof does not apply to a function defined only on actual least-center
ties, nor to growing residue precision or time and full-history data.

The counterexample makes no no-divergence inference for either control
map. In particular the $3x-1$ cycle $5,7,10$ also has coefficient $9/8$,
as a successful universal homogeneous supplier there would have to fail.
