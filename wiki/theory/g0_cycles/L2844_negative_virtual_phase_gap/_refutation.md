---
name: theory/g0_cycles/L2844_negative_virtual_phase_gap/_refutation
desc: "A nearest virtual unit lattice point can have negative phase strictly between minus one and zero."
tags: []
sources: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T15:58:34Z
---

# theory/g0_cycles/L2844_negative_virtual_phase_gap/_refutation

***

Take $t=26$, $a=47$, $h=8$, and exact unit paths with starts
$x=1531$, $y=-5$ and endpoints $X=1$, $Y=-5$.
Their words are

```text
e=(1,2,1,2,1,3,1,4,1,3,3,2,2,4,1,1,2,3,4,2,2,2,2,2,2,2),
f=(1,2)^13.
```

Direct forward valuation gives $E=55$, $J=39$ and

$$S=1531-256\cdot5=251=256\cdot1-5,
\quad U_0=2811,\quad U_t=261.$$

Thus $DS=\rho(e)+256\rho(f)$ and

$$G=2^{47}\cdot261-3^{26}\cdot2811,
\qquad \xi=-\frac{793909427048091}{3287477735256421}\in(-1,0).$$

The canonical residue of $e$ is 1531; $|U_0|<2^{56}$ makes
it the nearest input representative to $S/2$. The full word has
no proper repeating block, and its absolute half heights vary.
These exact finite checks are in the evidence driver. The negative
half is the cycle $-5,-7,-5$, and the positive path reaches one
before the endpoint. Thus the example is not a positive-pair or
ordinary-full-source counterexample: its closing defect is $-6$,
its complementary lift count has $\kappa=-1$, and its full
candidate is $3187909141395059/143279354183657$.

The evidence also retains $(x,y,t)=(187,-5,16)$ and
$(36847,-17,56)$. The latter has

$$\xi=-\frac{37504661425639738178331876129423}
{1271344583310007118867014183421297}>-\frac3{100}.$$

No assertion that such phases accumulate at zero follows from
these finite witnesses. The positive-side exclusion remains
[[theory/g0_cycles/L2842_virtual_unit_phase_separation/_index|L2842's sign theorem]].

The witnesses can be constructed using a negative unit cycle rooted
at $-z$, with length $k$ and exponent sum $J_0$. Choose
$x=(z+1)2^h-z$. If its particular positive path reaches one after
$m$ steps of total $E_0$, append exponent-two steps and set

$$t=\frac{k(2h-E_0+2m)}{2k-J_0},\qquad
J=(J_0/k)t,\qquad a=J+h.$$

Require $t$ to be an integer multiple of $k$, $t\ge m$,
$2^h>z$ and $3^t<2^a<4^t$. Then the two endpoints are $1,-z$,
the half totals differ by $2h$, and both complementary sums equal
$2^h-z$. Each displayed positive path is verified for its finite
length; this recipe assumes no general termination theorem and
proves no infinite supply of admissible parameters.
