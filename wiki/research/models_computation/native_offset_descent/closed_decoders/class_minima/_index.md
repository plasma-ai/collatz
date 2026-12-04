---
name: research/models_computation/native_offset_descent/closed_decoders/class_minima
title: "Proper-divisor minima and phase complexity"
desc: "Partial prime powers are necessary in a fixed-type exceptional set; a three-jump norm theorem supplies a restricted ordinary exclusion."
tags: []
sources: []
created: 2026-10-29T14:00:00Z
updated: 2026-10-29T14:11:15Z
---

# Proper-divisor minima and phase complexity

[[research/models_computation/native_offset_descent/closed_decoders/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/class_minima/evidence/_index|evidence/]]: Exact integer and rational checks; the prose states the infinite reductions and remaining limitations.

***

For a positive word of type (n,E), write D=2^E-3^n>1 and N for its
cycle numerator. Rotate to a greatest odd label N/D. For each divisor
g of D let Omega_g be the words of that type for which g divides N.
The height is the greatest odd label, equivalently the complete maximum
3N/D+1. These finite minimization domains include proper prime powers,
not just products of entire primary factors of D.

[[theory/models_computation/L9695_high_denominator_class_roots/_index|L9695's denominator preservation]]
explains the obstruction: an affine map whose coefficient denominators
are coprime to D cannot decrease below the minimum of the source's
class. More exactly, same-type integer affine conjugacy H(x)=a*x+b
with a>0 exists precisely when gcd(N_source,D) divides N_target.
Necessity follows from a*N_source=N_target modulo D; conversely solve
this congruence with a positive representative and set
b=(N_target-a*N_source)/D. Direct substitution gives
F_target H=H F_source. Intermediate native positivity and full-height
charges remain separate requirements for an actual decoder.

## A partial-primary minimum outside the unitary classes

At (n,E)=(19,33),

    D=7427673125=5^4*11884277,
    w=(2,2,2,1,2,3,1,1,2,2,2,1,2,2,2,1,2,2,1),
    N=33679264165, gcd(N,D)=5.

This word is the least-height member of Omega_5 and the sixth word
in the global height order. It is neither the global minimum nor the
second word and belongs to no nonempty class requiring an entire
primary factor. Nevertheless every lower word has numerator coprime
to five, so there is no lower same-type target through a D-coprime
coefficient ring. The tenth word has N=33923727025 and gcd(N,D)=25
and is the minimum of Omega_25. A fixed-type obstruction set containing
only full-primary minima therefore misses actual obstructions.

The [exact evidence](evidence/main.py) enumerates all greatest-phase
words with N<=B=33923727025: ten words, 74925 recursion nodes.
For a prefix of k letters, even count A and numerator C, the condition
that no phase exceeds the initial value is

    (2^A-3^k)*N >= D*C.

Every such prefix has 2^A>3^k; N<=B gives the necessary pruning
condition D*C<=B*(2^A-3^k). If r letters remain, positivity gives

    final numerator >=3^r*C+2^A*(3^r-2^r).

The recursion uses only these necessary bounds, all positive compositions
of the remaining exponent sum, and the final exact prefix inequalities.
Thus it omits no candidate below B. Each retained word is independently
replayed at its fixed point and compared with every phase. The [input
file](evidence/assets/partial_class_minimum.json) retains all ten exact
words and numerators. Smaller complete composition enumerations also
check the pruning method. This is a finite proof at author standing,
not an ordinary countercycle.

The proper exceptional set includes every nonempty Omega_g
with g|D and g<D, including g=1; it has at most tau(D)-1 minima.
The same minimization cannot be transferred to a multiple type without
changing its domain. On an ordinary source, the same-type question asks
again for an ordinary target. Neither this exceptional set nor computable
finite enumeration supplies the missing ordinary descent.

## Scope of local guards and of the phase exclusion

A guard can omit a rational minimum: at the certified type (19,33),
requiring an exponent three omits the global minimum, whose numerator
is 32590872997 and whose exponents are all one and two. This guard does not cover all
ordinary sources. Every use of a class-minimum obstruction owes an
actual inclusion proof for its selected source domain; there is no
blanket prohibition on local exclusion of minima.

For coprime (n,E), the critical-root identity is the reversed phase
orientation of
[[theory/models_computation/L9696_word_level_relations/_index|L9696's primitive word relation]].
Three jumps need not imply coprimality: the word (1,2,3,2,2,1,2)
has (n,E)=(7,13), N=11015, D=6005 and gcd(N,D)=5. Its raised
phase interval is [2,5). What does hold is the weaker conclusion
[[theory/models_computation/L9723_three_jump_exclusion/_index|L9723: D does not divide N for any three-jump positive word of coprime type]].
That theorem uses an odd norm bound and a published logarithm estimate;
it is author-recorded and does not force a general class minimum to
have three jumps. Noncoprime types and larger profiles remain open.
A finite witness of complexity 78 would refute bounds at most 77,
not all constant bounds; unbounded complexity needs another argument.

The P/Q grouped test also keeps its exact domain: n=5p+7q,
E=8p+11q, h|q and K_h=(2187^h-2048^h)/139. At p<=60,q<=47,
D>0 and 41E<65n, 241 applicable pairs include 48 with gcd(D,K_h)>1.
The native boundary coefficients in L9716/L9717 have denominators with
no prime factor outside two and three and supply no resonant conductor
prime. These arithmetic checks use actual gcds, not an order converse;
they force no grouped selector on an actual ordinary z.

All observations here are author-recorded. The least-complete-maximum
consumer in the
[[research/models_computation/native_offset_descent/closed_decoders/_index|closed-decoder sketch]]
still needs ordinary source coverage, positive nonterminal closure and
every height charge. The example only delimits its fixed-type exceptional
domain. No independent tier or universal obstruction is asserted.
