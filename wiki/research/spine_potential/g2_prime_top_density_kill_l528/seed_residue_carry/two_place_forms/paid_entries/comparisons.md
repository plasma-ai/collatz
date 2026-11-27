---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/comparisons
title: Carry companions and supplier limitations
desc: Finite carry windows, resonant lookahead, a positive-rational form countermodel and native controls delimit alternative suppliers without closing ordinary inverse descent.
tags: []
sources: []
created: 2026-10-28T22:37:28Z
updated: 2026-10-29T01:22:40Z
---

# Carry companions and supplier limitations

***

This is a test of a persistent companion inside the eventual GE class,
not a replacement proof of GE_bin. The inverse-word supplier remains open.
All statements here are author-recorded. No independent verification is
asserted. The exact finite domains are rerun by the evidence entry point.

The odd exponent vectors for epsilon=0,1 are

    (1,1,2,1,2),   (1,2,1,1,2).

At odd offset r, 0<=r<=4, write the state inside the companion's block as

    y_(5j+r) = [3^r(36m'_j+31)+C_r(epsilon'_j)]/2^A_r(epsilon'_j).

The prefix pairs (A_r,C_r), for epsilon=0 then 1, are

| r | epsilon=0 | epsilon=1 |
| --- | --- | --- |
| 0 | (0,0) | (0,0) |
| 1 | (1,1) | (1,1) |
| 2 | (2,5) | (3,5) |
| 3 | (4,19) | (4,23) |
| 4 | (5,73) | (5,85) |

These were checked on every block of all three retained histories.

For a bounded L4727 carry between the original head clock and this offset
clock, let h=s0+A_r(epsilon'_0). The accumulated scale at block j is
h-A_r(epsilon'_j). Consequently

    36*3^r*m'_j - 36*2^h*m_j
       = 2^h(q_(5j)+31) -31*3^r-C_r(epsilon'_j).

Thus, after clearing denominators, this is a bounded integer carry relation

    b m'_j = a m_j + f_j,    a/b=2^h/3^r.

The offset alphabet has not created a new arbitrary scale family. It is
contained in the ordinary rational head comparison.

### Finite window and deterministic carry criterion

For coprime positive a,b,

    128 f_(j+1) = 243 f_j + b(106+epsilon'_j)-a(106+epsilon_j).

Boundedness, solved backwards from infinity, gives

    f_j = sum_(i>=0) [a d_(j+i)-b d'_(j+i)]128^i/243^(i+1),
    (106a-107b)/115 <= f_j <= (107a-106b)/115.

Since both heads are integers, every infinite bounded carry lives in this
finite integer window. Its digit pair must obey

    f_j = b R(epsilon'_j)-a R(epsilon_j) mod 128,
    R(0)=18, R(1)=87.

If these four residues are distinct, f determines its digit pair and next
f uniquely. A bounded path is eventually periodic, so both GE tapes are
eventually periodic. No positive integer can have such a GE tape: the
periodic block has expanding slope and positive deposit, hence its unique
2-adic periodic source is a negative rational. Equality in Q_2 with an
ordinary rational is actual equality. This is the sign-sensitive last step.

Shift the companion head sequence by q=floor(h/7) blocks, discarding a finite
prefix for q<0. Its asymptotic head ratio becomes

    2^(h-7q) / 3^(r-5q).

The new carry remains bounded and is integral after denominator clearing.
If h-7q is in {1,...,6}, the four residues are distinct: one coefficient
has valuation in {1,...,6}, and the other is odd. If h-7q=0, they are
distinct unless 3^(r-5q)=1 mod 128, or equivalently 32 divides r-5q.
The alternative residue -1 is impossible for a power of 3 modulo 8.

This proves the exclusion for every nonresonant h, not only finitely many
numerical scales. The resonance h=7q, r-5q=0 is the identical-head case
(h,r)=(0,0) for 0<=r<=4. Its window forces f=0 and the two heads coincide.

**Finite offset domain.** Here s0 is measured at the
selected GE head/offset alignment, after any discarded prehistory. All 530
combinations of -26<=s0<=26, 0<=r<=4 and the two initial companion digits reduce to the
distinct-residue case, except the two identical-head presentations of
(s0,r)=(0,0). No nontrivial bounded-carry pair with those aligned tail scales can
have two positive GE histories. A small scale before arbitrary entry prefixes
does not bound this aligned scale. Direct carry graphs on the 124
nonidentity scales -12<=h<=12, 0<=r<=4 give no branching infinite core;
eight graphs have nonempty cores, all fixed vertices. The 489 coprime
ratios 1<=b<a<=40 were also rerun: six have nonempty cores, all fixed.

### Stronger repair at large resonant scales

After reindexing, a nontrivial resonance has ratio 3^(32k) or its reciprocal.
By swapping the heads take a=1, b=3^(32|k|). The only ambiguous current
residue is f=0 mod 128, with digit pairs (0,0),(1,1). Their next carries
differ by D=(b-1)/128. A future carry must have residue in {0,59,69}.
If D mod 128 is outside {0,10,59,69,118}, at most one successor can continue.
The infinite-path core is therefore deterministic again. In particular
k=1 has D=125 mod 128 and is excluded. By the binomial expansion,
D=-3|k| mod 128, so only

    |k| = 0,23,46,82,105 mod 128

survive this two-step test. This is not a complete all-scale classification.

A compact longer test avoids enumerating the enormous real carry window.
For each word e of J blocks compute its head cylinder c(e) modulo 128^J.
List f=b*c(e')-a*c(e) modulo 128^J for all 4^J word pairs. If a residue
never admits two different FIRST digit pairs, that residue of f determines
the next exact f on every infinite path. Boundedness again implies
periodicity. This criterion is sufficient; failure to certify is not
evidence of an ordinary pair.

The first tests certify k=1 at J=2 and

    k=23,46,82,105,128,256,512,1024

at J=3. Thus the first remaining resonance 3^736 needs only 64 word pairs,
not a graph with roughly 3^736/115 carries. Cylinder residues are replayed
through the exact normalized recurrence. A theorem guaranteeing eventual
lookahead injectivity for EVERY remaining k is open. Enlarging this finite
list alone would not prove it, and even a full rigidity result would close
this companion mechanism without supplying a fully paid inverse word.

## Positive-form height and its missing converse

If c>0 is the least representative of a cylinder and A,B are nonnegative
integers not both zero, then A*c+B>0. Divisibility by 2^M gives

    M-log2(A+B) <= log2(max(c,1)).

GE cylinders have c>0, so this is valid there. The generic statement allowing
c=0 also needs to exclude A>0,B=0; that evaluation is zero.

The converse is false for general nested cylinders. Take the fixed
positive rational 2-adic point xi=1/3 and c_L=3^(-1) mod 2^L. These c_L
are unbounded and no ordinary integer realizes the infinite point. Yet

    v2(A*xi+B)>=M  =>  2^M divides A+3B,
    0 < A+3B <= 3(A+B),

so every same-sign form has surplus at most log2(3). This is a nested
countermodel, not a sequence of unrelated finite residues. It is not a GE
counterexample: 1/3 maps to the ordinary source 1. Therefore the GE-specific
converse remains unproved, rather than refuted by this example.

The construction A=floor(2^L/c), B=2^L-Ac gives surplus at least
log2(c)-1 only under the additional condition c^2<=2^L. That condition is not proved cofinally. The elementary equivalence

    GE_bin <=> min_(J-block words) c_word -> infinity

does survive: the admissible positive integer sets are nested, so a bounded
sequence of minima stabilizes to one infinite ordinary source. It does not
establish the extra same-sign selector equivalence. The upper bound on forms
is a height constraint, not a refutation of a useful selector.

## Additional languages and generalized Z sets

The exclusions for {110,101}^N and
{11110111000,11110110100}^N remain open. The exact literal maps are:

| Word | Ternary map | Source residue | Native five deposit |
| --- | --- | --- | --- |
| 110 | (9x+5)/8 | 3 mod 8 | 7 |
| 101 | (9x+7)/8 | 1 mod 8 | 9 |
| 11110111000 | (2187x+2363)/2048 | 2031 mod 2048 | 26623 |
| 11110110100 | (2187x+2491)/2048 | 1647 mod 2048 | 26751 |

The slopes exceed one and deposits are positive; infinite positive
ordinary realizations would diverge with bounded odd runs and have H2.
Arbitrary prefixes before entry keep their entire original prices.
The positive 3x-1 cycles through 5 and 17 realize respectively 110 and
11110111000. These literal first tests prove neither exclusion and
acquire neither language from arbitrary H2.

The generalized-Z framework of Flatto--Lagarias--Pollington,
*On the range of fractional parts {xi(p/q)^n}*, Acta Arithmetica 70
(1995), Introduction definition (1.4), provides a precise comparison;
the existing [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|source account]]
states its scope. No theorem of that paper is a nonexistence premise
here. This comparison uses its definition, with the following elementary
derivation.

For beta=243/128 and an infinite GE path put

    S_j=sum_(i>=0) (106+e_(j+i))*128^i/243^(i+1),
    xi=m_0+S_0.

Then beta^j*xi=m_j+S_j. An eventually constant GE tape has a negative
rational periodic source and cannot be positive ordinary. Every other
path has 106/115<S_j<107/115 for every j. Thus emptiness of the
generalized Z_(243/128)(106/115,107/115) implies GE_bin. The arguments
of Z are interval endpoints, not endpoint and width. No converse is
established. This exact instance has not been identified here as a
specifically posed classical open problem, and no implication in either
direction with Mahler's 3/2 Z-number problem, or another specifically
recognized open problem, is known here. The width comparison
1/243<1/115 only blocks that particular theorem application; it is not
evidence of nonexistence or of hardness.

A separate symmetric-arc normalization has an exact converse. The
[[theory/g2_divergence/L4734_rational_arc_integer_dictionary/_index|integer dictionary]]
identifies GE with the y=106 modulo 115 slice of
A(243,128)={eta>0: ||eta*(243/128)^j||<=1/243 for all j}. It identifies
E1 with A(9,8) and E2 with the y=0 modulo 139 slice of A(2187,2048).
These are the precise slice equivalences; they do not assert the missing
converse for the asymmetric generalized-Z set above or a connection to
Mahler's specifically posed problem. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/source_meetings/arc_domains|domain analysis]]
also proves density of the full eventual class and explains why that
density cannot be transferred to its potential minima.

## Other scoped obstructions

For a normalized head x=36m+31 the known predecessor a=32m+27 has
exponents (1,2) and gain 9/8. If r<=v3(a+1), the positive ordinary
b_r=2^r*(a+1)/3^r-1 reaches a with r exponent-one steps, so its full
gain is (9/8)*(3/2)^r. At the three retained origins these valuations
are 3,2,1. At a noninitial GE head they are 0 or 1, and the extension
merely follows the existing final odd run. Appending a common future
scales both original and competing prices equally; this operation
supplies no fresh recurring improvement.

A fixed J-block future fixes m modulo 128^J and leaves its residues
modulo powers of three free by CRT. This is a statement about possible
sources, not about changing one original. Conversely a prescribed past
fixes m_j modulo 3^(5J), through

    128^J*m_j = 243^J*m_(j-J) + sum_(i=1..J) (106+e_(j-i))*243^(i-1)*128^(J-i).

Future CRT does not erase that past constraint, or classify inverse
competitors with additional earlier odd steps.

For Haar-random units in the 3-adics, the divisibility of a fixed k-odd
inverse word, k>=1, has probability (3/2)*3^(-k). Counting nonempty
words, for 1<lambda<2 the weighted first moment is bounded by

    E count{Q>=exp(c)} <= (3/2)*exp(-lambda*c)*rho/(1-rho),
    rho=3^(lambda-1)/(2^lambda-1)<1.

Indeed sum_(a>=1)(3/2^a)^lambda/3=rho and the k sums are geometric;
write t=lambda-1 in (0,1). The strict concavity of u^t gives
3^t<2*2^t-1 by comparing the equally spaced points 1,2,3.
This is precisely rho<1.
This measure-model estimate is not conditioned on an ordinary original's
GE past or optimal ancestor and gives no deterministic covering result.

The conditional signed-carry identities in
[[theory/g2_divergence/L4727_signed_carry_transport/_index|L4727]] are

    q_next=(3q-1+2^(-s))/2^a,
    y_j/P'_j=2^s0*(x_j/P_j+q_j/P_j).

For s=-k<0, q is an integer and D=3q-1 is nonzero. If 2^k>|D|,
a=v2(D), and a bound |q|,|q_next|<=C gives
2^k<=(C+1)*(3C+1). This bounds negative scale. On a divergent source,
bounded carry then transports divergence and the potential identity.
H2 at unbounded positive scale still needs control of the full future
depth envelopes; pointwise carries or real-potential equality do not
give that control. Eventual GE membership of the companion is a separate
input. Positive signed cycles survive because the positive-offset
periodic-source exclusion fails for their sign. No unconditional source
supplier or unbounded-scale H2 transport is inferred.
