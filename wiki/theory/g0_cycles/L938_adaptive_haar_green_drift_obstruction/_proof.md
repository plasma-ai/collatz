---
name: theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/_proof
desc: |
  A complete first-arrival bound controls every word that leaves
  the exponent-one shadow. The adaptive cutoff leaves an extra
  terminal step in its child, whose gain dominates that complement.
tags: []
sources: []
created: 2026-10-21T13:15:33Z
updated: 2026-10-21T13:15:33Z
---

# theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/_proof

***

Use the claim's notation and set
$\rho=(3/4)^s$, $h=w\rho=(9/8)^s$. The two possible nonzero
row masses of $T_s$ are

\[
 E=\frac{3^s}{2^{2s}-1},\qquad
 R=\frac{3^s2^s}{2^{2s}-1}.
\]

They occur at residues one and two modulo three, respectively.
At residue zero the row is zero. Here $1<R<3^s$, so
$F_m(n)\le R^m$ and

\[
 1\le G(n)\le C_0 R^{L(n)}
       \le C_0 R(n+1)^{\log_3 R}
\]

for a finite constant $C_0$ depending only on $s$. Since
$\log_3R<s$, the full sum defining $T_{rs}(G^r)(n)$
converges by a geometric bound in the inverse exponent, for every
$r>0$. Thus no failure below is caused by an undefined row.

## A complete auxiliary first-arrival bound

Let $b=2^{-s}=1/\sqrt8$, and use $g_j,B_j$ from
[[theory/g0_cycles/L937_haar_green_branch_concentration/_proof|the
complete Green calculation]]. Namely, $g_j$ sums $b^{A_j-j}$
over sources first reaching one at time $j$ under
$U_-(z)=(3z-1)/2^{v_2(3z-1)}$, and $B_j=\sum_{i=0}^jg_i$.
The literal path estimate is

\[
 b^{A_j-j}\le\rho^j z^{-s},\qquad
 g_j\le \rho^j \quad(j\ge1),                            \tag{1}
\]

where the second inequality uses $s=3/2$ and
$\sum_{z\ge3,\ z\text{ odd}}z^{-s}\le1$.
Every source has at most one first arrival.

A finite exact classification of the odd sources $3\le z\le1001$
ends each orbit at one or at a witnessed repeated value. Only the
ones that reach one contribute. For those sources the checker sums
$(177/500)^{A_j-j}$, an upper bound because
$b<177/500$ and $A_j-j\ge0$. If a source beyond 1001 reaches
one, (1), $j\ge1$, and $\rho<13/20$ bound its contribution.
The spacing-two integral gives

\[
 \begin{aligned}
 B_\infty-1
 &\le
 \sum_{\substack{3\le z\le1001\\\text{first arrival exists}}}
       (177/500)^{A(z)-\tau_-(z)}
   +\frac{13}{20}\sum_{z>1001,\ z\text{ odd}}z^{-3/2}\\
 &<
 \sum_{\substack{3\le z\le1001\\\text{first arrival exists}}}
       (177/500)^{A(z)-\tau_-(z)}
   +\frac{13}{620}
 <\frac15.                                             \tag{2}
 \end{aligned}
\]

The middle bound uses $\sqrt{1001}>31$; the final comparison is
exact rational arithmetic in the evidence. A cap exhaustion fails
the finite classification. The estimate for larger sources does not
assume they reach one and covers arbitrarily late arrivals.

## A child with one extra terminal step

Take $t=16$ and put

\[
 n=2\cdot3^t-1=86093441,\qquad
 y=R_1(n)=4\cdot3^{t-1}-1=57395627,\qquad
 z=2^{t+1}-1.
\]

Both adaptive depths equal $L=t+1=17$. The $t$ exponent-one
inverse steps from $n$ end at $z$; the last $t-1$ of them start
at $y$. Also $z=4\bmod9$. Hence
$F_1(z)=E$ and the exponent-two child of $z$ has residue two
modulo three. Therefore

\[
 F_2(z)\ge(3/4)^s R=\rho R.                              \tag{3}
\]

All words of length $t-1$ at $y$ have total mass
$w^{t-1}B_{t-1}$, by its congruence to $-1\bmod3^{t-1}$.
The single all-one word has mass $w^{t-1}$ and ends at $z$.
Every other word has, in total, mass less than $w^{t-1}/5$
by (2). Extending one step costs at most $R$. Thus

\[
 \begin{aligned}
 F_t(y)&<w^{t-1}(E+R/5),\\
 F_{t+1}(y)&\ge w^{t-1}F_2(z),\\
 H_{t+1}(y)-H_t(y)
 &=\frac{F_{t+1}(y)-\gamma F_t(y)}{1-\gamma}.
 \end{aligned}                                         \tag{4}
\]

At $s=3/2$, exact square comparisons yield
$\rho>9/14$, $2<R<21/10$, $E<3/4$, and $\gamma<1$.
Consequently

\[
 F_2(z)-\gamma(E+R/5)
 >\frac97-\left(\frac34+\frac{21}{50}\right)
 =\frac{81}{700}>\frac1{10}.                            \tag{5}
\]

Equations (4)--(5) pay all terminal alternatives when estimating
the extra depth in the child; they do not replace it by a single
selected terminal path.

## The other incoming branches are smaller

For $1\le m\le t$, the mass at $n$ of length-$m$ inverse words
whose first exponent is not one equals

\[
 F_m(-1)-wF_{m-1}(-1)=w^m g_m\le h^m.                  \tag{6}
\]

This uses equality of the complete address laws through depth $t$.
At depth $t+1$, those words have mass at most $R h^t$.
The recursion $H_{t+1}=1+T_sH_t$ now gives

\[
 \begin{aligned}
 Q_t&:=H_{t+1}(n)-wH_t(y)\\
 &\le1+\sum_{m=1}^t h^m+\frac{R h^t}{1-\gamma}\\
 &<1+h^t\left(\frac{h}{h-1}+\frac{R}{1-\gamma}\right).
 \end{aligned}                                         \tag{7}
\]

All sums over exponents in (6)--(7) are complete. The terminal
factor $1/(1-\gamma)$ is retained.

Using (4)--(7),

\[
 wG(y)-G(n)
 >
 \frac{w^t}{10(1-\gamma)}
 -1-h^t\left(\frac{h}{h-1}+\frac{R}{1-\gamma}\right).
                                                               \tag{8}
\]

It remains to check that the right side is positive. The rational
bounds

\[
 w>\frac95,\quad 1-\gamma<\frac1{10},\quad
 \frac{19}{16}<h<\frac65,\quad R<\frac{21}{10}
\]

imply that its numerator after multiplication by $1-\gamma$
is greater than

\[
 \frac1{10}\left(\frac95\right)^{16}
 -\frac1{10}
 -\frac{41}{15}\left(\frac65\right)^{16}>0.              \tag{9}
\]

The last inequality is exact rational arithmetic. This proves the
claimed strict single-branch expansion at the stated positive
integer root outside $F$.

Finally, the exponent-one term of $T_{rs}(G^r)(n)/G(n)^r$
equals $(wG(y)/G(n))^r>1$ for every $r>0$. Every other term is
nonnegative, and convergence was proved above. This completes the
obstruction for all powers of this particular adaptive potential.
