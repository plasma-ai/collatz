---
name: theory/g0_cycles/L2542_joint_source_projection_transport/_proof
desc: "Finite crossing corrections express actual target phases through one source; affine transport closes and localization gives whole-conductor inheritance."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2542_joint_source_projection_transport/_proof

All indices on phases are cyclic; prefix sums and carries extend to
integers by their displayed rules. Write $\rho=2^A/m^K\ne1$.
The permutation $\sigma(j)=j-c_j$ is a bijection of $\mathbb Z$,
since it is bijective modulo K and $\sigma(j+K)=\sigma(j)+K$.

Put $f_i=2^{S(i)}/m^i$ and $g_s=2^{H(s)}/m^s$.
For $\rho>1$, telescoping the source equation gives the convergent
past-sum formula

$$
x_j=\frac{b}{m f_j}\sum_{i<j} f_i.
$$

Indeed $m(f_{i+1}x_{i+1}-f_ix_i)=bf_i$ and the boundary at
minus infinity vanishes. The analogous formula holds for y and g.
For $\rho<1$, use the negative future sum over $i\ge j$ instead.
Both apply to the unique rational fixed point of a positive exponent
word, including native controls with negative b.

The convolution identity implies

$$
u_i:=\sum_t\beta_t m^{-t}f_{i-t}
=\frac{Z_i}{m^i}=g_{\sigma(i)}.
$$

The weighted source average is therefore the past sum of $u_i$
cut at $i=j$, divided by $mg_{\sigma(j)}$; the target is the same
sum cut at $\sigma(i)=\sigma(j)$. Their difference is finite.
Writing $k'=\sigma(j)$ and $s=\sigma(i)$ gives

$$
E_j=\sum_{i\in\mathbb Z}
\left(\mathbf1_{i>j,\ s<k'}-\mathbf1_{i<j,\ s>k'}\right)
m^{k'-s-1}2^{H(s)-H(k')}.
$$

Only $|i-j|<\max c-\min c$ contributes. Thus $E_j$ is in
$\mathbb Z[1/(2m)]$, and

$$
y_{\sigma(j)}=\sum_t
\frac{\beta_t2^{S(j-t)}}{Z_j}x_{j-t}+bE_j.             \tag{1}
$$

The future-sum calculation has the same finite difference and sign.
The weights in (1) are nonnegative and sum to one. The correction
need not vanish or have a favorable height sign. The forcing is an
actual source relation, $b=2^{w_0}x_1-mx_0$, so (1) uses only phases
of the one source. For a length-one source the same phase is understood
cyclically.

Now set $F_a(z)=(mz+b)/2^a$. Comparing the slope and constant of
$F_{f_i}h_i$ and $h_{i+1}F_{w_i}$ gives precisely the two recursions
in the statement. Since $h_0(x_0)=y_k$, every actual phase maps to
its designated target phase. After K steps the slope is again alpha,
as the exponent sums agree. The final affine map and the initial one
also agree at $x_0$, by both literal closures. Their constants
therefore agree: the affine state closes. Every edge is included.

Let q be the reduced source denominator. Literal closure puts q and
every target denominator among divisors of $|D|$; D is coprime to
$2m$. Let $R_D$ be the rationals with denominators coprime to D.
If alpha and gamma belong to $R_D$, the recurrence keeps all state
coefficients there. Because $qx_i$ is integral, each $qy_{k+i}$
belongs to $R_D$. Its denominator also divides D by literal closure,
so $qy_{k+i}$ is integral. Hence the target conductor divides q.
Taking $q=1$ proves the ordinary conclusion.

There is no step requiring individual beta denominators to lie in
$R_D$. Requiring that is a separate sufficient convolution test:
summing the defining rows modulo D after multiplication by $m^{-j}$
gives

$$
N_v\equiv\left(\sum_t\beta_tm^{-t}\right)N_w\pmod D,
\qquad N_w=\sum_{j=0}^{K-1}m^{K-1-j}2^{S(j)}.
$$

This sum is legitimate under the individual denominator condition,
with wraparound using $2^A=m^K$ modulo D. It proves a scalar
conductor congruence but does not supply a successful target or
prove that the combined projection test is automatic.
