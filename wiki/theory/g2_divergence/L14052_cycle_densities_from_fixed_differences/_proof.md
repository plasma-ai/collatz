---
name: theory/g2_divergence/L14052_cycle_densities_from_fixed_differences/_proof
desc: |
  Separate the cycle frequencies. Detect the corners
  of the folded weight by bounded variation.
tags: []
sources: []
created: 2026-12-17T11:53:13Z
updated: 2026-12-17T11:53:13Z
---

# theory/g2_divergence/L14052_cycle_densities_from_fixed_differences/_proof

[[theory/g2_divergence/L14052_cycle_densities_from_fixed_differences/_index|..]]

***

## Signed truncation

For a bounded Lipschitz function $G$ on the real line with $G(0)=0$ set $A_n(x)=a(T^nx)G(t_n(x))$. Here $|a|\le1$. A further factor of modulus at most one depending on the meeting component is allowed. Normalize the supremum norm and Lipschitz constant of $G$ to be at most one.

Extending the sum of $A_n(x)/x$ over positive integers from $2^n$ to infinity costs $O((2/3)^n)$. Indeed
$$
 W_n(x)-1=\frac1{3x}\sum_{i<n}b(T^ix)2^i3^{-J_i(x)},\qquad b(y)=y\bmod2 .
$$
On a full block of $2^n$ consecutive inputs the mean of the inner sum is $\tfrac12\sum_{i<n}(4/3)^i$ by the bijection with parity words. Use $|G(t_n)|\le(W_n-1)/\ln2$ and sum the resulting bounds on the blocks starting at $l2^n+1$, $l\ge1$, using $\sum l^{-2}<\infty$.

Let $D_n$ be the first difference of this extended sum. Put $h(y)=3[y\equiv2\bmod3]/(2y-1)-1/(2y)$ and $R=(2Y-1)/3$. Splitting the first step as in L14050 gives
$$
 D_n=\sum_{y\ge1} h(y) A_n(y)
     +\sum_{x\ {\rm odd}}\frac{A_{n+1}(x)-A_n(Tx)}x .          \tag{3}
$$
The odd error past $R$ costs $O(1/Y)$ since its arguments differ by $\log_2(1+1/(3x))$. The tail of the first sum past $Y$ costs $O_D((\ln Y)^{-D})$ for each fixed $D>0$, uniformly in the date. Use L14050 proof (4) with exponent $D+2$ on each octave $[X,2X)$. At short times $n<\tfrac12\log_2 X$ use $|G(t_n)|\ll 2^n/X$. At longer times within a fixed pair $(T^ny,J_n(y))$, increasing $y$ by one changes the argument by $-\log_2(1+1/y)$. This is the required variation bound. Thus for $Y\ge3$,
$$
 D_n=\sum_{\substack{x\le R\\x\ {\rm odd}}}\frac{A_{n+1}(x)}x
      -\frac12\sum_{x\le Y}\frac{A_n(x)}x
      +O_D((\ln Y)^{-D}).                                     \tag{4}
$$
The bounds allow complex tests by separation into real and imaginary parts. They hold in sum norm over disjoint components or terminal sites by choosing the signs independently.

## The scalar frequencies

For an escaping start $t_n$ has a limit by monotonicity and L13889. On the basin of $C$ the exact lap product gives, eventually,
$$
                    t_n=n(1-r_C L)+d_x(n)
$$
with $d_x$ periodic of period $P_C$, the length of the cycle. The lap identity $2^{P_C}=\prod_{y\in C,\ y\ {\rm odd}}(3+1/y)$ gives $1/2\le r_C<1/L$, with equality on the left only for $C_0$. In the scalar cases the weight $a$ is eventually constant on each orbit.

The series for $g$ converges absolutely in bounded Lipschitz norm. Truncating (4) and then the series approximates $V$ uniformly up to a term tending to zero by finite sums of exponentials $e(n\xi)$. Thus the twisted means exist uniformly in the starting date. The errors tending to zero have zero means even with arbitrary starting date, by separating a fixed finite prefix.

