---
name: theory/g0_cycles/L2109_recursive_pair_nonintegrality/_proof
desc: "Four concatenations preserve a fixed 2/3-free cross-difference; two necessary divisibilities and an exact exponential tail eliminate all positive integer closures."
tags: []
sources: []
created: 2026-10-26T10:22:00Z
updated: 2026-10-26T10:22:00Z
---

# theory/g0_cycles/L2109_recursive_pair_nonintegrality/_proof

***

For a nonempty word $U$ over A and B write

$$F_U(Y)=\frac{p_UY+c_U}{q_U},\qquad
p_U=3^{v_U},\quad q_U=2^{u_U},\quad c_U\in\mathbb Z_{>0}.$$

If the word has $a_U$ occurrences of A and $b_U$ of B, then
$u_U=17a_U+16b_U$ and $v_U=12a_U+10b_U$. In particular
$u_U\le8v_U/5$. The coefficients are unreduced; this fixes the convention
throughout the argument. Chronological concatenation satisfies

$$p_{UV}=p_Vp_U,\quad q_{UV}=q_Vq_U,\quad
c_{UV}=p_Vc_U+q_Uc_V.$$

## The preserved cross-difference

Set $d_U=q_U-p_U$ and

$$\kappa(U,V)=c_Ud_V-c_Vd_U.$$

Direct expansion gives all four identities:

$$
\begin{aligned}
\kappa(U,UV)&=q_U\kappa(U,V),&
\kappa(U,VU)&=p_U\kappa(U,V),\\
\kappa(UV,V)&=p_V\kappa(U,V),&
\kappa(VU,V)&=q_V\kappa(U,V).
\end{aligned}
$$

For the initial pair,

$$\kappa(A,B)=31976931744=2^5 3^2 K,\qquad K=111031013,$$

and $\gcd(K,6)=1$. Induction therefore shows that every allowed pair has
$\kappa(U,V)=2^r3^sK$ for some nonnegative integers $r,s$. This is an
exact invariant, with no restriction on the signs of $d_U,d_V$.

## Two necessary divisibilities

Fix a resulting pair and abbreviate

$$F(Y)=\frac{pY+c}{q},\qquad G(Y)=\frac{sY+b}{r},\qquad
\kappa=c(r-s)-b(q-p).$$

Let $Y$ be a positive fixed point of $G^\ell\circ F^k$. Its positive
affine offset forces

$$D=q^kr^\ell-p^ks^\ell=2^u-3^v>0,
\qquad v=kv_U+\ell v_V.$$

Define the positive integers

$$E_k=\frac{p^k-q^k}{p-q},\qquad
H_\ell=\frac{r^\ell-s^\ell}{r-s}.$$

They are geometric sums; $p\ne q$ and $r\ne s$ because nontrivial positive
powers of two and three differ. Center first at G, then at F. Direct
substitution and iteration yield

$$D\bigl((r-s)Y-b\bigr)=s^\ell\kappa E_k,$$

$$D\bigl((q-p)Y-c\bigr)=-q^k\kappa H_\ell.$$

If $Y$ is an ordinary integer, both parentheses are integers.
Since $\gcd(D,6)=1$ and the cross-difference has the preserved form,

$$D\mid K E_k,\qquad D\mid K H_\ell. \tag{1}$$

This is where ordinary integrality of the same closed value is used.
Finite inverse lifts and rational closed words do not supply (1). In
particular an integer fixed point would imply

$$D\le K\min(E_k,H_\ell),\qquad D^2\le K^2E_kH_\ell. \tag{2}$$

## Uniform separation

The qualified L328 bound, applied to $u/v$, and $\log2>1/2$ give

$$D>\frac{3^v}{720v^{14}}. \tag{3}$$

As in the two-run calculation, this follows by putting
$\Lambda=u\log2-v\log3>0$ and using
$D=3^v(e^\Lambda-1)>3^v\Lambda$.

For every word, $u_U\le8v_U/5$ and $3^5<2^8$, so
$\max(p_U,q_U)\le2^{8v_U/5}$. Each positive geometric sum is strictly
less than the larger endpoint power, since its integer denominator has
absolute value at least one. Hence

$$E_kH_\ell<2^{8v/5}. \tag{4}$$

The exact comparison $3^{10}>2^3 5^5$ implies
$3^{2v}/2^{8v/5}>(5/2)^v$. Also, for all integer $v\ge240$,

$$\left(\frac52\right)^v>720^2K^2v^{28}. \tag{5}$$

The base and induction are the exact integer comparisons

$$5^{240}>720^2K^2 2^{240}240^{28},\qquad
5\cdot240^{28}>2\cdot241^{28}.$$

The ratio $(1+1/v)^{28}$ decreases with $v$, so the second comparison
propagates the first. Combining (3)--(5) gives
$D^2>K^2E_kH_\ell$ for $v\ge240$, contradicting (2).

There is no residual finite family. Let $a,b$ be the numbers of A and B
in the complete word $U^kV^\ell$. Every allowed pair contains at least one
A in its two components, so $a\ge1$. The exact bound $3^{12}>2^{19}$
and $D>0$ imply

$$12(17a+16b)>19(12a+10b),\qquad b>12a,$$

and therefore $v=12a+10b\ge132a+10$.
If $k,\ell\ge2$, then $a\ge2$ and $v\ge274$, already covered by (5).
Otherwise one of $E_k,H_\ell$ equals one, and (1) forces $D\mid K$.
But $v\ge142$, and the exact comparisons

$$3^{142}>720K142^{14},\qquad
3\cdot142^{14}>143^{14}$$

give $3^v>720Kv^{14}$ for all $v\ge142$. Equation (3) then gives
$D>K$, the final contradiction.

## Scope and controls

The theorem uses the actual positive unit-forcing macro coefficients,
their positive offsets, their powers of two and three, and their fixed
cross-difference. It is not a general theorem about affine contractions or
arbitrary multiplier maps. Changing the forcing or multiplier changes the
cross-difference and the numerical tail; negative source values do not
imply $D>0$. The sign, multiplier-five and forcing-59 controls therefore
do not meet its stated data. The rational L2108 counterword meets the
block grammar but not ordinary integrality, as the theorem permits.

The four allowed operations do not supply a decomposition of arbitrary
source words. Inserting a power of one block multiplies the cross-difference
by a geometric sum, not generally a power of two or three.
[[theory/g0_cycles/L2110_recursive_pair_coverage/_index|L2110]] retains a
primitive rational source outside even that enlarged grammar. This result
settles the numerator-saving and exception questions for the stated
recursive pairs; it does not prove source coverage or the global selector.
