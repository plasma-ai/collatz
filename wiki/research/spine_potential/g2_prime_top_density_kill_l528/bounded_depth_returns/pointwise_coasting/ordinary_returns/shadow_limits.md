---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/shadow_limits
title: "Binary shadow restrictions do not force the ordinary return"
desc: "The integral ceiling coordinate needs one block of entry; switch span and overlap counterexamples identify missing source-sensitive input without claiming ordinary GE exclusion."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Binary shadow restrictions do not force the ordinary return

***

These author-recorded arguments test possible suppliers for the
[actual growing return](growing_return.md). They do not assume a
theorem about nonperiodic ordinary ceiling orbits.

## The integral coordinate and its entry condition

Use $\varepsilon=0$ for $M_1=1110110$ and 1 for
$M_0=1101110$. Their input map is

$$
128x'=243x+251+36\varepsilon.
$$

The coordinate $y=(115x+251)/36$ is not integral at every legal
first block; $x=39$ is a counterexample. After one block the
endpoint is 4 modulo 9. If another GE block follows, its first
two ones give $x\equiv3\pmod4$. Thus $x\equiv31\pmod{36}$,
and from that entry onward

$$
y>0,\quad y\equiv106\pmod{115},\qquad
128y'=243y+115\varepsilon.                       \tag{1}
$$

The legal residues are $y\equiv0,-1\pmod{128}$, respectively.
Equation (1) then equals $U(y)=\lceil243y/128\rceil$.
Conversely a positive infinite path of this map restricted to
those two residues in the fixed coset 106 modulo 115 gives
positive integers $x=(36y-251)/115$ and the literal GE blocks.
Discarding the first block proves this exclusion equivalence; it
does not authorize re-pricing an original at a later cut.

The same dictionary gives the exact predecessor when it exists:
$y$ has a positive GE predecessor precisely when
$y\equiv0,-1\pmod{243}$, and that predecessor is
$\lfloor128y/243\rfloor$. In the two cases write $y=243M$
or $243M-1$; its predecessor is $128M$ or $128M-1$.
After one transition the actual $y$ therefore obeys both the
modulo-243 condition from its preceding digit and the modulo-128
condition from its next digit. The corresponding $x$ residues
modulo 243 are 76 and 175. This gives four residue classes modulo
31104 for an interior GE state. Backward positive chains terminate
by strict decrease; no infinite backward chain is an assumption
about a forward source.

For general $p>q$, the recurrence
$qy_{j+1}=py_j+(p-q)\varepsilon_j$ has a real shadow

$$
\phi_j=(1-q/p)\sum_{k\ge0}\varepsilon_{j+k}(q/p)^k,\qquad
e_j=(\phi_j-\varepsilon_j)/q.
$$

[[theory/g2_divergence/L9347_binary_shadow_span/_index|L9347 forces the error span to be at least 2/(p+q) whenever both symbols recur]].
For GE this is $2/371>1/243$. Since all errors lie in
$(-1/243,1/243)$, even a rotated circle arc of width $1/243$
cannot contain the late errors: an arc joining its two signs
through the complement would have width at least $1-2/243$.
The claimed critical-width subsystem is therefore empty among
switching shadows. Proving ordinary sources enter that subsystem
would itself exclude them; no such integer-sensitive forcing is held.

Nor can directional switch frequencies supply it. For a finite
binary string,

$$
N_{01}-N_{10}=\varepsilon_N-\varepsilon_0.
$$

Both switch counts differ by at most one, independently of the source.
An argument forcing only an imbalance cannot prove an eventual
width restriction. Infinite switches of zero frequency still satisfy
L9347.

## The finer coset gives two separated pieces

For the hypothetical integer GE path set
$M_j=(y_j+\varepsilon_j)/128$. Since $128\equiv13\pmod{115}$
and $13^{-1}\equiv62\pmod{115}$,

$$
M_j=115K_j+17+62\varepsilon_j,\qquad K_j\in\mathbb Z.
$$

With $C=\lim_j(128/243)^j y_j$, the real value
$v_j=(C/14720)(243/128)^j$ satisfies

$$
v_j=K_j+\frac{17+62\varepsilon_j}{115}+\frac{e_j}{115}.
$$

Its fractional part lies in

$$
P_0=(17/115,\ 17/115+1/27945),\quad
P_1=(79/115-1/27945,\ 79/115),
$$

according to the digit. The $M$ recurrence gives

$$
128K_{j+1}=243K_j+17+131\varepsilon_j-69\varepsilon_{j+1}.
$$

Thus in
$\{v_{j+1}\}=\{(243/128)\{v_j\}+b_j/128\}$, the shifts
$b_j=243K_j\bmod128$ are respectively 111,52,108,49 for
transitions 00,01,10,11. These identities retain the fine coset
information; the original quotient $K_j$ is still constrained by
the integer path. Small total length of the two separated pieces
does not place them in one critical-width arc. Treating their
branch choices as a free real system discards the missing ordinary
source restriction.

## Avoiding the overlap does not imply low complexity

