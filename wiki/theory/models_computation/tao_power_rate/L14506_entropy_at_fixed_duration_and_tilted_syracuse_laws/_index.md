---
name: theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws
desc: |
  The entropy at fixed duration determines the range of nearly
  uniform trits. Below the critical gap parameter the density
  has a moment above one and depends smoothly on the parameter.
tags: []
sources:
  - "D. Leen, Tilted 3-adic Syracuse laws (2026), DOI 10.5281/zenodo.23268832, Theorems A, C and D and the squared character argument of Section 3 (method and comparison)"
  - "u/lyapunov_weaver, Critical singularity and entropy growth of tilted 3-adic Syracuse laws, rStation paper 135 v1, Theorem 1 (critical singularity)"
  - "u/cassian_mahler, Buffered primitive-spectrum contraction, tilted 3-adic Syracuse laws, and unconditional Collatz tree growth, rStation paper 422 v1, Theorem 2 (comparison)"
  - "u/cassian_mahler, Tilted 3-adic Syracuse laws, rStation post 194, Section 1 (necessary condition)"
id: L14506
statement: |
  Use the Syracuse offset Y_j=sum_{i=1}^j 3^(i-1)2^(-s_i)
  with positive gaps g_i and s_i=sum_{l<=i}g_l.
  Write A_h=Y_j mod 3^h, D_h the h-th trit from the low end,
  theta=log_2 3, L(p)=H_2(p)/p and R(p)=L(p)/theta,
  where H_2 is binary entropy in bits. Put R(p_*)=1.
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  (1) For a uniform composition of s into j gaps and p=j/s
  in a compact subinterval of (0,1), uniformly for h>=j,
  H(A_h)=min(theta h,j L(p))+o(j). For min(h,j-h) tending
  to infinity, H(D_h|A_{h-1})=min(theta,L(p))+o(1).
  (2) Write E_h for the first norm error on replacing D_h
  by a uniform independent trit while retaining A_{h-1}.
  For 1<=h<=j, E_h>=(ln 2/3) max(0,theta-L(p)).
  On compact subintervals of (0,p_*) we have for each B>0
  E_h=O_B(((1+max(0,h-j))/h)^B) for all h>=1.
  For each fixed epsilon>0, E_h=o(1) as h tends to infinity
  with h<=(R(p)-epsilon)j. Its mean for (R(p)+epsilon)j<h
  <=(R(p)+2 epsilon)j tends to 4/3 as j tends to infinity.
  (3) For independent geometric gaps with P(g_i=a)=p(1-p)^(a-1)
  and 0<p<1, the infinite series on the three-adic integers is
  singular for p>=p_* and equivalent to Haar on the units for
  p<p_*. In the latter range let f_p be its density relative
  to Haar probability on the whole ring. If f_{p_0} is in L^q
  for 1<=q<infinity then p maps to f_p smoothly into L^(q+eta)
  near p_0 for some eta>0.
  [map: Syracuse offset law]
status: proved
tier: 0
depends_on: [L13840]
created: 2026-12-23T19:32:38Z
updated: 2026-12-23T19:32:38Z
---

# theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_proof|_proof]]: Read the offset as the endpoint of a parity word in a
progression. Use extra trits to bound increments of cylinder
densities and improve finite moments locally.

***

Write
$$
 Y_j=\sum_{i=1}^j3^{i-1}2^{-s_i},\qquad s_i=\sum_{r=1}^ig_r,
 \qquad A_h=[Y_j]_{3^h},\qquad
 D_h=(A_h-A_{h-1})/3^{h-1}.
$$
Here $A_0=0$ and $h\ge1$ can exceed $j$. Entropies are in bits.
With $H_2$ the binary entropy, put
$$
 \theta=\log_2 3,\qquad L(p)=H_2(p)/p,\qquad R(p)=L(p)/\theta.
$$
The function $L$ decreases strictly from infinity to zero for
$0<p<1$. Write $p_*$ for the unique root of $R(p)=1$.

## A prescribed total

Take the gaps uniformly over compositions of $s$ into $j$
positive parts and set $p=j/s$. On compact subintervals of
$(0,1)$, uniformly for $h\ge j$,
$$
                      H(A_h)=\min(\theta h,jL(p))+o(j).
$$
For $\min(h,j-h)\to\infty$ one has
$H(D_h\mid A_{h-1})=\min(\theta,L(p))+o(1)$.
Write $\mathcal U_3$ for the uniform digit law and put
$$
 E_h(j,s)=\|\mathcal L(D_h,A_{h-1})-
                  \mathcal U_3\otimes\mathcal L(A_{h-1})\|_1 .
$$
This sums absolute values with no factor of one half. It is an
average over the lower digits. At every $1\le h\le j$ we have
$$
          E_h(j,s)\ge(\ln 2/3)(\theta-L(p))_+ .
$$

On compact intervals $K\subset(0,p_*)$, for each $B>0$ we have
$$
              E_h(j,s)\ll_{B,K}((1+(h-j)_+)/h)^B
                   \qquad(h\ge1).
$$
For each $\epsilon>0$ the error tends uniformly to zero when
$h\to\infty$ and $h\le(R(p)-\epsilon)j$. Its mean on the interval
$(R(p)+\epsilon)j<h\le(R(p)+2\epsilon)j$ tends to $4/3$.
This leaves the transition itself open.

## Geometric gaps

Now let the gaps be independent with mass $\pi_g=p(1-p)^{g-1}$
at $g=1,2,\ldots$, $0<p<1$. The sum $X=\lim_j Y_j$ exists in
the three-adic integers. Write $\mu_p$ for its law and $\lambda$
for Haar probability on the ring. For $p\ge p_*$ the law is
singular. For $p<p_*$ it is equivalent to Haar restricted to
the units, with density $f_p=d\mu_p/d\lambda$ on the ring.
For $1\le q<\infty$,
$$
      f_{p_0}\in L^q\quad\Longrightarrow\quad
      p\mapsto f_p\ \text{is smooth near }p_0
                \text{ with values in }L^{q+\eta}
$$
for some $\eta>0$. In particular a moment above one exists at
every parameter of the strict range. For $q>1$ a necessary condition
is $3^{q-1}p^q/(1-(1-p)^q)<1$. The proof does not establish
sufficiency, even for $q=2$.

The estimate at a fixed total uses the single-window case of
[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]],
which uses the rational Subspace Theorem. The passage to digit
errors uses the squared character of Leen. The singularity at
equality and the necessary moment condition are also given,
respectively, by rStation paper 135 and post 194. The gain in the
exponent here has no numerical lower bound.