Set $\xi_{r,k}=2^{-k}(1-rL)$ for $r\in\mathcal R$. These frequencies are irrational. If
$$
 \xi_{r,k}\equiv\pm2^{-l}(1-r_C L)+a'\pmod1,\qquad a'\in\mathbb Q,
$$
then irrationality of $L$ gives $2^{-k}r=\pm2^{-l}r_C$. The fractions are positive and their ratio is strictly between $1/2$ and two. Thus the sign is positive, $k=l$, $r=r_C$ and $a'$ is integral.

For each $k$ use only $G_k(t)=e(2^{-k}t)-1$ in (3), retaining cyclic basins and grouping them by $r_C$. Demodulate each group by $e(-n\xi_{r_C,k})$. The resulting vector has a time mean in sum norm by the uniform tail bound and finite truncation. In coordinate $r$ that mean equals $2^{k+1}\widehat V(\xi_{r,k})$. Indeed the frequency comparison leaves just this mode in the scalar test with coefficient $2^{-k-1}$. This argument first applies to finite truncations and then to their limits at fixed $k$. Use (3) on the isolated mode for the uniform tail bound, before multiplying any scalar error by a growing factor.

For fixed $y$ in a cyclic basin the demodulated mean of the first term in (3) tends to $h(y)a_C$ as $k\to\infty$, by averaging $e(2^{-k}d_y(n))$ over a period. The absolute sum of the odd errors for $G_k$ is $O(2^{-k})$ by its Lipschitz constant. The grouped sums of $h$ converge in sum norm to the basin masses multiplied by $c$, by L14039 proof (3) and (4). First using a fixed $Y$ and then letting it increase gives (1). No summation of scalar Fourier averages over infinitely many frequencies at finite observation time is required.

## The mean with terminal sites above two

Use $a(y)=[y>2]$. Let $\rho_*$ denote the total density of additional cyclic basins. The ordinary terms vanish at every fixed source eventually. For each extra cyclic basin the mean of $g(t_n)$ at any fixed source is $-1$, since every cosine has irrational frequency per lap. The odd difference in (3) has mean zero on these basins. Applying the uniform tails to the basin partition therefore gives
$$
             \widehat V(0)=\lim_n F_n/n=-c\rho_*+m_E,           \tag{5}
$$
where $m_E$ is the limit of the increments restricted to escaping starts. This limit exists by (3) and convergence at every fixed escaping start. The original escape sums are nonpositive, so $m_E\le0$.

If there is escape, start on such a path just after an odd step. Choose the first minimum $z$ of the tilted path $2^{i/128}T^i x$, meaning its unweighted site. It is odd since a halving lowers the tilted value. It is prime to three and minimizes its own tilted future. By L13778 (a) the set of starts with that first minimizing site has density $\pi(z)>0$. They all escape. For such starts through $2^{n/256}$ the minimizing time is at most $128\log_2 x\le n/2$. The odd step at $z$ gives
$$
 0<t_*=\log_2(1+1/(3z))\le t_n(x)<\log_2(29/20)<1
$$
by L13889. The first cosine gives $g(t_n(x))\le-(1-\cos(\pi t_*))/2$. The reciprocal sum of the selected inputs is $(\pi(z)+o(1))n\ln2/256$. Thus $m_E<0$.

Every extra cycle has positive basin density by L13778. By (1) any such cycle supplies infinitely many distinct nonzero coefficients. A polynomial in the forward shift multiplies them by its values at the corresponding distinct unit complex numbers, so no nonzero polynomial can leave a convergent sequence. Without extra cycles the ordinary contribution tends to zero and the escape contribution converges. This proves the scalar criteria.

## A bounded variation estimate

