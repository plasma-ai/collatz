---
name: theory/g2_divergence/pole_excursions/L4640_complete_boundary_replenishment/_proof
title: "Paid complete excursions can replenish without bound: proof"
desc: "Exact argument, ordinary guards, controls and limitations."
tags: []
sources: []
created: "2026-10-27T16:30:00Z"
updated: 2026-12-09T08:21:53Z
---

# Paid complete excursions can replenish without bound: proof

***

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/evidence/_index|Shared evidence and its owned input files]] accompany this author proof. Paths beginning `evidence/` below are relative to that research package.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/notation|the original-source and word conventions]].

## An exact entry into an expanding common phase

Start at the originally acquired state (J,c)=(0,-200), equivalently C=-7.
The literal pair

    R_in  = 00100001000001011100101110011010111000011110011000
    R_out = 10101010100001000111101110001111011100011110111000

has length 50 and weights 22,27. It reaches

    J=5,  C=386,  c=-835/243,
    y+17 = (243/206)(x+17).                         (1)

One way to construct this word is to run the negative integer pair
(-632620,-3071). It satisfies x=206y+6, and both actual signed trajectories
reach -17 at time 50. Their bits give the displayed words. The coefficient
recurrence, rather than that one-point agreement alone, proves (1) as a whole
affine identity. Every intermediate J is positive after departure from zero.

Since T_U(x)+17=mu(x+17), the paired block U/U preserves (1). It can be
inserted any finite q>=0 times. Then input 1011101 and output 0000000 clear
the exponent: the input has five ones, and the endpoint is

    J=0, C=1, c=-208.                              (2)

Thus the complete paired words

    R_in U^q 1011101 / R_out U^q 0^7

have length 57+11q, common weight 27+7q, and multiplier

    M_R(q) = 3^(27+7q)/2^(57+11q).

They have J>0 at every strict interior clock. The first q with M_R(q)>1 is
150, by exact integer comparisons at q=149,150 and mu>1. In particular, the
J penalty in H=log2(P)-(7/32)J cancels at the two boundaries, and the whole
interval has arbitrarily large positive H increment.

This is a complete nonpositive-J boundary interval. It is outside the
J=2-only replenishment counterexample L4639.

## 2. A closed complete boundary interval

At (J,c)=(0,-208), the negative pair (-71896,-349) satisfies x=206y-2.
It reaches (-17,-17) synchronously after the literal pair

    Q_in  = 00010001101011001010111111000010101001001110111000
    Q_out = 11000011110011000111101110001111011100011110111000.

Both words have length 50, with weights 24,29. The exact recurrence reaches
the same state (1). Therefore

    Q_in U^q 1011101 / Q_out U^q 0^7

returns from (0,-208) to (0,-208), with J strictly positive in its interior.
Its multiplier is

    M_Q(q) = 3^(29+7q)/2^(57+11q).

It is greater than one exactly for q>=117. This also defeats any proposed
nonpositive increment of H+F(J,c) on all such complete intervals: F has
identical endpoints. It does not defeat a theorem with an additional
whole-future output-depth or infinite ordinary realization hypothesis.

The signed examples are a construction aid, not substitutes for the positive
original guards. Positive lifts and those guards are established next.

## 3. Literal guards and original positive realizations

The retained original prefix to (0,-200) is

    B U^(65+p) EI U^12 I W19 Wz

with its retained paired output. Append the R word pair, any desired U padding,
and any finite number of the Q word pairs. The recurrence proves every affine
identity. The original residue n=6 mod103 supplies the factor103 in A;
the literal input cylinder supplies its factor2.

For any input word W of length L, weight O and carry C_W, its exact residue is
-C_W*3^(-O) modulo 2^L. At an endpoint of the displayed paired words, the input
is even. Append that even guard, and choose n in this binary cylinder and
n=6 mod103. The resulting m is integral and every asserted output bit is
literal: the original m is integral, and the terminal relation makes the
output word map integral. For an odd-affine shortcut word Z, integrality of
T_Z(m) is precisely its binary parity-cylinder congruence. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) The actual
positive orbit therefore follows every bit of Z. The same reasoning
applies to the entire paired prefix, not only its terminal state.
Equivalently, invert the terminal affine relation from a sufficiently large
positive terminal output. A direct ordinary replay is retained below.

Each finite construction fixes n,m once. Changing q, the number of Q blocks,
or a completion exponent generally chooses another original source. No such
change is continuation of a prescribed n.

### Entire-prefix payment

Every prefix multiplier of U is at least one. At q=0, exact comparisons of
all input prefixes show that p=223 is the least extra initial U padding that
pays through the R return. At p=222 a prefix is below one. Increasing q
preserves payment: it inserts U blocks of multiplier mu>1, none of whose
prefix multipliers is below one.

