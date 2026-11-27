---
name: theory/g0_cycles/L8702_matched_congruence_consumer/_proof
desc: "Endpoint parity, cyclic telescoping, and matched congruences give the strengthened arithmetic consumers."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L8702_matched_congruence_consumer/_proof

For a segment with endpoint difference $\Delta_P$,
[[theory/g0_cycles/L8698_segment_content_consumer/_index|L8698]] gives
$g_P\mid\Delta_P$. The content is odd and the endpoints are odd,
so $h_P=\Delta_P/g_P$ is even. On a cyclic partition,
$\sum_P\Delta_P=0$, whence

$$H=\sum_P(1-g_P)h_P\in4\mathbb Z.$$

Both factors in each summand are even. Thus a nonzero individual
normalized difference has absolute value at least two, and a nonzero
partition sum has absolute value at least four. Closure is used only
for the telescoping assertion. This argument retains the actual $m,c$
and holds for transients at the individual-segment level.

Now use the four matching equations in the statement. Direct substitution
gives

$$
H_c=(Y-X)+\frac{\overline X-Y}{5}
 +(\overline Y-\overline X)+\frac{X-\overline Y}{13}
 =\frac{2(146Y-43X-17c)}{65}.
$$

Since $\overline X$ is odd, $X\equiv c+2\pmod4$; $Y$ is odd too.
It follows that $B_c=146Y-43X-17c$ is divisible by four. The actual
incoming equations with odd exponents give
$X\equiv Y\equiv2c\pmod3$, so $3\mid B_c$.

The two segment divisibilities imply

$$X\equiv2Y+c\pmod5,\qquad X\equiv4Y-c\pmod{13}.$$

Substitution in $B_c$ gives $60(Y-c)$ modulo five and
$-26(Y-c)$ modulo thirteen. Thus $5\mid B_c$ and $13\mid B_c$.
The integers $12,5,13$ are pairwise coprime, proving $780\mid B_c$.
The displayed expression for $H_c$ then gives $24\mid H_c$.
No unconstrained coefficients or independent endpoint lifts enter.

These congruences alone cannot remove zero. At $c=1$, take

$$X=146t+3,\qquad Y=43t+1,\qquad t\equiv4\pmod6,\quad t>0.$$

They are positive odd values satisfying all the displayed residue
conditions and $B_1=0$. For $t=4$ the four values are
$(587,173,293,691)$. This is a local arithmetic example; no connected
cycle with those four values is asserted.

For a rational unit source with reduced common denominator $q$, scaling
its actual values by $q$ gives forcing $q$. The matched expression is
$B_q=146n_Y-43n_X-17q=qB_1$ and each content must be recomputed as
$\gcd(qC_P,2^s-3^r)$. The same proof applies to that integer source
with its full forcing. Retaining the unit constant after scaling would
apply a different, invalid equation.
