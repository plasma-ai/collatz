---
name: theory/g0_cycles/L2309_phase_union_reduction/_proof
desc: "Literal primitive coefficients, phase endpoints and signed valuation factors give the reduction."
tags: []
sources: []
created: 2026-10-27T11:09:00Z
updated: 2026-10-27T11:15:00Z
---

# theory/g0_cycles/L2309_phase_union_reduction/_proof

Let $x_s=n_s/d$, where $d$ is prime to six. Use the common annulus
$[b,2b)$, allowing dyadic rational placement weights before clearing one
common power of two. The weights of $i,j$ are $2,1$ exactly when
$b\in(x_i,x_j]$, because $x_i<x_j<2x_i$. For a third label put
$m=\lfloor\log_2(x_k/b)\rfloor$ and $r=2^{-m}$.

The triangle coefficients are, up to sign,
$(1-r,r-2,1)$ on placed states $(2x_i,x_j,rx_k)$. They sum to zero
and their weighted sum is zero. If $m\ge0$, clearing denominators gives
$(2^m-1,1-2^{m+1},2^m)$, with gcd one. If $m<0$, the displayed
coefficients are already integral with last coefficient one. Thus the
actual primitive division removes only powers of two. The degenerate
cases $r=1,2$ are retained. Substitution of the literal edge gives

$$
T_k=-x_i-1+r\left(x_k+\frac{1-x_i}{2}\right).
$$

The norm of the primitive canonical triangle equals $N(T_k)$ when
nonzero; zero remains zero. Since the phase interval has ratio less than
two, $m$ takes at most two consecutive values. More explicitly, with
$m_0=\lfloor\log_2(x_k/x_i)\rfloor$ and $b_k=x_k/2^{m_0}$, use $m_0$
on $(x_i,\min(x_j,b_k)]$ and $m_0-1$ on $(b_k,x_j]$ when nonempty.
This also specifies compatibility when comparing two third labels.

Set $t=\max(0,-m-1)$ and

$$
W_k=2^t(2n_k+d-n_i)-2^{m+1+t}(n_i+d).
$$

It differs from $dT_k$ by a power of two, so
$N(T_k)=\operatorname{strip}_{2,3}(W_k)/d$.
For distinct labels $k,\ell$ using the same $m$,

$$
W_k-W_\ell=2^{t+1}(n_k-n_\ell).
$$

Assume the two nonzero $W$ values have the same sign and identical
valuations $a=v_2(W),b=v_3(W)$. Their distinct norms then differ by
$|W_k-W_\ell|/(2^a3^b d)$. The two integers divided by $2^a3^b$
are odd, so their difference is divisible by two. Also
$v_3(W_k-W_\ell)\ge b$. It follows that

$$
|N(T_k)-N(T_\ell)|
\ge 2N((W_k-W_\ell)/d)
=2N(x_k-x_\ell).
$$

Neither opposite signs nor unequal valuation factors are covered.
Distinctness matters: two possible $m$ values of one third label belong
to disjoint phase intervals and cannot serve together.

## Local aliases and controls

On the word $121$, with $X=x_i$, the third labels $k=i+2$, $\ell=i+3$
and exponents $m_k=-1,m_\ell=0$ give

$$
T_k=(X+5)/4,\qquad T_\ell=3(X+5)/16.
$$

Their norms coincide; equal norms are not a close-distinct-norm certificate.
For a general literal edge $x_j=(qx_i+c)/2$, the same triangle algebra gives

$$
(2-q)x_i-c+r\left(x_k+\frac{q-4}{2}x_i+\frac c2\right).
$$

Its actual phase interval is
$(\max(2x_i,x_j)/2,\min(2x_i,x_j)]$, when nonempty. The matched-row
alias has ratio $q/4$ for either sign of $c$: its norm ratio is one for
$q=3$ and five for $q=5$. The shared replay preserves the cycles through
5 and 17 for $3x-1$ and through 13 and 17 for $5x+1$, including six zero
presentations on the $3x-1$ cycle through 17. No exclusion follows from
these identities alone.