Put $\beta=128/243$ and $\alpha=1-\beta$. The real branches
$\phi=\alpha\varepsilon+\beta\phi'$ overlap on $[\alpha,\beta]$.
Any infinite concatenation of 01 and 10 has no 000 or 111.
A suffix starting with 0 begins 00, 010 or 0110. Even allowing
an arbitrary remaining real tail in $[0,1]$, its value is at most

$$
\beta^2,\qquad \alpha\beta+\beta^3,\qquad
\beta-\beta^3+\beta^4,
$$

respectively. Each is strictly below $\alpha$. Complementation
puts every suffix starting with 1 strictly above $\beta$.
Thus every such real word avoids the overlap.

Choose a binary sequence containing every finite binary factor
and encode its digits by $0\mapsto01$, $1\mapsto10$.
It has at least $2^k$ distinct factors of length $2k$, since
the encoded length-$k$ factors are distinct. Its real shadow
still avoids the overlap at every step. This disproves the
proposed real-symbolic implication to low complexity. It is not
an ordinary infinite integer counterexample.

## Fixed ordinary first tests and their quantifiers

Four explicit finite digit words are checked using one fixed
ordinary source for each word. Interval decisions include every
real continuation of that finite prefix.

| digit word | length | definitely inside overlap | definitely outside | undecided |
| --- | ---: | ---: | ---: | ---: |
| seed-1 binary word | 14 | 1 | 11 | 2 |
| alternating | 64 | 0 | 62 | 2 |
| Thue--Morse prefix | 128 | 0 | 126 | 2 |
| $(01111100)^8$ | 64 | 8 | 54 | 2 |

The first exact source is
$y_0=32427762486791772766922222452736$,
$x_0=10151299561082641909645217463463$.
The [evidence](evidence/_index.md) reconstructs the other originals
by their exact finite congruences, then replays their literal words.
These choices do not give an ordinary infinite continuation.

All four words begin with $M_1$. Applying
[[theory/g2_divergence/L9344_finite_postbit_ge_words/_index|L9344's post-bit realization]]
to each separately fixes $n=61\,2^{h+3}-1$ and its half-prefix.
Their prices are $(61,h+3)/(61,h+2)$.
After discarding the first two blocks, the overlap counts are
$(1,9,2)$, $(0,60,2)$, $(0,124,2)$ and $(7,53,2)$.
The exact exponents, obtained by modular lifting, have
89,442,891,443 bits. These enormous originals are specified by
their exponential formulas; their complete orbits are not expanded.
Different words generally require different fixed originals.

## Native controls and the failed inverse repair

The native branch data, in digit order 0,1, are:

| native map | multiplier | deposits | residues modulo 128 |
| --- | ---: | --- | --- |
| $3x+1$ | 243 | 251,287 | 39,91 |
| $3x-1$ | 243 | -251,-287 | 89,37 |
| $5x+1$ | 3125 | 1087,1187 | 93,9 |

The signed positive-correction coordinate is
$(115x-287)/36$, in coset 8 modulo 115 after its corresponding
integral entry. It is distinct from the signed floor coordinate
$(115x-251)/36$. For native five, the normalized correction is
2997, and its digit-one step is
$\lceil3125y/128\rceil+23$, so the positive-three ceiling rule
does not transfer. A geometric separation comparison with
$3125/128>2$ proves no quinary exit.

A locally cheaper inverse at a GE cut also fails original payment.
At input clock 6908 of $n=61\,2^{6897}-1$, the state $x$
has the genuine integer predecessor $z=(8x-5)/9$ with word 110.
Its current odd part is smaller than $x$'s, but has 10936 bits
and exceeds the original odd part 61; also $z>n$.
It is not a paid original. In fact both GE blocks end in 110,
so this inverse just recovers a state on the input's own past.

Another original-bank coupling gives a precise finite agreement,
not recurrence. For $n=2^d u-1$, $j=2^a\le d$ and a positive
prefix $m=2^{d-j}u-1$, the states at the ends of their respective
initial odd runs are $X=3^du-1$ and $Y=3^{d-j}u-1$.
They satisfy $X+1=3^j(Y+1)$ and

$$
v_2(X-Y)=
\begin{cases}
1,&a=0,\\
a+2,&a\ge1.
\end{cases}
$$

Successive squaring proves the valuation formula. While their
parities agree, each common step decreases that valuation by
exactly one, since its multiplier is an odd number divided by 2.
The certified common parity run therefore has exactly that finite
length. The first common even step also breaks the multiplicative
relation in the state-plus-one coordinate. No unbounded common
future follows from this short agreement.

## What would reopen the route

Neither critical width, switch-frequency bias, overlap avoidance
nor local inverse price supplies the unchanged minimum's return.
The missing input must retain ordinary integrality and original
payment, beyond properties shared by unrestricted real digit words.
No finite-future affine recoding or universal digit rank is claimed.
The [actual gate](growing_return.md) remains available if such
source-dependent information can force entry; these failures do
not prove that every intermediate construction is impossible.
