---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/primitive_selection
desc: "Exact dyadic cut transfer, primitive fractional mergers, and the missing guard selector on one unchanged positive source."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-27T00:52:52Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/primitive_selection

***

The target is termination of every positive integer. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|whole source-elimination sketch]]
has a proved finite-stage consumer and an unproved selector for original
source labels. The present tool retains a fixed positive cofactor, both
actual clocks, total odd-count difference, and original rank. It supplies
two guarded merger families and exact failures of narrower selectors.
Every result here is author-recorded; no target solution or independent
verification tier is claimed.

## Fixed original and dyadic cut transfer

Let l>=1, C positive odd, n=2^(3l+1)*C-5 and B=3l+1. Assume 3|n
when comparing with original rank R=n+1; then gcd(C,6)=1. The actual
prefix (OOE)^l OE reaches (3^(2l+1)*C-7)/2. For an actual suffix of
length L with q odd letters put h=L+1. Its endpoint is

    Z=(3^(2l+1+q)*C+g)/2^h, gamma=g/2^h, g odd.
    E: (h,g,q)->(h+1,g,q),
    O: (h,g,q)->(h+1,3g+2^h,q+1).

The shadow follows the original's letters, not its own parity. It need
not stay negative. Let K_h(g;z) be the odd counts of h-letter inverse
words taking gamma to the integer z. An integer terminal shadow forces
all intermediate shadows to be three-integral: negative three-adic
valuation cannot recover under either inverse map. Hence

    K_0(g;z)={0} if g=z, empty otherwise,
    K_h(g;z)=K_(h-1)(g;z)
      union (1+K_(h-1)((g-2^(h-1))/3;z)),

with the second branch included only when its argument is an integer.
These are exactly inverse E:x->2x and O:x->(2x-1)/3. If k belongs to
the cut set and s=2l+1+q-k>=0, the actual inverse endpoint is
X=3^s*C+z. The original coefficient has a factor of three before every
inverse O; the shadow guard therefore gives actual integrality too.
Every integral inverse step from a positive meeting is positive and has
the required parity.

For D_h(g,q;z)=K_h(g;z)-q, the next-letter identities are

    E: D_(h+1)(g,q;z)
       =D_h(g,q;z) union (1+D_h((g-2^h)/3,q;z)),
    O: D_(h+1)(3g+2^h,q+1;z)
       =D_h(g,q;z) union (D_h(3g+2^h,q;z)-1).

Thus reached count differences persist. For z=-1 the canonical odd
companion is p_s=2^s*C-1. Its paying range 1<=s<=3l is the fixed
D-window [1-l,2l]. The cross-branches start at the previous-depth
shadows (gamma-1)/3 and 3gamma+1. Persistence alone supplies no new
original digit and no entry into the paying window.

Indeed put A=2l+1+q and c_h=-g*3^(-A) mod2^h, in 1..2^h-1. Set
m=(3^A*c_h+g)/2^h. The next least residue is c_h+epsilon*2^h, with

    E: epsilon=m mod2, O: epsilon=m+1 mod2.

For the actual C=c_h+M*2^h the endpoint has parity m+M; its actual
letter therefore gives epsilon=M mod2. Once 2^h>C, c_h=C and all
later actual digits are zero. A useful contradiction would have to
exclude that zero-digit transition under all nonpayment hypotheses.
The displayed transfer identities do not do so.

For a bounded remaining exponent s and negative integer root -R0,
positivity of X=3^s*C-R0 bounds 1<=R0<3^s*C. There are finitely many
such roots. The persistence identity implies this bounded-exponent
spectrum eventually stabilizes on any fixed trajectory, whether or not
that trajectory terminates. A purported argument requiring it to find
new bounded-exponent roots forever is therefore invalid.

## Exact all-clock failures and a later reset

[[theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_index|L5261 supplies the exact clock/count criterion and denominator law]].
For resolved x set H(x)=tau(x)-2*kappa(x). A meeting with clock difference
Delta and odd-count difference a exists at some clock exactly when
H(x)-H(y)=Delta-2a. This is a finite-orbit decision tool; applying H to
an unresolved original would assume termination.

For n=75,C=5, none of the paying odd minus-one classes s=1..3 exists
at any clock, yet c_h=5 for every h>=3. For n=1203195,C=1175 the same
exclusion holds for s=1..9 at every clock. Therefore absence of these
classes does not force the least positive original residue to grow.
Both inputs do pay forward, so this does not refute a rule retaining
ordinary payment and all other incoming grammars in its hypothesis.

Longer inverse tails ending in an integer shadow -R0 reverse the native
3x-1 trajectory of R0. In particular a tail ending -1 gives, after
j>=1 extra odd inverses, 2^j*3^(s-j)*C-1 in the same canonical fiber
as p_s; it is not necessarily literally p_s. At j=0 the cut is even
and its odd part can have a different rank. That boundary is outside
L5261's odd-head exclusion.

For n=1203195, a complete resolved H test through s=0..12 against all
roots in the native negative cycles through 1,5,17 gives only

    (root,s)=(-7,7),(-17,8),(-41,9),(-41,10),(-68,10).

All subsequent inverse tails staying within those cycles have minimum
canonical ranks respectively

    1203196,2569720,5781872,23127512,16243184.

Thus none pays strict original rank. The first minimum equals the
original R: its local cut contraction only returns to the same fiber.
The bound on s, the listed cycles and the restriction to tails inside
those cycles are part of this finite test's scope. Other components,
fractional shadows and s>12 remain outside it. The root -3 has no cut
for 2<=s<=12. A tested forward/inverse root relay joins X=3^s*C-3 and X-2,
then consumes two remaining odd coefficients. Its calibration has C=5,s=2:
X=42 and head35 meet at8 with words EOEE and OOEEEEO; the head rank16
pays n=75. It has no input in the stated -3 window for
1203195. This local test is not a global root-transfer theorem.