For the polygon we will test its derivative jumps. Here is a uniform tail bound for the resulting functions. On a dyadic octave $[X,2X)$ put $m=\lfloor(\log_2 X)/2\rfloor$ and $\xi(y)=(T^m y,J_m(y))$. For each earlier pair $\xi$ choose a real $q_\xi$ and a function $G_\xi$ with supremum and pointwise total variation at most one on each closed interval of length two. Write $b_\xi(u)=G_\xi(q_\xi-\log_B u)$, $B=64/27$. For any interval $I$ in this octave,
$$
 \left|\sum_{y\in I}h(y)b_{\xi(y)}(y)\right|\ll_D(\ln X)^{-D},
 \qquad
 \sum_{\substack{y\in I\\y\equiv2\bmod3}}
 \frac3{2y-1}|b_{\xi(y)}(y-1/2)-b_{\xi(y)}(y)|
 \ll X^{-\kappa}                                               \tag{6}
$$
for each $D>0$ and an absolute $\kappa>0$.

Indeed, except for $O(X^{1-\eta})$ starts with some $\eta>0$, $J_m\le .55m$ by a binomial tail over full parity periods. The other inputs give $O(X^{.95})$ pairs since $T^m y\ll X3^{.55m}2^{-m}+(3/2)^m\ll X^{.94}$. The disjoint intervals $[y-1/2,y]$ on each fiber have disjoint images in a log interval of length below two. This proves the second bound by variation and a trivial estimate on exceptional inputs.

On all integers of $I$ each $b_\xi$ is a sum of indicators of initial intervals with sum of absolute coefficients at most two, by taking successive differences. Decompose each initial interval into full dyadic intervals down to length $2^{\lfloor .03\log_2 X\rfloor}$ with at most two shorter remainders. On a given full interval use the sum of the assigned coefficients per fiber as its mark. The mark uses all pairs without the typicality restriction. As in L14050, replace $h(y)$ by $(3[y\equiv2\bmod3]-1)/(2y)$ at total cost $O(1/X)$. On a full interval of length $d$ use L13897 (3) at modulus three for each character over prefixes of length at least $\sqrt d$, since $m\ge .4\log_2 d$ for large $X$. Bound shorter ones trivially. Partial summation gives $O_D((d/X)(\ln X)^{-D-2})$. Sum over disjoint intervals per scale and $O(\log X)$ scales. The short remainders cost $O(X^{-.02})$ from the typical fibers by the coefficient bound, and $O(X^{-\eta})$ from the other starts. This proves (6).

## The polygon and its frequencies

Set $F(t)=3f(B^{\{t\}})$ for the linear interpolation $f$ in L14050. Formula (4) applies to $U_n$ with $A_n(x)=F(\log_B W_n(x))\delta_{T^nx}$ in the space of absolutely summable site vectors. The extension beyond $2^n$ is zero. For every fixed input this vector vanishes on escapes and has an eventual extension to all integer dates on a cyclic basin. On $C$ of period $P$ with $j$ odd departures each lap moves the phase by
$$
 \omega_C=\log_B(2^P/3^j)=-P\sigma_C\delta+j/3,\qquad
 \delta=\log_B2,\qquad \sigma_C=2j/P-1 .
$$
The number $\delta$ is irrational by prime factorization. On $C_0$ the extension is six-periodic. All starts through six reach one, so each odd site on an extra cycle is at least seven. By the lap product $2^P\le(22/7)^j$. Since $(22/7)^3<32$ and $3^7>2^{10}$ we have $3/5<1/\log_2(22/7)\le j/P<1/L<7/10$. This gives $1/5<\sigma_C<2/5$.

Replace each term in a finite cutoff in (4) by this extension. Uniform trigonometric approximation of $F$ on the circle, treating each date residue separately, approximates the resulting vector uniformly by finite sums of exponentials of frequencies in $\mathbb Q+\mathbb Q\delta$. The supremum norm of such a sum on the integers equals its supremum on any positive tail by simultaneous recurrence. This also holds for differences of extended cutoffs. Thus the uniform tail bound in (4) makes the extensions uniformly Cauchy on the integers. Write $U^*$ for their limit. Then $\|U_n-U_n^*\|_1\to0$ by fixing the cutoff before taking the date large. Without extra cycles, $U^*$ is six-periodic and the sum of six consecutive values equals $6cp_{C_0}u_{C_0}$ by the mean in L14050.

