---
name: theory/models_computation/L9888_guarded_pattern_energy_barrier/_proof
desc: "Author-recorded argument, with exact scope and remaining limitations."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9888_guarded_pattern_energy_barrier/_proof

***

Author proof and finite exact linear algebra, not independently examined.

Here q is specifically the retained 20916-state dense product machine.
It is not an arbitrary extra guard with no synchronization property.
Write C_k for all canonical ternary k-block counts and

    Z_k=C_k-(ell-k+1) * 1/3^k.

For k in {1,...,6}, let each Q_q be a positive semidefinite matrix, and
let a_q be any fixed vector, and let W_q be a fixed finite additive
most-significant-first ternary readout for each q. Let Phi be
an arbitrary scalar function of q, binary length, and the three valuations
at centres 0,-1,-10. Then a scalar on a fixed discrete lattice of the form

    F(n)=Z_k(n)^T Q_(q(n)) Z_k(n)
         +H(n) a_(q(n))^T Z_k(n)+W_(q(n))(n)+Phi(q(n),H(n),b(n))

cannot strictly pay every halted ternary-unit edge. Values at the finitely
many words shorter than k may be overridden. No global lower-bound
assumption is needed for the exclusion itself.

The fixed-matrix version is explained on [fixed pattern energies](fixed_pattern_energy.md). It does NOT cover a
matrix depending on H or unbounded valuations, indefinite Q, H times an
arbitrary full-DFA readout, arbitrary full-DFA count energies, or maxima of energies.
The more general signed quadratic algebra is not being declared false.

## Synchronization and the exact new block

The finite table check gives

    delta(q,22222222)=41 for every one of the 20916 states,
    delta(41,2)=41.

Append eight native odd steps to the old balanced block:

    B_i=O E^(k_i) O^(j_i) E^h O^r,  r=8, h>=3.

If y is the state before the final odd run, the actual endpoint is

    m=3^r (y+1)/2^r - 1.

Thus m=-1 modulo 3^r. Its last r ternary digits are 2, and its actual
terminal dense state is 41, independently of its free high word. This is
a literal consequence of the composed orbit, not a freely imposed terminal
state constraint.

The newest periodic tail satisfies

    2^(h+r) m = A_(h,r) modulo 3^(j_i+r),
    A_(h,r)=3^r(2^h-1)-2^(h+r).

Its eventual ternary period, read most significant digit first, has the
real dyadic remainder coset generated from -A_(h,r) modulo 2^(h+r).
Since h>=3, -A_(h,r)=3^r modulo eight. That is the {1,3} coset. Integer
parts and the fixed final r digits change counts by only O_(h,r,k)(1).
Consequently the centered k-block rate is exactly

    v_(h+r) = D_(h+r)/(3^k 2^(h+r-2)),

with D as in L9885’s exact period-count formula. The denominator exponent
h+r can be any integer at least eleven while q remains EXACTLY 41.
Restricting h itself to force a terminal word would have unnecessarily
lost these independent directions; the final native odd run avoids that.

The block multiplier is 3^(j_i+1+r)/2^(1+k_i+j_i+h+r).
The same irrational-rotation choice of j_i and then k_i keeps all
endpoint multipliers in [1,2^eta). The total parity precision is O(s),
whereas the free-head logarithmic width is s^(5/4). Append O E^12 after
the last measured endpoint. ONE parity residue and a sufficiently large
positive representative realize the entire word. Every measured endpoint
has b=(0,1,0), and all internal iterates exceed one. Shrink the common high
mantissa interval to fix the first k-1 trits. All measured ternary lengths
are identical and binary lengths have at most two values.

## The full span survives the terminal guard

For each k=1,...,6, recompute D_d for

    d=11,...,10+2*3^(k-1).

The exact rational ranks are again 2,6,18,54,162,486. They span the whole
zero-total, zero-divergence space V_k. L9885 checks these ranks using only the {1,3} coset. L9883 checks
every dense reset identity, and L9884 checks the actual five-block source. This is finite linear
algebra, not an inference from numerical matrix rank.

There is also a second literal family. On its actual OOE guard,

    T^3(x)+5=9(x+5)/8.

Replace O^(j_i) by (OOE)^(j_i), whose multiplier (9/8)^(j_i)>1 can again
be balanced by an initial even run. Before the final E^h O^8 suffix its
newest tail equals -5 modulo 3^(2j_i). After that suffix the numerator is
3^8(2^h-5)-2^(h+8), whose negative lies in the {5,7} coset modulo eight.
The terminal state is still 41. L9884’s evidence checks every native
OOE interior step on a 27052-bit positive source, and independently checks
the eventual rational-tail block counts against the second-coset formula.
The negative centre supplies an identity; none of the realized iterates
is negative or two-adic-only.

L9885’s exact evidence verifies that the D vectors of BOTH cosets over
the displayed full exponent period have sum zero, with coefficient one
on every vector, and have the full rank already stated. Their positive
cone therefore equals V_k. Any linear functional nonzero on V_k is
strictly positive on at least one of these native periodic directions.

If a_41 is nonzero on V_k, choose that positive direction and its actual
native family. Escalating newest tails make a_41^T Z increase by order
j_i between measured endpoints. At endpoints with the same H, the H*a
term increases by order H*j_i. Since H is of order s^(5/4) and j_i is of
order s, this dominates all fixed quadratic-energy differences O(j_i^2)
and all fixed additive-readout differences O(L), with L of order s^(5/4).
Phi cancels. Hence a
paying rank would have to have a_41 annihilate V_k. Its H*a term is then
determined by H and the fixed boundary words, and cancels at the chosen
equal-H endpoints. The remaining argument follows.

If Q_41 detects V_k, positive semidefiniteness and this span give a fixed
h>=3 with v_(h+r)^T Q_41 v_(h+r)>0. Use escalating j_i as in L9886.
The free head contributes o(s) centered counts, the older tail O(J_i),
and the newest tail j_i v_(h+r)+O(1). Choose the escalation ratio so that
the positive quadratic energies strictly increase at every successive
measured endpoint. Fixed linear readouts have absolute size O(L), with
L of order s^(5/4), and cannot reverse the order-s^2 quadratic increases. Three measured
endpoints suffice to find two with the same H; q and b are already fixed.
Phi cancels at that pair. The resulting increase contradicts strict
payment along the actual intervening orbit segment.

If Q_41 annihilates V_k, the quadratic energy is determined by the initial
and terminal (k-1)-blocks, as in the fixed-pattern-energy proof. These boundary blocks
are fixed in this construction, so the energy is exactly the same at all
endpoints. Now choose h large enough that the periodic rates of W_41 are
arbitrarily close to their uniform-head rates. The balanced Lipschitz
construction, with the extra fixed r odd steps, makes the W_41 change
smaller than the lattice margin times the native separation. Again two
endpoints have identical q,H,b and the Phi term cancels. This is the
restricted-endpoint proof; it does not falsely assume the OTHER Q_q
coordinates are globally Lipschitz.

## First tests and scope checks

The forced-terminal source retained with L9884 has 13266 bits. Its five
measured endpoints all have (q,H,b)=(41,13266,0,1,0). The third-to-fourth
measured endpoint increases each of the four diagonal centered k-block
energies for k=1,2,3,4, while its local feature tuple stays identical.
This tests the native guard mechanism and gives literal failures of those
specific diagonal forms. It is separate from the universal PSD argument.

No independent choice of prefix, tail state, valuations and quotient is
made: the congruences are checked after realizing the composed word by one
ordinary positive unit. The required signed and quinary cycles remain
independent exact obstructions to strict global rank descent.
