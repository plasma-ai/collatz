---
name: theory/models_computation/tao_power_rate/L14066_input_residues_of_biased_parity_words
desc: |
  Bound concentration of the input modulo odd numbers
  under biased parities, also on positive bridges.
tags: []
sources: []
id: L14066
statement: |
  Fix 0<p<1 and prescribe any k leading parity bits.
  Append m independent bits of bias p with n=k+m,
  m>=c n for fixed c>0. Let x in [0,2^n) realize the
  word. At p=log_3 2 one may condition the appended
  walk (log_2 3 times its odd count minus elapsed time)
  to stay nonnegative, optionally ending at any attainable
  z in [0,C sqrt m], C fixed. For odd M with g=log_2 M
  tending to infinity and g=o(n), every set of at most
  M^(1-delta) input residues has probability at most
  M^(-eta) eventually, for fixed delta>0 and some eta>0.
  For nonzero integral a with log(M |a|)=o(n), the phase
  of a times the least residue of x/M modulo 2^n divided
  by 2^n has vanishing first Fourier coefficient.
  For fixed odd M, x mod M and x/2^n converge jointly
  to independent uniform laws. Assume the finite-place
  rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13839, L14061]
created: 2026-12-17T17:32:18Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14066_input_residues_of_biased_parity_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14066_input_residues_of_biased_parity_words/_proof|_proof]]: Select separated blocks before reading their bits. Use adjacent swaps for fixed moduli.

***

Use $T(x)=x/2$ on the evens and $(3x+1)/2$ on the odds.
Read parities at departure and $[u]_v$ as the least nonnegative
residue. Assume the finite-place rational Subspace Theorem.

Use binary logs, $\theta=\log 3$, $\alpha=1/\theta$. Fix $0<p<1$.
Take any fixed initial string of $k$ binary shortcut parities followed
by $m$ independent bits of bias $p$, where $n=k+m$ and $m\ge c n$ for fixed $c>0$.
The initial string may vary with $n$. Read $x$ as the least residue
modulo $2^n$ giving these parities. For $p=\alpha$ we may additionally
condition the appended word on
$$
 Y_i=\theta J'_i-i\ge0\quad(0\le i\le m)
$$
and optionally on any attainable $Y_m=z\in[0,C\sqrt m]$, with $C$
fixed. Here $J'_i$ counts appended ones through $i$ bits.

For odd $M$ with $g=\log M\to\infty$, $g=o(n)$, and any fixed
$\delta>0$, every set of at most $2^{(1-\delta)g}$ residues modulo
$M$ has probability $2^{-\Omega(g)}$ or less under $x\bmod M$.
The exponent can depend on the fixed parameters. Equivalently on
every event of probability $2^{-o(g)}$ the output entropy is
$g-o(g)$ bits.

For all three laws,
let $M$ be odd positive and $a\ne0$ an integer with
$\log(M|a|)=o(n)$. Then
$$
       \mathbb E \exp(2\pi i a V)=o(1),\qquad
 V= [M^{-1}x]_{2^n}/2^n.
$$
The inverse is at two. For fixed $M$ this gives joint convergence of
$x\bmod M$ and $x/2^n$ to independent uniform laws, since
$x/2^n=\{MV\}$ and $x\equiv-2^n\lfloor MV\rfloor\bmod M$.
There are only finitely many permutations to consider. No total
variation assertion at growing $M$ follows from mode decay alone.

## Roadmap

Decay at individual frequencies does not settle total variation
for growing moduli.