[[theory/models_computation/source_elimination/L5262_paired_packet_reset/_index|L5262 gives a uniform later-meeting reset with logarithmic cost]].
Its exact guards are U+1=2^(3r+2)*w and 3^(2r+1)*w=249 mod256,
with U=9^l*C. On the unchanged long complementary source in its proof,
it pays at original clock221 before the first later odd rank decrease273.
The other retained originals illustrate why arbitrary lateness cannot
be credited as progress:

| Original n | First later odd rank decrease | First paying odd minus-one meeting |
| --- | ---: | ---: |
| 1203195 | 26 | absent at every clock |
| 1317690363 | 39 | 42 |
| 15392350127833709010939 | 86 | 89 |
| 196950514683 | 34 | 154 |
| 800352832096173599005457669115 | 106 | 503 |

These are individually resolved, fixed-input facts. No universal waiting
bound is inferred.

## Fractional entry, padding, and primitive restriction

For an arbitrary incoming word, write e=B+r-t and a=q_t(n)-q_r(p).
The exact shadow is beta=p-2^e*3^a*C. In the negative fractional class
with e>=0,a=-b<0 one has

    p=(2^e*C-S)/3^b, S>0, 3 does not divide S,
    2^e*C=S mod3^b,
    E:(e,b,S)->(e+1,b,2S),
    O:(e,b,S)->(e+1,b+1,2S+3^b).

The new O branch must pass the new ternary guard on the same C. L5261
excludes every negative fractional exact h-cut e=0 at every clock for
75 and 1203195. This is a complete finite-interval reduction, not a
bound on b. At 1203195 the positive-shadow head13255 first matches its
prescribed class at clocks183/173 and value2, after original termination
at160. A positive-shadow success can also be too late.

Allowing e,b freely has a sharper defect. For already resolved n,p,
add j copies of the 1,2 cycle to the incoming path only. The parameters
change by (e,a)->(e+2j,a-j), and the source coefficient grows by (4/3)^j.
Eventually beta is negative and ternary fractional, even for p=1. At
75 the clocks11/8 give beta=-7/3; at1203195 clocks160/178 give
beta=-(2^28*1175-3)/3. Such padding merely replays known termination.

Instead restrict to the first intersection of the incoming path with an
original prefix preceding its first later odd rank payment. When that
first-payment clock is finite, the prefix has no repeated state.
Every further meeting of the same pair in it follows by an equal
common suffix, preserving e,a,beta. There can be no independent terminal
cycle padding there. A resolved smaller source has a finite acyclic path,
so this first intersection is decidable at every incoming clock. Rank
induction justifies resolving that smaller source, but does not ensure
that the intersection exists for a particular original.

The first entry is explicit. Every packet satisfies

    T^4(n)=T^5(2n+1), words OOEO / OOOEE.

When 3|n, inverse EO at the latter head gives

    P=(8n+3)/3=(2^(B+3)*C-37)/3,
    T^4(n)=T^7(P), incoming OEOOOEE.

At n=2571 this pays: P=6857 has rank2032<2572. At1203195 it fails:
P=3208521 has rank3208522>1203196. Fractional entry alone pays nothing.
The [[theory/models_computation/source_elimination/L5263_primitive_fractional_packet_head/_index|L5263 deeper head]]
does pay the latter original at clocks4/56 with 33 excess odds and
quotient cochain cost13. Its full congruence is proved, and the complete
smaller-canonical-source census makes the literal clock4 meeting earliest.
That census is an instance finder, not a proof that every original enters
the union of all smaller resolved orbits.

The [[theory/models_computation/source_elimination/L5266_two_primitive_rank_paying_families/_index|two further primitive families]]
pay the unchanged source 1317690363 at original clock 34 and supply a
nonpacket progression through 48127. Their
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/inverse_word_selection|inverse-word analysis]]
keeps both denominator directions and terminal valuation layers. The
late odd minus-one clocks above remain properties of that narrower class.

## Exact gap and post-mortem

The narrower least-residue inference is false. The exact h-cut fractional
repair is false at the two named inputs. Primitive incoming words with
positive clock excess are a successful repair on explicit guarded families.
None proves the universal selector: a nonpaying actual trajectory need
not satisfy any guard presently supplied. The variables e,b,S retain
original arithmetic but have no proved well-founded payment measure.
Positive residual counts through a finite depth and sign symmetry do not
refute an unbounded source-aware grammar either.

The next obligation is a transition on the complement of the known guards
that retains the same C and original R and forces a paying primitive word,
or a new estimate that supplies that implication. Replacing C by another
CRT representative, or increasing a census without such an implication,
does not advance it. A separate bridge from all nonpacket sources is also
unproved. Whole-source finite rank-paying merger existence is equivalent
to termination: induction gives one direction and merger into the absorbing
fiber gives the other. The operative tool on that equivalent form is the
primitive inverse-word guard grammar. No strict-weakness or K ruling is made.

The two successful families pass actual parity, rank and cochain tests;
the original OO prefix fails on both native control maps. Generic cut
algebra and the complete-union algorithm have control-map analogues and
are not convergence arguments. Original source atoms remain fixed. All
inputs in the certificates are actual positive integers, not rational
shadows, word families, adic limits or density statements.

## Reproduction

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive/main.py

The package retains the exact witness words and original inputs. It
recomputes the finite spectra, resolved H data, complete canonical-source
census, symbolic family identities and native controls. The arbitrary-clock
and arbitrary-parameter statements additionally use the written proofs.
