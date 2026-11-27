---
name: theory/models_computation/non_well_founded_loop_exclusion/L5386_transient_growth_correction_obstruction/_proof
desc: "Odd unit-residue comparisons force a constant correction limit and remove every cycle-visible margin."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5386_transient_growth_correction_obstruction/_proof

***

This proves
[[theory/models_computation/non_well_founded_loop_exclusion/L5386_transient_growth_correction_obstruction/_index|L5386]].
Write Phi for the shortcut Collatz map.

## The nondecaying calibration

For any function V, digit increments V(u_U(n))-V(n) telescope.
Every carry has the same numerical value on both sides, so these
increments have exact carries and leading boundaries. For the V in
the statement, the even dynamic difference is

    V(2n)-V(n) = lambda*3^(-D)*(2^D-1)*n^D

if n is divisible by three and zero otherwise. The odd difference is

    V(2n+1)-V(3n+2) = lambda*3^(-D)*(2n+1)^D

if n is congruent to one modulo three and zero otherwise. Thus V is
a weak interpretation, with all possible strict sources divisible by
three. For example, the native 5x+1 step 13 -> 33 defeats this same
numerical weak comparison when lambda>0: V(13)=0<V(33).

## The correction has a constant binary-prefix limit

Since V(1)=0, the canonical height can be written H(n)=V(n)+G(n),
where G(1)=0 and the two binary increments of G are q_F,q_T.
The finitely many proper rational functions give a bound
|q_F(n)|+|q_T(n)|<=C/n at every positive integer, with C enlarged
to cover the finitely many small values.

The construction in Section 4 of the
[[theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction/_proof|L5384 proof]]
therefore applies to G before any sign condition is used. The functions
G(floor(2^(k+s))) converge uniformly to a bounded right-continuous
circle function g, continuous outside a countable set, and

    g({log2 n})=G(n)+W(n),
    W(n)=sum_(j>=0) q_F(2^j*n), |W(n)|<=2C/n.             (1)

The full carry and leading hypotheses, by the normalization argument
in Section 1 of that proof, imply H(N)>=H(Phi(N)) for odd N>=3.
For N congruent to five modulo six, neither N nor Phi(N) is divisible
by three. Hence V vanishes at both ends and

    G(N)>=G((3N+1)/2).                                   (2)

These N have dense asymptotic binary logarithmic phases: for every
0<=s<1 and every sufficiently large k, choose N congruent to five
modulo six within six of 2^(k+s). At points where g is continuous
at both s and s+beta, beta=log2(3/2), (1) and (2) imply
g(s)>=g(s+beta). This holds almost everywhere. Integration makes it
equality almost everywhere, and the irrational-rotation Fourier argument
of L5384 makes g constant. Right continuity gives a constant gamma
everywhere, so

    G(n)=gamma-W(n) for every positive integer n.         (3)

The correction itself was not assumed weak on the integers divisible
by three; the argument used only the comparisons where V is zero.

## The two unit residues force a zero tail

If n is not divisible by three, the base even increment V(2n)-V(n)
vanishes. The weak even hypothesis therefore gives q_F(n)>=0 on
both unit residue classes. Let q_r, r=1,2, denote their proper
rational functions. If either is nonzero, its leading term is
d_r*n^(-s_r) with s_r>=1 and d_r>0, by nonnegativity at infinitely
many positive integers in that class.

Choose the least such exponent s, assigning d_r=0 to a zero function
or one with larger exponent. For n congruent to two modulo three,
the doubling residues alternate between two and one. Uniform remainder
bounds in the finite set give

    W(n)=K*n^(-s)+O(n^(-s-1)),
    K=sum_(j>=0) 2^(-j*s)*d_(2^(j+1) mod 3)>0.            (4)

Take u congruent to two modulo three. Both 2u+1 and 3u+2 are
congruent to two modulo three, and (2)--(3) require

    W(2u+1)<=W(3u+2).

Formula (4) strictly reverses this inequality for all sufficiently large
such u. Consequently q_1 and q_2 are both identically zero. Every
dyadic tail starting in a unit class is now zero. By (3), G, and hence
H, equals gamma on all positive integers not divisible by three.

## Consequence for cycles

Every positive integer cycle has an odd step. Its image (3N+1)/2 is
not divisible by three. From a number not divisible by three, neither
an even nor an odd shortcut step can enter the multiples of three.
Going around the cycle shows that every integer on it is a unit modulo
three. All its actual H comparisons are therefore equalities.

For an even source 2n the actual height difference is its local even
increment p_F(n). For an odd source 2n+1 the actual height difference
is at least p_T(n)-p_C(n)>=0, by normalization. Thus no local dynamic
comparison can be strict on a nonterminal positive cycle. This proves
the stated obstruction without classifying other growing residue heights.