For Q blocks with q>=117, their endpoint multipliers exceed one and their
internal prefix losses have one common finite bound (take q=117). Exact
whole-prefix comparison shows that p=373 pays R with q=0 followed by Q
with q=117. Inserting additional U blocks cannot increase a prefix loss.
Each completed Q then multiplies the available budget by more than one,
so induction pays every finite further sequence of Q blocks with q>=117. This concerns all prefixes of the displayed
history, not all-time payment after its convergent completion.

At an R or Q endpoint c=-208, the exact original identity gives

    K_m(s) = gamma*(K_n(t)+207/P_n(t)).             (3)

If all displayed input P are at least one, K_n(t)<=n+1+t. Choose the original
lift large enough that n+1>(3/2)(L+207). Since gamma<3/50,

    K_m(s) <= gamma*(n+1+L+207) < (n+1)/10.

Monotonicity of K_m pays every preceding output clock. Positivity and m<n
follow for the same sufficiently large lift. No new exit-payment requirement
is imposed on the consumer.

### Full input depth, not just the displayed word

There is an explicit ordinary convergent input completion for every q and
every finite concatenation ending at (0,-208). The terminal input residues are

    (3^O*6+C_W)*2^(-L) = -2 mod103,
    C_W*2^(-L) = 2 mod9.                           (4)

The first follows from x=206(y+1)-208. The last seven input bits are
1011101; their five ones determine the second residue independently of the
earlier word. Choose M satisfying

    5*2^(L+M) = C_W mod3^O,    M = 23 mod51.       (5)

The first is soluble since two generates the units modulo3^O. Modulo9 it
requires M=2 mod6, compatible with M=23 mod51, since their common factor is3.
There are arbitrarily large such M. Indeed 5*2^74 has residues -2 mod103 and
2 mod9. For large M set

    n=(5*2^(L+M)-C_W)/3^O.

Then n is a positive ordinary original with the exact complete word, n=6 mod103,
and terminal input 5*2^M. Its input converges because 5 goes to8 and then1.
For M>=2 its terminal full D is zero. Taking M larger if necessary supplies
the source-size condition used in (3).

From the R entrance onward, R_in has longest odd run four, U has longest
run four, and the final 1011101 has longest run three. There are no adverse
joins (the common U ends in zeros and the terminal completion starts with
zeros). The completion has odd depth at most one. Therefore full input D is
at most12 at every cut in that complete R interval. Direct evaluation of the
fixed first50 bits shows D=0 at the R entrance; at the endpoint D=0 by (5).
At the original G cut D=3. These values hold for every q, not just a grid.

For repeated Q intervals the fixed head has longest run six; all joins still
have bounded runs. The corresponding full-input bound is18, independently
of the number of repetitions and of their paddings. A direct backward envelope of the fixed Q head and closing word, together
with U, gives D=0 at its entrance whenever the next complete boundary has
D=0. Induction from the convergent completion gives D=0 at all boundaries. None of these assertions assumes that
the companion of every completion converges.

## 4. Complete ordinary checks

`evidence/util/pumping.py` fixes p=373 and takes the least positive original CRT lift
for four finite guarded words. Both input and output trajectories are run to
their actual 1,2 cycles, and their full depth envelopes are computed backwards.
It checks all actual bits, J, source congruence, all original prefix multipliers,
and (3) without a floating comparison.

| R padding | later Q paddings | input steps to1 | output steps to1 | full input D at the complete boundaries | full output D there |
| --- | --- | --- | --- | --- | --- |
| 0 | none | 30934 | 30849 | 0,4 | 3,3 |
| 150 | none | 40846 | 40032 | 0,0 | 3,24 |
| 160 | none | 41152 | 40137 | 0,0 | 3,24 |
| 160 | 117,118 | 56959 | 57256 | 0,0,0,0 | 3,6,6,18 |

Each has full input D<=12 throughout its first complete R interval, original
m<n, and original price below (n+1)/10 through every displayed boundary.
The ordinary integer witnesses are retained in `evidence/assets/fixtures.json` and can be
regenerated by the script. These four are convergent examples. They do not
satisfy the all-time P>=1 condition of a divergent completion minimum.

## 5. Cousin controls

For a complete pair with common multiplier M, initial c0 and final c1, the
unchanged affine identity has signed residual

    [(c1+206)-M(c0+206)]/103.

For R it is (-2-6M)/103, always nonzero. For Q it is 2(M-1)/103, nonzero
for every nonempty pair. Thus these source identities do not transplant
unchanged to 3x-1. Negation gives other signed identities and changes positivity.

For 5x+1 the input ends in1 and the output has exactly ten terminal zeros.
The numerator of the quinary endpoint residual, after multiplying by206*2^L,
is congruent modulo5 to

    2^(L-11)-2^(L-1)-2^(L+1)
      = -5119*2^(L-11) != 0 mod5.

This proves failure for all q, not merely the checked q=0,150 examples.
The transport and finite-lift principles themselves have cousin versions;
these particular contracting or expanding identities provide no cousin
exclusion theorem.
