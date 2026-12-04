---
name: theory/models_computation/pair_trace/L10721_native_prefix_plane_transport/_proof
desc: "Native prefix planes equal periodic-source certificates with exact backward content, forward departure phase and switch transport."
tags: []
sources: []
created: 2026-10-29T08:20:00Z
updated: 2026-10-29T08:20:00Z
---

# theory/models_computation/pair_trace/L10721_native_prefix_plane_transport/_proof

***

## Prefix-plane duality

For the stated families, the shortcut words are respectively
$110,101$; $1101110,1110110$; and $11110111000,11110110100$.
The word carries are $5,7$; $287,251$ in the listed order; and $2363,2491$.
All block endpoints and internal guards belong to the same positive m.

The affine composition is $C_k=P^dC_h+Q^h C_V$. Expanding the cross
product gives the formula in the statement. Since $\gcd(P^h,D)=1$ and
$\gcd(Q,D)=1$, the part of $\gcd(F,P^hD)$ supported on P divides
$P^h C_V$, and its part supported on D divides $C_V$ by the formula
for F. This proves equality of the pair and full three-coordinate
contents. The reduced plane is exactly the source certificate obtained
by repeating the segment V after prefix h.

The same proof applies to an expanding variable-parity shortcut segment,
using its actual $P_h,P_V,2^h,2^d$; $P_V>2^d$ ensures
$\gcd(P_h,P_V-2^d)=1$. No averaging of parity coefficients is allowed.

## Positive source rows and content reset

The affine identity and the next native step give

$$
a_nm+b_n=Q^n((P-Q)x_n+c_n)
       =Q^{n+1}(x_{n+1}-x_n)>0.
$$

Substituting $C_{n+1}=PC_n+Q^n c_n$ gives the claimed recurrence
for V and the same recurrence for b. The valuations of the alphabet
differences are $(\nu_3,\nu_2)=(0,1),(2,2),(0,7)$ respectively;
always $\nu_3<p$, $\nu_2<\ell$, and both carries are units at three.

At a switch j the formula
$b_j=Pb_{j-1}+Q^j(c_j-c_{j-1})$ has terms of different ternary
valuation, so $v_3(b_j)=\nu_3$. Each following equal carry adds p.
Before the first switch $b_n=P^n c_0$. Finally

$$
b_n\equiv Q^n c_n\pmod{P-Q},
$$

and both P and Q are units modulo $P-Q$. These facts give the exact gcd
in the statement. The preceding cross-product argument with d=1 shows
that the full cross product has content $Q^n\gcd(a_n,b_n)$: after
its displayed factor $Q^n$ is removed, the remaining three coordinates
are $(-b_n,P^n c_n,-a_n)$. Their gcd is exactly $\gcd(a_n,b_n)$.
In particular no factor is removed merely because it divides two
selected coordinates.

## Forward terminal phase and positive price

Hold the carry at its value c_n until its first departure k. The values
$w_r=(P-Q)x_r+c_n$ satisfy $Qw_{r+1}=Pw_r$ for $n\le r<k$.
At the departure,

$$
w_k=Q(x_{k+1}-x_k)+(c_n-c_k)
$$

has exact valuation $\nu_2<\ell$. Thus
$v_2(V_n)=\ell k+\nu_2$. The content is odd, so the same is true
after primitive reduction.

The periodic-continuation centre

$$
t_n=b_n/a_n=C_n/P^n+(Q/P)^n c_n/(P-Q)
$$

lies between $S_{\min}$ and $S_{\max}$ by its geometric positive
carry series. The primitive leading coefficient after switch j is
$P^j(P-Q)/(g(c_n)3^{\nu_3})$. Its positive integer source value is
at least $2^{\nu_2}Q^k$ and at most that coefficient times
$m+S_{\max}$. This proves the displayed price, retaining both the
backward ternary content and the forward within-block binary phase.

## Ordered transition and variation

Put $q=Q/P$. Direct subtraction gives the exact finite telescope

$$
t_{n+1}-t_n=q^{n+1}\frac{c_{n+1}-c_n}{P-Q},\qquad
t_H-t_0=\sum_{n<H}q^{n+1}\frac{c_{n+1}-c_n}{P-Q}.
$$

Within a constant-carry run the entire primitive plane is unchanged.
At a switch, [[theory/models_computation/pair_trace/L10720_fixed_source_plane_transitions/_index|L10720 supplies the integer transition through the shared row]]
and substitution of the two full contents yields

$$
t=\frac{(c_n-c_{n+1})P^n(P-Q)}{g_n g_{n+1}},\qquad
g_n=\gcd(a_n,b_n).
$$

The symbol t in this formula is the transition integer, distinct from
the real sequence $t_n$. In particular its source endpoints and both
denominator contents are explicit.

For every formal native tape, even without integer realization,

$$
\sum_{n\ge0}|t_{n+1}-t_n|
 \le \frac{\Delta}{P-Q}\frac{q}{1-q}.
$$

The quarter-weighted variation also has the rational majorant

$$
\sum_{n\ge0}(P/Q)^{n/4}|t_{n+1}-t_n|
\le \frac{\Delta}{P-Q}
       \frac{1+q+q^2+q^3}{1-q^3}.
$$

For the last inequality majorize the weight by
$(P/Q)^{\lfloor n/4\rfloor+1}$ and group n modulo four.
These bounds control real variation; they do not pay the growing
quarter-homogeneous fixed-cut contribution. Nor does a bound on each
constant-carry run bound the number of switches.

For the 3x-1 cycle the corresponding positive source form can be zero,
since its carry is negative. The nonvanishing step above is specific to
one positive integer history with positive carries.
