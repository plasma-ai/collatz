---
name: theory/g0_cycles/L2103_positive_height_small_endpoint_return/_proof
desc: "An invariant cone proves ordinary-value descent between small difference outputs through arbitrary positive-height dips. Argument and limits."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T08:59:22Z
---

# theory/g0_cycles/L2103_positive_height_small_endpoint_return/_proof

***

## Reference path and invariant cone

Set $L_H=2^H-1$ and run the affine reference path
$X_0=2^{H_0}+r$, $X_{i+1}=(3X_i+1)/2^{\alpha_i}$.
It need not be an integer path with these actual valuations. Its final
light value is $X_n/2^{H_n}=\nu+\eta$.

The first difference numerator is negative. Since $U_1$ is odd,

$$
\alpha_0=v_2(L_{H_0}-3r)<H_0,\quad
z_1=-U_1=(L_{H_0}-3r)/2^{\alpha_0}>0,\quad
X_1+z_1=2^{H_0-\alpha_0+2}.
$$

After this step set $z_i=-U_i$. Each $z_i$ is a positive odd integer, and

$$
z'=(3z+L_H)/2^\alpha,\qquad X'=(3X+1)/2^\alpha,
\qquad \alpha=v_2(3z+L_H),\quad H'\ge\max(1,H-\alpha+1).
$$

The cone $X\le3z+L_H$ is invariant: its hypothesis gives
$X'-3z'\le2^{-\alpha}\le L_{H'}$.
Once the cone holds at the last pre-reversal state, $z_n=s$ gives

$$\nu+\eta=X_n/2^{H_n}
\le(3s+2^{-\alpha_{n-1}})/2^{H_n}<1.$$

The last inequality follows from $3s<2^{H_n}-1$ and
$2^{-\alpha_{n-1}}<1$.

## Entry into the cone before reversal

The seed step cannot be the reversal since $\alpha_0<H_0$.
If $\beta_0\ge2$, the initial sum identity gives $X_1+z_1\le2^{H_1}$,
so $X_1-3z_1-L_{H_1}\le1-4z_1<0$.
Otherwise $\beta_0=1$, and the first negative-difference state has
$X=2^{H+1}-z$.

If this state is outside the cone, then $4z<2^H+1$.
Since $z$ is a positive odd integer, $0<3z-1<2^H$.
Thus $\alpha=v_2(3z-1)<H$, so this step cannot reverse the height sign.
Write $k=H-\alpha\ge1$ and $q=(3z-1)/2^\alpha$, positive and odd.
The next values are

$$z'=2^k+q,\qquad X'=6\cdot2^k-q,\qquad H'\ge k+1.$$

If $H'\ge k+2$ the new cone defect is at most $-2^k-4q+1<0$.
If $H'=k+1$, its defect is $V'=2^k-4q+1$.
For a second exceptional state $V'>0$, we have $4q<2^k+1$.
This forces $k\ge2$ and $0<3q-1<2^k$, hence

$$\alpha'=v_2(5\cdot2^k+3q-1)=v_2(3q-1)<k<H'.$$

Again reversal is impossible. Since $H''\ge k+2-\alpha'$, the next defect
satisfies

$$
V''=(3V'+1)/2^{\alpha'}-L_{H''}
\le(-2^k-12q+4)/2^{\alpha'}+1<0.
$$

For the final strict inequality use $q\ge1$ and $\alpha'<k$.
Thus the cone is entered within two steps after the first negative-difference
state, and neither exceptional state can be the last pre-reversal state.
This proves the estimate for every allowed segment length.

Since $\nu,\eta>0$ and $\nu+\eta<1$, we have $\nu<1$ and
$\nu Y+\eta<Y$ for every $Y\ge1$.

## Exact examples and limitations

| $r,s$ | $H_0,\ldots,H_n$ | $\alpha$ | $\nu+\eta$ | Least integer light return |
|---|---|---|---|---|
| $1,1$ | $(3,2,2,1,1,3)$ | $(2,1,2,1,4)$ | $163/512$ | $223\to53$ |
| $25,3$ | $(7,6,6,4,4)$ | $(2,1,3,5)$ | $49/128$ | $319\to101$ |
| $39,19$ | $(7,7,7,6,6,5,4,4,1,1,6)$ | $(1,1,2,1,2,2,1,4,2,2)$ | $39337/65536$ | $2559\to1153$ |

The exact evidence checks these paths and both exceptional forms through
$H=12$. That finite check supports arithmetic debugging; the cone argument
supplies the universal proof.

The proof uses multiplier 3 and forcing 1 in the seed power of two and in
the cone residual $2^{-\alpha}$. It uses ordinary odd integer differences
to force the valuation inequalities. Positive ordinary source values satisfy
the final lower bound, but the estimate by itself does not consume full
integer closure. At zero height $L_H=0$, the cone argument fails; the
[[theory/g0_cycles/L2104_zero_height_reference_bound/_index|zero-height counterexample]]
shows that simply permitting zero in this statement is false. The two results
have distinct domains, and no global selector follows from this return lemma.
[[theory/g0_cycles/L2106_integer_zero_height_return/_index|The integer-rounded return theorem]]
permits zero heights by retaining the actual ordinary source coordinate; it
does not assert this real-reference bound through zero.
