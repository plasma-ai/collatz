---
name: theory/g0_cycles/L10816_admitted_cyclic_span_separation/_proof
desc: "A monic factor restricts all rational source rotations; a complete two-residue join proves an exact separating facet."
tags: []
sources: []
created: 2026-10-28T23:49:45Z
updated: 2026-10-28T23:49:45Z
---

# theory/g0_cycles/L10816_admitted_cyclic_span_separation/_proof

***

All finite inputs and checks are retained under
`wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/evidence/`.
The source and spectral data are in `assets/source_module_inputs.json`;
`util/source_modules.py` reconstructs the finite join rather than reading a
saved candidate list. Its arithmetic uses unbounded integers and fractions.

The retained source has the stated length, total and primitive period.
Direct computation gives gcd(D,rho(W))=91595 and c=D/G=7493.
At this forcing, c*rho(W)/D=rho(W)/G is a positive odd integer.
The rotation identity 2^e_i rho_(i+1)=3rho_i+D transfers full admission
around the complete word, giving positive odd integer phases and the exact
cyclic seam. The replay checks each of those rows.

For a vector v define P_v(X)=sum_i v_i X^(17-i). Direct monic division gives

    q(X)=X^6+32X^3+1024 divides P_W(X),
    q(X) divides X^18-2^30.

In fact P_(Yv)(X)=XP_v(X)-v_0(X^18-2^30). Therefore q divides the
polynomial of every rational linear combination of source rotations. If
such a vector T is literal, P_T has integer coefficients. Since q is
monic, integer polynomial division shows q divides P_T over the integers,
independently of denominators in the source-span representation.

Take p=2147483647 and a=1900291696. Exact computation verifies q(a)=0
modulo p, a^18=2^30 modulo p and gcd(p,6DG)=1. Primality is not needed.
Every literal generator under consideration must therefore satisfy both

    sum_i 3^(17-i)T_i=0 modulo G,
    sum_i a^(17-i)T_i=0 modulo p.

These are necessary conditions. An outer set of all literal words paying
both is sufficient for separation; equality with the rational-span set is
not claimed or needed.

Here is the complete finite reduction. Put N=Gp and use the Chinese
remainder formula to choose weights w_i modulo N with

    w_i=3^(17-i) modulo G, w_i=a^(17-i) modulo p.

Split a positive word into two nine-letter halves. For each half enumerate
every positive composition with sum at most A-9=21. A half of sum s has
local prefixes C_j and residue r=sum_j w_(offset+j)2^C_j modulo N.
The recursive enumeration appends a letter from 1 through the remaining
budget after reserving one for each unfilled position; hence it omits no
positive half and repeats none. There are binomial(21,9) halves on each
side, 587,860 in total.

Store right halves by their sum and residue. A left half of sum s and
residue r joins exactly the right halves with sum 30-s and residue
-r*2^(-s) modulo N. Invertibility of two modulo N makes this equivalent
to the full numerator congruence. Prefix bit sets retain every letter and
the complete seam. Every full positive 18-letter word of total 30 has one
such split, so the join covers all binomial(29,17) words without imposing
an alphabet or prefix bound. The code checks the two half counts and
distinctness of all returned full words.

The join returns exactly 54 words. For each, exact prefix reconstruction
gives T_7>=2048T_0. The two original residues are checked separately on
every returned word. This finite exhaustion establishes the required
inequality for the outer set, hence for all admitted rational-span
generators, and then for their nonnegative cone by linearity.

Finally, exact evaluation of the displayed finite formula for H gives

    Z_0=32571, Z_7=51867648,
    2048Z_0-Z_7=14837760>0.

Thus Z is outside that entire cone. In particular, restricting coefficient
denominators to powers of six or to numbers coprime to D cannot repair the
construction. The factor q(3)=2617 divides G, so dropping its closing
contribution changes the admission problem.

An admitted alphabet-four mixture for this same Z is retained and checked
by the same evidence. It lies outside the source span. Its signed return
normal forms T=aW+(Y-3)U preserve complete integer source and target rows;
they are computed after target admission and do not prove a uniform
ordinary selector. The native c>1 source above supplies a counterexample
only to a forcing-uniform source-span rule. Actual ordinary-source
integrality remains available to a different construction.
