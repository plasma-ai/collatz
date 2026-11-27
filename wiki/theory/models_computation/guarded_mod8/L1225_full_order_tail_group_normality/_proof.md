---
name: theory/models_computation/guarded_mod8/L1225_full_order_tail_group_normality/_proof
desc: "Full-order prime rational tails become uniform after any fixed finite group and window decoration. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T23:53:22Z
updated: 2026-11-25T20:18:14Z
---

# theory/models_computation/guarded_mod8/L1225_full_order_tail_group_normality/_proof

Let G=<u,v> be fixed, with rho ranging over its unitary irreducibles.
Let w be the most-significant-first periodic tail of a nonzero rational
with odd denominator D. Repeat w until its digit-group product is the
identity, giving joint period T, and let s_i be the prefix group. A
decorated ell-window records (s_i,w_i...w_(i+ell-1)), cyclically.
Let delta_h bound the difference of each unlabelled h-window frequency
from 2^(-h). All constants below may depend on G and fixed ell.

## Correlation identity

Write s_(i+h)=s_i pi(w_i...w_(i+h-1)). The vector choice rho(s_i)^*y leaves a conjugation by s_i in the correlation; unweighted
window frequencies do not evaluate it. Use instead

    v_i=rho(s_i)y.

Then

    <v_i,v_(i+h)>=<y,rho(pi(window))y>,

so window frequencies DO determine the average correlation. Work over
a complete joint group/carry period, which can be a multiple of the
binary period. Apply the usual finite Hilbert-space averaging identity
and Cauchy-Schwarz to overlapping length-H sums; this gives the
van der Corput estimate with an O(H/T) cyclic-end correction.

For a non-length irreducible, Q=(U+V)/2 has spectral radius less than one.
Indeed a unit-modulus eigenvalue of this average forces Ux=Vx=zeta x;
irreducibility then makes it a one-dimensional length character. Thus
||Q^h||<=C kappa^h in every other irreducible. If every h-window has
frequency error at most delta_h, the corrected estimate is

    ||T^{-1} sum_i rho(s_i)||^2
      <= C_G/H + (C_G/H) sum_(h<H) 2^h delta_h + O_G(H/T).    (VK*)

To count a decorated bit, take v_i=1_[bit_i=e]rho(s_i)y. Under fair
windows its lag-h correlation matrix is
rho(g_e)Q^(h-1)/4 for h>=1. The same bound follows. Length characters
must be treated separately: the correlation is zeta^h/4, whose
triangularly weighted REAL sum is bounded for zeta!=1. This again gives
O_G(1/H), rather than falsely asserting contraction of length characters.
The trivial representation is the ordinary bit-frequency count. Fourier
inversion gives the decorated group frequencies.

For a fixed longer word instead of a bit, use its window indicator.
Overlapping lags cost O(ell/H); separated lags contain a power of Q.
The discrepancy term then uses delta_(h+ell) and 2^(h+ell), since the
two window indicators inspect that many digits. With fixed ell this
changes only the constants after substituting the uniform bound (FD).
The same method controls fixed-length window-decorated group counts.
It proves the needed conditional normality implication, not a supply of
walls satisfying its hypothesis.

## Elementary binary window bounds

Suppose D is prime, 2 has order D-1 modulo D, and the rational tail
numerator is nonzero modulo D. Reverse its binary division carry cycle.
The reversed normalized carries are precisely x/D, x=1,...,D-1, evolving
by doubling modulo one. A length-h binary window specifies a half-open
dyadic interval of length 2^(-h). The number of x/D in it differs from
(D-1)2^(-h) by at most two. Hence

    delta_h <= 2/(D-1).                                    (FD)

This is elementary lattice counting on Korobov's dyadic-window reading of the digits, credited on the card; at full order the window count needs no exponential-sum estimate. Choose H=floor((log_2 D)/2) in (VK*). For any fixed group,
decorated frequencies approach uniform with error O_G(1/sqrt(log D)).
The same holds for any fixed window length. This supplies the stated fixed-window group-normality estimate. Its use
in a killed-macro comparison additionally requires weighted truncation
and actual boundary relevance, as stated in L1226.

The unbounded-size supply of admissible depth-at-most-2 expanding walls
with this prime/full-order property is NOT proved. Neither is a
replacement estimate for the actual multiplicative cosets on arbitrary
composite denominators. This is the remaining arithmetic wall-supply input. Enlarging
a finite table, or knowing that each fixed dimension has finitely many
permutation pairs, does not prove this supply or the accepted-support
conditions for every value.
