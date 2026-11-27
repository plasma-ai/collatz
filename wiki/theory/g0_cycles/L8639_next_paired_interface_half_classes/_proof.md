---
name: theory/g0_cycles/L8639_next_paired_interface_half_classes/_proof
desc: "The next actual first-one cuts exclude half a selected parameter branch while retaining unequal clocks and height."
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/g0_cycles/L8639_next_paired_interface_half_classes/_proof

***

## The actual interface and its next two cuts

Retain the variables in the statement. The
[[theory/g0_cycles/L8634_normalized_first_one_residue_cover/_index|normalized first-one equations]]
give

$$W=2+A_{\rm unit}v$$

at left time $j+1$, phase $O_1$, and, since
$V\equiv23\pmod{32}$ and $v\equiv25\pmod{32}$,
$v_2(v-V)=1$. The right's next allowed one gives

$$Z=2+\frac{9A_{\rm unit}G}{2}(v-V)$$

at time $16m+j+3$, also phase $O_1$.
Here $W\equiv11\pmod{32}$ and $Z\equiv11\pmod{16}$.
Any continuing three-row native suffix must therefore be $122$.
Applying that literal affine word yields

$$\overline W=\frac{77+27A_{\rm unit}v}{32},\qquad
\overline Z=\frac{154+243A_{\rm unit}G(v-V)}{64}.\tag{1}$$

Subtracting gives

$$\overline Z=\frac{9G}{2}\overline W+D,\qquad
D=\frac{154-693G-243A_{\rm unit}GV}{64}.\tag{2}$$

The left and right cut times are $j+4$ and $16m+j+6$.
Their division sums are $2j+6$ and $e+t+12$, respectively, so the
right division price is

$$Q=(e+t+12)-e-2j=7.\tag{3}$$

These are two actual asynchronous cuts of the original ordinary pair,
not a synchronous relation at a newly chosen small entrance.

## One further residue bit splits the parameter class

All congruences involving $V$ below are in the rationals with odd
denominator. Define $F_t=(3^{16\cdot2^t}-1)/2^{t+6}$.
The doubling identity gives
$F_{t+1}=F_t+2^{t+5}F_t^2$.
At $t=1$, $F_1\equiv61\pmod{64}$; for every $t\ge1$ the
increment is zero modulo64. The binomial expansion in odd $n$,
and $-15/17\equiv33\pmod{64}$, whose product with 61 is 29,
therefore give

$$V\equiv29n\pmod{64},\quad
A_{\rm unit}\equiv17+32a_0\pmod{64},\quad G\equiv1\pmod{64}.$$

Consequently the numerator of $D$ in (2) is
$32(a_0+b_0)\pmod{64}$.

If $a_0+b_0$ is even, $D$ is 2-adically integral. If both cuts
were odd integers, $2\overline Z=9G\overline W+2D$ would be both
even and odd in the 2-adic sense, a contradiction.
There is no assertion that $D$ is an ordinary integer: its odd
denominator is harmless for this parity contradiction.

If $a_0+b_0$ is odd, $v_2(D)=-1$.
The oddness conditions for the two cuts in (1) are exactly

$$v\equiv-45(27A_{\rm unit})^{-1}\pmod{64},\qquad
v\equiv V-90(243A_{\rm unit}G)^{-1}\pmod{128}.\tag{4}$$

The second reduces to the first precisely in this odd parameter
class, and both reduce to the prescribed $v\equiv25\pmod{32}$.
Because the shorter prefixes are already native at the interface,
oddness of the endpoint of the known word $122$ is equivalent
to its three divisions being exact native divisions. Thus (4) is
the complete coexistence condition for these prefixes.

## Price and ordinary scope

If the right fails before its proposed cut, its last accepted cut
has $Q\le7$. If the left fails earlier, it has run at most $j+4$
rows, so the right at the same time has the conservative
$Q\le8-e<2$. Since $e\ge147$, the
[[theory/g0_cycles/L8631_paired_first_one_division_budget/_index|first-one budget]]
gives confinement through whichever failure occurs first:
$11e-5Q>80$ in both cases.

The assumption $3\mid v$ supplies the actual positive crossing past:
$X_0=(4X-1)/3$ is positive odd, and with
$L_0=(3\cdot2^e-143)/17$,
$Y_0=2^eX_0+L_0$ has a native common two to the stated negative
entrance. Its debt is $e$ and $0<3L_0+1<2^e$.
Every equation uses this same $v$, the original height, and the
two literal cut times.

The exact replay checks 256 parameter pairs with
$a_0\in\{0,1,2,3,7,8,31,100\}$ and $b_0=0,\ldots,31$,
including $t=1601$. Exactly 128 permit coexistence.
Sixteen direct ordinary lifts at $t=1,n=3,35,67,99$ replay the
native words and both cuts; two coexist. The all-parameter result
comes from (1)--(4), not these samples.

The surviving odd class remains open after (2)--(4). One must force
a paid grammar exit or restore the actual synchronous state and prove
a height-priced safe return. The denominator two and time difference
$16m+2$ cannot be dropped, nor can an ordinary finite lift replace
the two half-conductors of a closed source.
