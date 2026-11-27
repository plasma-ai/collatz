---
name: theory/g2_divergence/L4552_bounded_zero_relocation_transport/_proof
title: "Divergence and H2 transport under bounded ordered zero relocation \u2014 proof"
desc: "Exact argument and limitations of L4552."
tags: []
sources: []
created: 2026-10-26T18:40:00Z
updated: 2026-10-26T18:40:00Z
---

# Divergence and H2 transport under bounded ordered zero relocation — proof

***

Every positive ordinary orbit has infinitely many zeros: a positive
integer $x$ has exactly $v_2(x+1)$ consecutive odd steps. Its depth is
therefore the distance to the next zero of the parity tape.

Let $a_j$ be the first input zero at or after $t+C$. Then
$a_j=t+C+d_x(t+C)$, and $b_j\ge a_j-C\ge t$. The next output zero
at or after $t$ is no later than $b_j$. It follows that

$$d_y(t)\le b_j-t\le d_x(t+C)+2C.$$

Apply this at $t+s$, multiply by three and subtract $2s$, then maximize:

$$D_y(t)\le D_x(t+C)+6C.$$

Interchanging the tapes proves both reverse bounds.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]]
states that these envelopes are finite and that H2 is equivalent to
$\liminf D_t<\infty$. A finite shift does not change a limit inferior,
so the bounds prove H2 equivalence.

The numbers of zeros in any common prefix differ by at most $C$.
Indeed, every unmatched zero must have its partner within $C$ positions
of the prefix boundary, and there is at most one zero at each position.
The odd counts consequently differ by at most $C$.
[[theory/g2_divergence/L4550_positive_bank_divergence_transport/_index|L4550]]
gives divergence equivalence without a real-series convergence premise.
After removing finite prefixes or allowing one fixed ordinal offset,
the same local depth argument holds at all sufficiently large times;
the prefix-count bound merely gains a fixed finite constant.

## The source is still an arithmetic obligation

For zero positions $a_j$ indexed from zero, the original source in
$z=x+1$ coordinates is exactly

$$n+1=-\sum_{j\ge0}3^j(2/3)^{a_j}\quad\hbox{in }\mathbb Z_2.$$

To see this, bit one sends $z$ to $3z/2$, while bit zero sends it to
$(z+1)/2$. At a zero at time $a_j$, precisely $a_j-j$ earlier bits
are one. Its inverse affine deposit is therefore
$2^{a_j}/3^{a_j-j}=3^j(2/3)^{a_j}$. The final inverse term tends to
zero two-adically for an ordinary integer orbit; the same inverse-word
formula defines the unique two-adic source of a formal tape. The series
converges since its term valuations $a_j$ tend to infinity.

Choosing relocated zeros $b_j$ does not prove that their source is an
ordinary positive integer, let alone one smaller than $n$. Odd
congruences of partial sums cannot be passed through a two-adic limit.
The B phase code of L4500 is a positive example: each zero moves zero
or two positions, and its separate source formulas pay integrality.

The divergence comparison alone also works for $5x+1$. The H2 consumer
here invokes the ternary depth identity and L4506's ternary growth
bound, which uses $27<32$. No cousin-map exclusion follows from a
transport theorem with its output-supply premise left open.
