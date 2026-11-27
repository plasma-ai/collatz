---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/identities
desc: "Exact phase-ratio identities, the necessary entrance condition for a mass bound, and qualified size bounds for paired exchanges."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/identities

***

These are supporting author-recorded identities for the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/_index|full-return sketch]].
The exact parts below give necessary restrictions, not a bound on the
absolute sum profile.

## Phase ratios and large outputs

For a positive rational forcing-one constant-height source put

$$
p_i=B\sigma_i/l_i,\qquad
\tau_i=\frac{(3\sigma_i+1)l_i}{(3l_i+1)\sigma_i}>1.
$$

Direct substitution gives $p'=\tau p$ at a normal step and
$p'=1/(\tau p)$ at a reversal. A run includes all its normal letters
and its final reversal. If $T_k$ is the product of $\tau$ over run $k$,
then at run starts

$$
p_kp_{k+1}=1/T_k,\qquad
p_k^2=\frac{\prod_{j\text{ odd}}T_{k+j}}
                  {\prod_{j\text{ even}}T_{k+j}}
\quad(0\le j<r,\ r\text{ odd}).
$$

The second formula follows by iterating the first around the odd number
of runs. Let $q=2^a/3^t>1$. Multiplying the ordinary source recurrences
around all $2t$ phases gives

$$q^2=\prod_i(1+1/(3l_i))(1+1/(3\sigma_i)).$$

Also $\tau_i=(1+1/(3\sigma_i))/(1+1/(3l_i))$. Hence
$\prod_i\tau_i\le q^2$. Starting the same odd-return calculation at
any phase gives $q^{-1}\le p_i\le q$, and consequently
$|W_i|=l_i|1-p_i|\le l_i(q-1)$.
Separately the signed numerator is bounded by the positive numerator,
so $|w_i|\le(D/M)z_i$. Neither inequality bounds $z_i$ or $l_i$.

For a reversal from $W_e<0$, direct substitution gives the exact test

$$
3W'\ge c\quad\Longleftrightarrow\quad
p_e\tau_e\left(1-\frac c{3l'}\right)\ge1,
\qquad c=B-1.
$$

Suppose the current normal stretch begins at $p_0<1$, and all its
smaller source values satisfy $\sigma_j\ge1$. Include the final
reversal in the product. Then the large-output inequality implies

$$
\sum_j\log\tau_j
 \ge-\log(1-c/(3l'))-\log p_0.
$$

Here the large-output condition makes the logarithm defined.
Using $\log\tau_j<1/(3\sigma_j)$ and $-\log(1-x)>x$ gives

$$
\sum_j\frac{\sigma_e}{\sigma_j}
 >\frac{c\,2^{\alpha_e-H}\sigma_e}{3\sigma_e+1}
 \ge(1-2^{-H})2^{\alpha_e}/4.
$$

The hypothesis $p_0<1$ cannot be dropped. A preceding reversal may
already produce $W<0$, thus $p_0>1$, before a one-letter run. At
$H=2$ the exact source with

$$\alpha=(3,3,1,1,1,1,1,1,3),\qquad R=\{0,1,8\}$$

has all original phases at least one, $D=13085$, $M=52451$, and a
one-letter run with

$$
W_e=-16611/7493,\quad W'=9039/7493,\quad
\sigma_e=61699747/19609181.
$$

It has $3W'>3$ but mass ratio sum one, below the displayed rightmost
threshold $3/2$. This is a rational control, not an integral residual.
A last normal crossing can be separated from the present run by other
reversals; it supplies no permission to omit the entrance term.

For a fixed normal prefix, its harmonic mass is bounded above by
$h(S)/\sigma_{\rm start}$, with
$h(S)=\sum_j2^{E_j}/3^{j+1}$. This follows from
$\sigma_j\ge3^j\sigma_{\rm start}/2^{E_j}$. It is not an equality:
two successive terms can be
$1/(3\sigma)+2/(3(3\sigma+1))$, whose product with $\sigma$ is
not constant.

## Necessary exchange size

Use the notation of
[[theory/g0_cycles/L2012_closed_twisted_loop_surgery/_index|the paired-exchange conductor identity]]:
closed twisted subloops $A,B$ at a common difference state give
$X=AB$, $Y=BA$, and a nontrivial exchange $XVY\to YVX$.
Write $d_{\rm ex}=D_B\rho_A-D_A\rho_B\ne0$.
Simultaneous forcing-one integrality implies

$$D_T\le(B+1)|d_{\rm ex}D_X|.$$

For any positive word of length $n$ and total $S$,
$E_j\le S-n+j$, so

$$
\rho\le2^{S-n}\sum_{j=0}^{n-1}3^{n-1-j}2^j
       <3^n2^{S-n},\qquad |D|<\max(2^S,3^n).
$$

Put $\nu=\max(1,3^{n_A}/2^{a_A},3^{n_B}/2^{a_B})$ and
$\epsilon=D_T/2^a$. Then
$|d_{\rm ex}|<2\nu2^{a_X}(3/2)^{n_X}$ and
$|D_X|<\nu^2 2^{a_X}$. Therefore

$$
D_T<2^{H+2}\nu^3 2^{2a_X}(3/2)^{n_X},\qquad
a_X>\frac{a-H-2-\log_2(1/\epsilon)-3\log_2\nu}{\log_2 6}.
$$

A fixed-fraction interpretation needs bounds on both $\nu$ and
$1/\epsilon$. A logarithmic-form bound on the latter does not bound
expanding subloop gains. No unqualified fixed-fraction conclusion follows.

A coarser bound removes $\nu$. Since $n\le S$,
$\rho<3^S$ and $|D|<3^S$, whence
$|d_{\rm ex}|<2\,3^{a_X}$ and $|D_X|<3^{a_X}$. Thus

$$
D_T<2^{H+2}9^{a_X},\qquad
a_X>\frac{a-H-2-\log_2(1/\epsilon)}{\log_2 9}.
$$

These are necessary size bounds. They obstruct bounded exchanges when
the numerator on the right grows. They do not prohibit global exchanges
or establish that a forcing-one supplier is impossible. The cut criterion
$D_J\mid l_1-l_0$ remains a separate exact condition whose structural
supplier is also unknown.