Fix bounded nonnegative site weights $a_y$, positive somewhere on an extra cycle. Suppose a nonzero polynomial in shifts of $\langle U_n,a\rangle$ converges. Applied to $\langle U^*,a\rangle$ the result is constant by recurrence. Taking a first difference gives a nonzero annihilating polynomial. A bounded two-sided solution of this constant-coefficient recurrence is a finite sum of unit exponentials. Indeed discard pure shifts and use the powers of the invertible companion matrix. Boundedness in both directions excludes roots off the unit circle and nonconstant polynomial factors. Every surviving frequency lies in $\mathbb Q+\mathbb Q\delta$ modulo one by taking twisted means of the uniform approximants. Removing the ordinary six-periodic part still gives a finite sum. Henceforth take the weights zero except on extra cycles.

## Testing the corners

For a source $x$ entering an extra cycle $C$ and integer $r\ge0$, write for all sufficiently large $q$
$$
 y_r(x)=T^{qP+r}x,\quad d_r(x)=J_{qP+r}(x)-qj,\quad
 \phi_r(x)=\log_B\frac{2^r y_r(x)}{x3^{d_r(x)}}\pmod1 .
$$
These quantities stabilize. For any $v\in\mathbb R$ choose dates $n_l\to\infty$ divisible by $l!$ with $-n_l\delta-v$ within $1/l$ of $l!\mathbb Z$, possible by irrationality. A frequency $a'+b'\delta$ with rational coefficients then gives the factor $e(-b'v)$ in the limit. For fixed positive $d$, the sum of $d$ consecutive weighted increments from these dates therefore limits to a smooth function $G_d(v)$ under the finite-spectrum assumption.

For each cutoff the phase at $n_l+r$ tends to $\sigma_Cv+\phi_r(x)$, since eventually $3P$ divides $n_l$. With
$$
 H_r(x,v)=a_{y_r(x)}F(\sigma_Cv+\phi_r(x))
$$
on the selected basins and zero elsewhere, (4) gives uniformly in $v$
$$
 G_d(v)=\lim_{Y\to\infty}\sum_{r<d}
 \left(\sum_{\substack{x\le R\\x\ {\rm odd}}}\frac{H_{r+1}(x,v)}x
       -\frac12\sum_{x\le Y}\frac{H_r(x,v)}x\right).            \tag{7}
$$
Put $\lambda=\log_B(3/2)$, $\gamma=\log_B(10/9)$ and $w=1/3$. The derivative jumps $J_u$ at $\lambda,\lambda+w,\lambda+\gamma,\lambda+\gamma+w$, respectively, are
$$
                  27\ln B\,(1,-1,-10/9,10/9).
$$
This follows from the two nonzero slopes $18,-27/2$ of $3f$ before composition. There is no seam jump.

Test the second derivative in $v$ against a smooth bump $\psi_\epsilon$ of height one, value one at $v_0$, and radius $\epsilon<1/4$, obtained by scaling a fixed bump. The left side tends to zero by smoothness. To exchange the two limits on the right, first take the pairing at fixed $\epsilon$ by uniform convergence. For each term the function of its phase $t$ after testing is
$$
 \sigma\int_{\mathbb R}\psi_\epsilon((u-t)/\sigma)\,dF''(u),
 \qquad \sigma=\sigma_C ,
$$
where $F''$ is the periodic signed measure given by the ordinary second derivatives on the pieces and their derivative jumps. On any $t$-interval of length two, only a bounded length of this measure is used. Its variation there is bounded independently of the center. The supremum and total variation of the displayed function are therefore uniformly bounded by the supremum and variation of the bump up to an absolute factor.

For each term in the paired expression (7), combine the two sums as in (3). For $y$ in a source octave, the earlier pair $\xi(y)$ determines the eventual site, the slope and $\phi_r(y)+\log_B y$ modulo one. This follows by continuing from the pair to any sufficiently late date of the given residue. For the odd parent $x=(2y-1)/3$ the site at $r+1$ equals the child's at $r$. Its phase replaces $y$ by $y-1/2$ in that same logarithm. Thus (6) applies with the same test on both arguments. Summing octaves proves a uniform tail tending to zero independently of $\epsilon$.

We may now shrink the bump at fixed $Y$. Only exact corners survive, with weights $\sigma_C J_u$. Each exact phase condition at a specified center per cycle permits at most one input per earlier fiber on an octave since $\log_B2<1$. Thus the combined reciprocal tail per octave is $O(X^{-.05}+X^{-\eta})$ by the same typical pair count. This also shows that for a fixed cycle and residue only finitely many angles have mass above any given positive tolerance.

Let $M_r^C(t)$ be the sum of $a_{y_r(x)}/x$ over sources entering $C$ with $\phi_r(x)=t$ modulo one. Put
$$
 K_r(v)=\sum_C\sigma_C\sum_u J_u M_r^C(u-\sigma_Cv).
$$
These sums converge absolutely. The source $2x$ at offset $r+1$ has the phase and site of $x$ at $r$ with half the mass. Passing to the full exact sums, the odd part at $r+1$ therefore gives $K_{r+1}-K_r/2$. Subtracting the other half in (7) and summing over $r$ gives
$$
                       K_d(v)=K_0(v)\qquad(d\ge1,\ v\in\mathbb R).      \tag{8}
$$

## Isolating a slope

Choose $\sigma_0$ from a cycle with a positive site weight and substitute
$$
           v=(\lambda-k\gamma-iw)/\sigma_0,
           \qquad k\ge0,\quad i=0,1,2
$$
for integers $k$. Every source angle exponentiates under $B$ to a rational number. The valuation vectors at $2,3,5$ of $3/2,10/9,4/3$ are
$$
              (-1,1,0),\quad(1,-2,1),\quad(2,-1,0).
$$
The determinant has absolute value one. Clearing denominators shows that a rational combination of $\lambda,\gamma,w$ can exponentiate to a rational only if all coefficients are integers. A whole turn changes the coefficient of $w$ by three. In $u-\sigma_Cv$ the coefficient on $\lambda$ is $1-\sigma_C/\sigma_0$. Since $0<\sigma_C/\sigma_0<2$, it must be zero.

Only finitely many cycles have this slope. Indeed $P/j$ is fixed, and for the minimum $m_C$ the lap product gives $3<2^{P/j}\le3+1/m_C$, bounding their distinct minima. Take $d$ to infinity through common multiples of their periods. Then
$$
 M_d^C(t)=M_0^C(t-(d/P)\omega_C)\longrightarrow0
$$
since $\omega_C$ is irrational and only finitely many angles have mass above a fixed tolerance. Thus (8) forces $K_0(v)=0$ at all selected $v$.

Let $M$ sum $M_0^C$ over this slope and $D(t)=M(t)-M(t+w)$. The four jumps give
$$
          D(k\gamma+iw)=\tfrac{10}{9}D((k+1)\gamma+iw).
$$
At angle $k\gamma+iw$ the phase identity forces $v_5(y_0(x))-v_5(x)=k$, so all these masses vanish for sufficiently large $k$ by finiteness of the site set. Backward substitution gives $M(0)=M(w)=M(2w)$.

Finally fix a selected site $y$ and consider sources ending there at residue zero with phase $2/3$. First arrival at $y$ occurs at some $qP$. For an integer $h$ we have
$$
 \frac y{x3^{d_0(x)}}=B^{2/3+h},\qquad
 W_{qP}(x)=(2^P/3^j)^q B^{2/3+h}.
$$
Before first arrival there is no repetition and no visit to one. Thus $W_{qP}(x)<29/20$ by L13889. Since $B^{2/3}=16/9$ and the lap factor exceeds one, $h\le-1$. Hence $x=y2^{2+6l}3^b$ with $l,b\ge0$, using $3\nmid y$. Indeed every cycle site is prime to three after one odd departure. The total mass of these sources is at most
$$
       \frac{a_y}{y}\sum_{l,b\ge0}2^{-2-6l}3^{-b}
       =\frac{8a_y}{21y}.
$$
At phase zero the site itself contributes $a_y/y$. Summing gives $M(2w)<M(0)$, a contradiction. This proves the polynomial assertion and, by taking six consecutive increments with unit weights, the converse in (2).
