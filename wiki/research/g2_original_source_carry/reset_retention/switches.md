---
name: research/g2_original_source_carry/reset_retention/switches
title: Exact switch regeneration and the missing original-source factor
desc: The full cofactor has an exact binary logarithm law and summable input corrections; neither supplies an escape or the whole paid-source envelope.
tags: []
sources: []
created: 2026-10-29T13:31:21Z
updated: 2026-10-29T13:31:21Z
---

# Exact switch regeneration and the missing original-source factor

***

The [[research/g2_original_source_carry/original_arithmetic/switches|primitive switch derivation]]
uses $F_i(z)=(Pz+c_i)/Q$, $P=3^o$, $Q=2^b$, $d=P-Q$,
$B=c_1-c_0$ and $v=v_2(B)<b$.
A switchable run starts with $A_i(z)=dz+c_i=2^{b\ell+v}u$ and
ends with the other form $2^v(P^\ell u+\delta)$, where
$\delta=(c_{1-i}-c_i)/2^v$ is odd. Keep the complete guard

$$
2^{b\ell+v}u=c_i\pmod d
$$

and positivity of the recovered ordinary $z$. Put
$K=v_2(P^\ell u+\delta)$. The next form has valuation $v+K$,
not $K$. It may allow a constant run even when it cannot switch again.
A further switch requires $K$ to be a positive multiple of $b$;
then $\ell'=K/b$ and $u'=(P^\ell u+\delta)/2^K$.

## Exact binary logarithm form

The continuous map $\mu\mapsto3^\mu$ is a bijection from
$\mathbb Z_2$ to the units congruent to one or three modulo eight.
This follows directly from the order $2^{k-2}$ of three modulo
$2^k$ and compatibility of its powers; no logarithmic estimate is
being imported. Set $w=-u/\delta$ as a binary unit.

If $w=1$ or $3\pmod8$, let $3^\mu=w$ and $x=o\ell+\mu$.
Then $P^\ell u+\delta=\delta(1-3^x)$, so

$$
K=\begin{cases}1,&x\text{ odd},\\2+v_2(x),&x\text{ even}.
\end{cases}
$$

The even case follows by the binomial lifting formula, first on
integers and then by continuity. If $w=5$ or $7\pmod8$, choose
$3^{\mu'}=-w$. For $x'=o\ell+\mu'$ the corresponding expression
is $\delta(1+3^{x'})$, giving $K=2$ for odd $x'$ and $K=1$ for
even $x'$. Zero expressions must be excluded or treated as infinite
runs; in the three positive alphabets the actual switched form is
positive, hence nonzero.

For a further switch in $B_{9/8}$ the first case requires
$v_2(2\ell+\mu)\in\{1,4,7,\ldots\}$; GE_bin requires
$v_2(5\ell+\mu)\in\{5,12,19,\ldots\}$; $B_{2187/2048}$ requires
$v_2(7\ell+\mu)\in\{9,20,31,\ldots\}$.

This is an exact reformulation, not an exit theorem or a lower bound
on the least integer $\ell$ approximating a fixed binary logarithm.
Extra zero digits are the missing quantitative input. No estimate from
unread results on linear forms in logarithms is used. Knowing the full
state law also does not forbid a rank or credit inequality on that state.
[[theory/g2_divergence/L11549_unbounded_finite_zero_lifts/_index|The fixed-first-cofactor families]]
defeat uniform horizons, but not a theorem depending on the full original.

## What is summable and what remains missing

[[theory/g2_divergence/L11556_input_switch_correction/_index|L11556 proves]]

$$
\sum_{\rm switches}\frac{|\delta|}{P^\ell u}
\le\frac{|B|Q}{d^2z_0}.
$$

The full positive input cofactor and its actual run exponent are
essential to this estimate. In GE, every cofactor after its first
switch has exact ternary order two: $243^\ell u\pm9$ has that
order and division by a power of two preserves it. With $u=9w$,

$$
128^{\ell'}w'=243^\ell w\pm1,\qquad 3\nmid w'.
$$

This cancellation does not remove the run exponent or the modulo
$115$ ordinary-origin guard. It bounds neither count defect nor
the gains of a separate originally paid source.

For such a source $m$, its entire shifted completion includes
every even-step deposit $1/(2G_m(j+1))$. Writing
$1/G_m=(G_n/G_m)/G_n$ exposes the changing ratio absent from the
input correction theorem. Equating the two envelopes is false;
an inequality paying this ratio under the complete minimum is unknown.

## Native original tests

For each alphabet the constant first-cofactor inputs are
$Z_0=(AQ^N-c_0)/(P-Q)$ with the following data:

| Alphabet | Base $N_0$ | $A$ | Tested $N$ |
| --- | --- | --- | --- |
| $B_{9/8}$ | 2 | 30 | 2,4,8 |
| GE_bin | 88 | 4772 | 88,176,352 |
| $B_{2187/2048}$ | 276 | 231296 | 276,552,1104 |

Every native input word, maximal run, cofactor, full guard and correction
bound is checked. On the GE families the first cofactor is always $1193$.
The six cofactor-bank originals with $k=1,2,3,4,8,16$ are the same
Mersenne integers for all three tested $N$; they reach the cycle $1,2$
by native clock $144$. Each passes finite whole credit, but its
completion later diverges. The input/source gain-ratio bit differences
reach about $840$ at $N=352$. These inputs have complete $D=6$ and
already have a forward $J_9$ drop at clock three.

The prescribed shifted GE original
$1990154519345679494715849384$ follows code $1001101011000100$,
has complete input $D=9$ and no forward price drop in that word.
Nevertheless its shifted ternary order is three: the native input is
two modulo three, with the cheaper literal odd ancestor
$8Z_0/27-1$ of price ratio $(2/3^9)^3$. It cannot be a complete
minimum of $S$. Its selected six sources reach the cycle by clock $115$.

The retained $736$-bit shifted original in
`run_clearing/evidence/assets/original_bank.json` has depth two,
shifted ternary order zero, complete $D=6$ and no forward price drop
through its $741$-step guarded word. Its same six Mersenne sources
reach the cycle by native clock $144$, and all pass finite whole credit.
No entire ancestor or complete-minimum premise is inferred from that
forward floor.

These are exact ordinary-source stress tests. No all-positive exclusion
of any of the three alphabets has been obtained.

## Completed-coordinate identity, with all hypotheses retained

For an ordinary unshifted source $x$ with gain $G_x(t)$, define
$C_x(t)=x_t/G_x(t)=x_0+\sum_{s<t,\,x_s\ {\rm odd}}2^s/3^{O_x(s)+1}$.
Assume both $C_x(\infty)$ and $C_y(\infty)$ are finite, and set
$\tau_x(t)=G_x(t)(C_x(\infty)-C_x(t))$, and likewise for $y$.
Then direct substitution gives the exact identity

$$
b_t=G_y(t)(C_y(\infty)-a_0C_x(\infty))
       +a_t\tau_x(t)-\tau_y(t).
$$

If additionally $a_t$, $\tau_x(t)$ and $\tau_y(t)$ are bounded and
$G_y(t)\to\infty$, bounded $b_t$ is equivalent to
$C_y(\infty)=a_0C_x(\infty)$. A rational ratio alone supplies none
of these additional bounds. This identity does not exhaust possible
infinite-state estimates or prove that every supplier must be finite-state.

Native signed and quinary cycles are replayed. The switch identities
themselves have analogues in other multipliers; the claimed input estimate
is not used to exclude those maps. The source-conditioned whole-envelope
and same-source complete-depth requirements remain separate open inputs.
