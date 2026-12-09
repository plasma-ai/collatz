---
name: theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_proof
desc: "An exact seven-state word certificate preserves an original smaller head through arbitrary finite compound refill runs."
created: 2026-10-28T01:11:29Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_proof

***

All words act from left to right under E(x)=x/2 and O(x)=(3x+1)/2,
using E only at even integers and O only at odd integers. If a word W has
length d, k odd letters and carry c, its affine map is (3^k x+c)/2^d.
There is one native input class modulo 2^d, obtained by successive parity
conditions. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) A congruence below always refers to this whole native class.

Put

    V=OOOOEOOOEEE, B=EO V^5, rho=2187/2048,
    A=3^36, D=2^57, delta=A-D,
    C=70*3^35-17D, f(Y)=3^34(9Y+19)/D.

For positive odd w with 2^(11r+3)w=47 modulo 27, define

    n=(2^(11r+3)w-47)/3, h=(8n+27)/9, Y=3^(7r)w.

For r>=37, n>27, so h is a positive odd integer and h<n. The full
prefix identities, with no additional binary guard, are

    n --OOE V^r--> 3Y-17,
    h --OOEO V^r--> 4Y-17.

For example, the second prefix OOEO gives 2^(11r+2)w-17. The
remaining V blocks use their retained binary powers. Thus this is a
comparison of two actual integer trajectories.

## A finite carry certificate

The witness file
`wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json`
defines the literal words P and Q in `pair_merger`, and R_0,...,R_6 in
`first_blocks`, in that order. Their finite obligations are:

    |P|=86, k(P)=52, c(P)=198213637769300544166615778,
    |Q|=88, k(Q)=53, c(Q)=683016158960348730584615015,
    R=20025090426969388782219717,
    T_P(3Y-17)=T_Q(4Y-17)
      =(3^53 Y+88375245652447098084767681)/2^86.

Both native guards are exactly Y=R modulo 2^86. P begins with B EOE.
For the seven intermediate head states write H_i(Y)=4*3^e_i Y-d_i,
where

    e=(0,1,1,2,1,16,9),
    d=(17,10,5,68,7,1,173108).

Each R_i has length 57, and its odd count, in order, is
37,36,37,35,51,29,27. Full coefficient and carry comparison gives

    T_(R_i)(H_i(Y))=H_(i+1 mod7)(f(Y)).             (1)

The native B guard on 3Y-17 implies every native R_i guard on H_i(Y).
These assertions are exact finite certificates: the evidence reconstructs
the unique native residues and both rational affine coefficients, rather
than accepting an equality at a sample. For an independent description of
the check, the guard for cY-d and word W is

    cY-d = native_residue(W) modulo 2^|W|.

Cancel the common power of two in c and the right side, and invert the
remaining odd coefficient. This gives either a contradiction or a full
congruence on Y. Here the source fixes 57 bits and each paired head needs
only the contained 55-bit congruence. Thus (1) holds on every native
source block, including all its original ternary refinements.

One can discover the words from the rational signed map S(a)=a/2 or
(3a-1)/2, with parity taken in the 2-adic integers. Its auxiliary anchor
(4C/delta-17)/3 has a 399-step, 252-odd cycle. Only the finite identities
above are consumed; no termination or periodicity assertion about general
rational orbits is needed.

## Composition and integer termination

Let R_all=R_0...R_6. For every integer t>=0 and every w on the full
native source guard, (1) and the P,Q merger give

    n --OOE V^r B^(7t) P--> x,
    h --OOEO V^r R_all^t Q--> x.                    (2)

Equivalently, after 7t native f steps, the resulting Y is R modulo
2^86. For any fixed r,t this is a compatible binary progression in w;
ordinary CRT with the modulus 27 condition gives arbitrarily large
positive odd w. It is not an assertion about a single infinite 2-adic word.

The unbounded notation has a genuine integer run counter. For z=3Y-17
put M=delta*z+C. Direct calculation gives

    T_B(z)=(Az+C)/D, M(T_B(z))=(A/D)M(z).

The native B guard is exactly D dividing M. On these positive sources,
M>0, so its finite binary valuation decreases by 57 on each B. A maximal
B run is finite. At guard R the valuation is 59, so (2) has exactly
7t+1 B blocks before its displayed defect. This counter terminates the
current run only; it is not a global rank across unrelated exits.

## Original price and physical non-descent

The initial OOE V^r prefix stays above n. After OOE its leading
coefficient is (9/8)rho^j times the original coefficient at the jth
V boundary. Every prefix multiplier inside V is at least one, and
every signed phase anchor is at most 136. The r=1 coefficient margin
already dominates these constants; it increases with r.

For every prefix of P, the exact coefficient and whole-value checks at
r=37,w=1 give C_prefix>C_n and

    C_prefix-C_n+b_prefix+47/3>0.

Increasing r multiplies C_prefix by 3^7 and C_n by 2^11, while leaving
the constant unchanged. The inequalities therefore hold for all r>=37
and w>=1. Additional B blocks cannot spoil them: B(z)>z for positive
z, every prefix map is increasing, and P includes a whole B.

The common point in (2) satisfies

    x/n > (3^54/2^89)rho^r (A/D)^(7t).

Indeed the constant in the P merger and the added constant in each f
iterate are positive, whereas n<2^(11r+3)w/3. This lower bound tends
to infinity in either r or t. Since T(x)>=x/2 for positive integers,
even the possible clock distance from the merger to first descent below n
is unbounded. A uniform bounded-clock advantage over physical descent
is therefore false for this relational construction.

The theorem closes precisely the displayed guards. It does not cover all
refill departures. The verification is author-recorded; the checker
establishes the finite certificates and calibrations, and the argument
above supplies their unbounded quantifiers.
