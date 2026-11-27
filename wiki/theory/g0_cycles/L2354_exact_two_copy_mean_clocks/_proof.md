---
name: theory/g0_cycles/L2354_exact_two_copy_mean_clocks/_proof
desc: "Exact actual denominators, ternary valuations and the signed half-return root of two ordinary repeated rows. Exact argument and scope."
tags: []
sources: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2354_exact_two_copy_mean_clocks/_proof

***

Put $B=2^H$ and $C=f(B-1)$, with $f$ a positive odd integer. The
ordinary planes satisfy

$$
2^\alpha S'=3S+f(B+1),\qquad
2^\alpha W'=\epsilon(3W-C).
$$

A reversal has $\epsilon=-1$ and $\alpha>H$. The normalized sum word
is $\gamma^2$, with $\gamma$ of length $n$ and total $b$. The two
physical difference rows are separated by $n$ phases. There are an odd
number $s$ of columns where their flags differ. Group at these columns;
group $j$ has length $N_j$ and total $A_j$, and ends with different flags.
The interior flags agree. The row labels are carried physically; a turn
through $\gamma$ swaps them. Thus their difference changes sign at that
wrap, while their mean does not.

Write the first row's group map as

$$
F_j(w)=\frac{\eta_j3^{N_j}w+C r_j}{2^{A_j}},\qquad \eta_j\in\{-1,1\}.
$$

The second map is $-F_j$. Here $r_j$ is a signed integer affine
numerator, its absolute value is bounded by the unsigned word numerator
$\rho_j$, and $3\nmid r_j$: the last numerator term is a signed power
of two and every earlier term is divisible by three. The exact binary
spacing of L2350 makes

$$
U_j=\frac{W_j^{(0)}-W_j^{(1)}}{2^{A_j+1}}
$$

an odd integer. Setting $V_j=(W_j^{(0)}+W_j^{(1)})/2$ gives

$$
V_{j+1}=\eta_j3^{N_j}U_j,
$$

$$
2^{A_j+A_{j+1}}U_{j+1}
 =\eta_j\eta_{j-1}3^{N_j+N_{j-1}}U_{j-1}+C r_j.
\tag{1}
$$

These formulas include the physical-label swap. On identifying cuts
modulo $s$, its sign is absorbed into the corresponding coefficient.
The single skip-two cycle has gain $-3^{2n}/2^{2b}$: $s$ is odd,
so skip two visits every cut, and the full signed return has odd parity.
No absolute-value bound on its affine offset is asserted.

## Exact denominator

The full difference return makes the reduced denominator of $W/C$
odd and prime to three, and one affine step preserves it. Divide (1)
by $C$. Its constant is integral and its two coefficients are units
at each odd prime other than three. Thus the reduced denominator of
$U_j/C$ is invariant along the skip-two cycle. The incoming formula
for $V_j$ gives it the same denominator, say $d_U$.

At each cut

$$
W_j^{(0)}=V_j+2^{A_j}U_j,\qquad
W_j^{(1)}=V_j-2^{A_j}U_j.
$$

If a prime in $d_U$ cancelled from both expressions, it would cancel
from $2^{A_j+1}U_j/C$, which is impossible. The two actual $W/C$
denominators are equal, so neither expression can lose that prime.
The same argument at each prime power proves $d_U=d$. A common affine
mean step has unit slope and integral constant after division by $C$,
so it preserves this exact denominator as well.

Because $d\mid C$, put $g=C/d$, $u_j=U_j/g$ and $v_j=V_j/g$.
These are integers prime to $d$. Dividing (1) by $g$ and reducing
modulo three shows $3\nmid u_j$, since $3\nmid d r_j$. Consequently

$$
\nu_3(v_j)=N_{j-1},\quad
\nu_3(U_j)=\nu_3(C),\quad
\nu_3(V_j)=\nu_3(C)+N_{j-1}.
$$

After the first common letter the normalized mean is a ternary unit,
since its numerator is $\pm(3v-d)$.

## The actual root and the Gaussian norm

Put $X=2^b$, $Y=3^n$ and $M=X^2+Y^2$. Compose each half as
$(p_iYW+C R_i)/X$. Odd total reversal parity gives $p_0p_1=-1$.
Solving the two return equations yields

$$
\frac{W_0}{C}=\frac{XR_1+p_1YR_0}{M},\qquad
\frac{W_n}{C}=\frac{XR_0+p_0YR_1}{M}.
\tag{2}
$$

The cross terms cancel on squaring and adding, proving

$$
M(W_0^2+W_n^2)=C^2(R_0^2+R_1^2).
$$

At any cut let $w_i=W_j^{(i)}/g$. They are units modulo $d$ and the
actual half map gives

$$
r_j=w_1w_0^{-1}=\epsilon_j3^n2^{-b}\pmod d,\qquad r_j^2=-1.
$$

Using $w_0=v_j+2^{A_j}u_j$ and $w_1=v_j-2^{A_j}u_j$ gives

$$
u_j=-r_j2^{-A_j}v_j\pmod d,
$$

because $1\pm r_j$ are units at every odd prime of $d$ and
$(1-r_j)/(1+r_j)=-r_j$. Common flags preserve the ratio; different
flags negate it. The norm identity alone does not orient all Gaussian
conductor factors or supply the ordinary sum conductor.

The evidence reconstructs 400 complete primitive changed-forcing sources,
680 cut spacings, 3197 mean phases and 2517 interior ternary units.
These are identity checks. The proof retains one ordinary source and
its full return; rational closure or a finite window does not replace it.
