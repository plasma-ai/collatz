---
name: theory/g2_divergence/L9393_valuation_potential_obstruction/_proof
desc: "A complete paid prefix grows within the same valuation class; Chinese remainder conditions show that binary reserve and ternary valuation can vary independently."
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:24:48Z
---

# theory/g2_divergence/L9393_valuation_potential_obstruction/_proof

***

**Standing.** Author-recorded proof, tier 0.

Use
[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|L9390's exact return maps]].
Write $p=7153$, $C=194439$, $c=64813$. On the residue class
$z=ps+C$, $s>0$, the two guards and updates are

$$
\begin{array}{c|c}
z=0\pmod{2^{19}}&C_0(z)=3^{12}z/2^{19}\\
z=c\pmod{2^{20}}&C_1(z)=3^{13}(z-c)/2^{20}.
\end{array}
$$

Take $s_{\rm initial}=2373161742373568006$,
$n=18985293938988544047$ and $m=16612132196614976041$.
The same pair, with input shift three, reads three $1U/1V$ blocks.
All source values through comparison clock 60 exceed $n$.
After its first and second blocks the counters are respectively

$$
z=25810235167920566107437,\qquad
z'=39243556560158367743277.
$$

They satisfy $z'=C_1(z)>z$,
$v_2(z)=v_2(z')=0$ and $v_3(z)=v_3(z')=13$.
Both are again $c\bmod2^{20}$. Therefore for every real function
$f$ the asserted potential increases by exactly
$\log_2(z'/z)>0$. There are no intervening $C_0$ steps, so
acceleration between $C_1$ clocks does not remove the obstruction.

The exact input and full orbit are replayed in the
[shared evidence](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index.md).
The first original descent is clock 75; the complete pair cycle
starts at comparison clock 447 with period two and values
$\{1,2\}$. The full insertion maximum is six. This finite
counterexample needs no divergent-orbit assumption.

## Exact reserve arithmetic

Once a return has occurred, $3^{12}\mid z$. A $C_0$ step
subtracts nineteen from $v_2(z)$ and adds twelve to $v_3(z)$,
preserving its prime-to-six part. At a $C_1$ step, $3\mid z$
and $3\nmid c$, so

$$
v_3(C_1(z))=13,\qquad
v_2(C_1(z))=v_2(z-c)-20.
$$

In particular for consecutive $C_1$ clocks of ternary valuation
thirteen, the odd unit satisfies

$$
u'=\frac{3^{13}u-c}{2^{20}},\qquad
u'-u=\frac{545747u-64813}{2^{20}}>0
$$

for every positive integer $u$ meeting the guard. A compulsory
decrease of that unit is false.

For completeness the valuations can be varied independently in
finite paid prefixes. Given $a,\ell\ge0$, put
$v=13+12a$, $b=20+19\ell$ and choose the odd residue
$t=c3^{-(13+12\ell)}\bmod2^{20}$. The CRT conditions

$$
z=c+2^b t\pmod{2^{b+20}},\quad
z=u_0 3^v\pmod{3^{v+1}},\quad
z=C\pmod p
$$

are compatible. Here $u_0=1$ for even $a$ and $u_0=2$ for
odd $a$. The moduli are coprime: $p=7153$ is odd and prime
to three. A sufficiently large positive lift has the exact
valuations $v_3(z)=v$ and $v_2(z-c)=b$, and reads
$C_1C_0^\ell C_1$.

The earlier counter
$z_{\rm pre}=2^{20+19a}(z/3^v)+c$ is in the same $p$-class
and reads $C_1C_0^a$ into $z$. To check the class, use
$3^{12}=2^{19}\bmod p$ and $C=3c$. A sufficiently large
lift makes $z_{\rm pre}>C$; its parameter
$s_{\rm pre}=(z_{\rm pre}-C)/p$ is $2\bmod3$.
Thus the full finite code $1\,0^a\,1\,0^\ell\,1$ is paid by
one positive pair, and its first type-one block pays the original
floor by L9390's margin argument. Increasing $a$ or $\ell$
changes this initial payment. This is no infinite-source
construction and no statement about a grand-orbit minimum.

The first displayed paid pair already proves the claim. The CRT
family explains why adding the two valuations to height does not
recover the actual source guard. It leaves a residue-dependent
or full-unit invariant open.
