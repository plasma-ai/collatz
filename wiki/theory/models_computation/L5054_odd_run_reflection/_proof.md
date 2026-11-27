---
name: theory/models_computation/L5054_odd_run_reflection/_proof
desc: Explicit odd-run formulas and guarded inverse replay prove the reflection and its peak-potential identities.
tags: []
sources: []
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# theory/models_computation/L5054_odd_run_reflection/_proof

***

For odd $x$, $S(x)+1=3(x+1)/2$. Consequently, if
$n+1=2^h q$ with $q$ odd, then

$$S^j(n)=3^j2^{h-j}q-1\quad(0\leq j\leq h).$$

The indices are odd before $j=h$, increase strictly, and end at the even
peak $Y=3^h q-1$.

If $Y\equiv2\pmod4$, put $w=S(Y)=(Y-2)/4$. Then
$w=3(3^{h-1}q-1)/4$ is divisible by 3. The guarded inverse $U$ gives
$U(w)=3^{h-1}q-1$. For $0\leq j\leq h-1$, successive inverse values are

$$V^jU(w)=2^j3^{h-1-j}q-1.$$

Before each $V$ the exponent of 3 is positive, so its input is
$2\pmod3$ and the guard holds. At $j=h-1$ the endpoint is
$2^{h-1}q-1=(n-1)/2$. Moreover $U(w)\equiv0\pmod4$, whereas $Y$ entered
$w$ through the other even branch, so the first inverse step does not
retrace. Every inverse value is at most $Y$, proving the maximum claim.
For $n=1$, the endpoint is 0 and the valid inverse $U(0)=0$ causes no
exception.

If $Y\equiv0\pmod4$, the odd index $2n+1$ has odd-run length $h+1$,
the same odd factor $q$, and peak $3Y+2\equiv2\pmod4$. The next images
of the two peaks agree:

$$S^{h+2}(2n+1)=\frac{3Y}{4}=S^{h+1}(n).$$

Finally, $v_2(S(x)+1)=v_2(x+1)-1$ for odd $x$, which proves
$\Psi(S(x))=\Psi(x)$. Also
$v_2((n-1)/2+1)=h-1$, giving the stated factor-three identity.

All indices are individual integers. The forward odd run writes the
factors of 3 that enable the inverse $V$ steps; no distributional or
2-adic limiting assertion supplies an inverse guard.

For comparison in the original shortcut coordinate, let $g=v_2(x+1)$.
If $T^g(x)\equiv2\pmod4$, then
$T^{g+2}(x)=T^{g+3}(2x+1)$. Indeed the two odd-run peaks are $Y$ and
$3Y+2$; the even-then-odd steps from $Y=4a+2$ and two even halvings
from $3Y+2=12a+8$ both end at $3a+2$. This includes $g=0$.
The native minus and multiplier-5 basins fail this literal plus-map
identity at the witnesses in the linked research evidence. Thus the
argument does not erase their nonzero indicators.
