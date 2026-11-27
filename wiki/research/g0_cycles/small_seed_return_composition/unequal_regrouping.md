---
name: research/g0_cycles/small_seed_return_composition/unequal_regrouping
desc: "Uniform unequal-seed regrouping, certified nonunimodular defect pairs, and the missing arbitrary-word selection theorem."
tags: []
sources: []
created: 2026-10-26T11:21:50Z
updated: 2026-10-26T13:47:01Z
---

# research/g0_cycles/small_seed_return_composition/unequal_regrouping

***

The target remains [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The [[research/g0_cycles/small_seed_return_composition/_index|closed-return argument]]
shows why local integer descent and finite return lifts do not provide a global
contradiction. Here the complete numerator is retained through two integer
centerings. These are author arguments, with no independent verification.

Write A(Y)=(531441Y+607537)/131072 and B(Y)=(59049Y+70025)/65536;
[[theory/g0_cycles/L2903_expanding_small_seed_returns/_index|L2903 supplies their literal paired paths]].
Put F_j=B^j composed with A. Juxtaposition below is chronological.

## Whole argument and remaining supplier

A hypothetical nontrivial positive integer cycle has a primitive exponent word
with 2^e_i*x_(i+1)=3*x_i+1 and full conductor divisibility. The intended route is:

1. **[GAP A: source coverage]** Produce a globally closed word in the A/B
   return alphabet from the same source, or construct a different ordinary
   integer target with a strict decrease below the original source's rank.
   The local small-endpoint theorem does not cover all intervals, and these
   two particular intervals do not cover all remaining ones.
2. **[GAP B: arbitrary-word selection]** From that closed word, select a
   recursive pair to which a proved numerator bound applies. The pair must
   actually generate the cyclic word or an admissible decreasing integer
   target. Arbitrary reassignment of the word's blocks is insufficient.
3. **Held consumer.** Two integral centerings force divisibility of two
   positive numerators by the whole conductor. A strict product bound
   contradicts it. [[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_index|L2906 closes a uniform unequal-length seed family]],
   and the certificate below admits further specified pairs.

Closing both gaps would give a cycle contradiction through this route. They
are not discharged by a finite census of words. There is no established
strict-weakness classification for the restricted A/B supplier. The unrestricted
ordinary-integer decreasing-target supplier remains equivalent to L526; the
tool offered here is an explicit cross-difference core and two centered
divisibility conditions, not a claimed weaker keystone.

## Unequal lengths and the retained seed budget

For F=(pY+c)/q and G=(sY+b)/r define
kappa(F,G)=c(r-s)-b(q-p). At a positive integer fixed point of F^k G^l,
the full conductor D divides both K*E_k(F) and K*E_l(G), where K is the
2/3-free part of |kappa| and E_k(F)=(p^k-q^k)/(p-q). The four pair operations
(F,FG), (F,GF), (FG,G), (GF,G) multiply kappa by powers of two or three.

For seeds F_r,F_s with 0<=r<s, the invariant core is

    K=111031013*(65536^(s-r)-59049^(s-r))/6487.

The extra geometric factor cannot be discarded. L2906 controls it by retaining
the lengths of both seeds in the numerator estimate. If the complete word has
m A letters and n B letters, its total physical odd count is v=12m+10n;
the two current generators together still contain at least 24+10(r+s) odd
steps. This yields the product bound used in the proof. Far cells close
elementarily; the near-cell tail closes from m=40 under the qualified L328
measure, and its entire finite remainder is checked exactly.

This permits all unequal seed lengths and every depth of the four
concatenations. It does not permit arbitrary powers inside the pair grammar,
nor arbitrary interleavings over even a two-length alphabet.

## A certificate for new fixed seed pairs

There is a useful extension beyond that grammar. Let P,Q be any two nonempty
words over A,B, with nonzero kappa, and let v0 be their combined physical odd
count. Let K be the 2/3-free part of |kappa(P,Q)|. Suppose v0>=60 and

    2^(95*v0) > [720^2*K^2*v0^30]^30.                    (C)

Then every recursive pair obtained from P,Q by the four concatenations, and
every final positive two-run word in that pair, has a nonintegral positive
fixed point, under the same qualified L328 premise.

Here is the full argument. The core stays K. If the final physical count is
v, both seed blocks remain, so v>=v0 and the two current block counts have
sum at least v0. Each block's numerator and denominator are at most 2^(8b/5),
where b is its odd count. Its geometric sum is at most k times that bound
to power k-1. As k*l<=v^2, the two geometric numerators have product at most
v^2*2^[(8/5)(v-v0)]. The qualified lower bound for D and 3^12>2^19 give

    D^2/(K^2*E_k*E_l)
      > 2^[(47/30)v+(8/5)v0]/[720^2*K^2*v^30].        (D)

At v=v0, (C) makes (D) greater than one. It increases with integer v>=v0:
2^(47/30)>2 and (1+1/v)^30<=(61/60)^30<2. Thus the two required divisibilities
are impossible. This proof is uniform in recursion depth and powers once the
finite seed certificate is supplied; it is not a uniform supplier of seeds.

One can retain the exact multiplier instead:

    3^(2*v0)>720^2*K^2*v0^30.                          (C3)

The conductor ratio is then greater than
3^(2v)/[720^2*K^2*v^30*2^((8/5)(v-v0))], increasing for v>=60
because 9^5>2^13 and 61^30<2*60^30. This also proves the entire
recursive-family exclusion. The seeds F_4,F_44 satisfy (C3) and fail (C),
with v0=504 and a 655-bit core. None of these sufficient fixed-pair
conditions by itself supplies a split for an arbitrary word.

The initial word can also be checked exactly. Let V=v0+min(b_P,b_Q), and
suppose PQ itself has no positive integer fixed point. If

    2^(47*V+48*v0)>[720^2*K^2*V^30]^30,                 (C2)

then the same whole-family conclusion follows: PQ is the only output of
odd count v0, every other output has count at least V, and the ratio (D)
increases from V. This is also included in L2906. For P=B^7,Q=B^7 A, the
exact initial comparison and (C2) pass while (C) fails. It is necessary to
distinguish this chosen-pair failure from failure at every split of a word.
The initial exclusion is a checked hypothesis on the two fixed seeds. For an
arbitrary unknown source it would still have to be proved; assuming its
nonintegrality would not supply a uniform integer-cycle contradiction.

## Coverage failures and their arithmetic repairs

The word F_13 F_13 F_14 F_13 F_14 F_14 is outside the four-operation
grammar from (F_13,F_14), even after allowing arbitrary final powers and
cyclic cuts. A complete inverse parser removes a prefix or suffix equal to
the other component at each step; total length strictly decreases. It tests
every split into two powers. The word FFGFGG fails, while FG, FFGG and
FFGFG pass. Since both run lengths occur, another unequal seed pair cannot
generate this same A/B word.

That grammar failure is repairable arithmetically. Put F=F_13, G=F_14 and
take the new seeds P=F^2G, Q=FG^2. If F=(pY+c)/q and G=(sY+b)/r,

    kappa(P,Q)=q*s*(p*s+p*r+q*r)*kappa(F,G).

The new 2/3-free factor is essential. The exact seeds have v0=882 and a
495-bit core. They satisfy (C), so their whole recursive family is excluded
under L328. This repairs the displayed word without asserting grammar
coverage for arbitrary words.

The three-length word AB^12 AB^14 AB^16 is outside every unequal two-seed
grammar because its cyclic B runs have three distinct lengths. Its literal
paired source is primitive of odd period 912, has changing absolute half
height at most three and integral half differences, but its light and sum
coordinates have a 721-bit reduced denominator. A positive ordinary finite
shadow realizes the full macro word and all literal valuations, then fails
closure. Thus neither this rational package nor finite ordinary lifting
forces the two-length grammar.

This second word also admits an arithmetic repair: P=F_12 F_14 and Q=F_16
have v0=456 and a 287-bit core satisfying (C). All descendants of this fixed
pair are therefore excluded. The rational control is accepted by the
algebra, and ordinary closure is rejected by the stated divisor comparison.

## Post-mortem and next mathematical input

The attempt to obtain global coverage from a positive concatenation grammar
fails at actual primitive rational words, including one with only two run
lengths and one with three. Local ordinary lift conditions do not repair the
three-length failure. Enlarging the arithmetic consumer succeeds for both
specific defects: their nonunit cross-difference factors are small enough
relative to their combined physical length. Neither defect is evidence that
all new seeds satisfy (C).

The uniform assertion that every primitive positive-conductor word has an
actual split satisfying (C) is false:
[[theory/g0_cycles/L2270_no_uniform_split_core_certificate/_index|L2270 gives near and far words that fail at every split]].
The [[research/g0_cycles/small_seed_return_composition/split_certificate_failure|initial-cell and delayed-tail repair]]
excludes the recursive families of specified new pairs for both counterwords.
Retaining the exact multiplier does not make an unrestricted supplier true:
[[theory/g0_cycles/L2908_exact_three_split_barrier/_index|L2908 gives a far word failing (C3) at every split]].
Its order-13 de Bruijn tokens are AB^20 and AB^21. Every full cut core
exceeds 2^2821260, whereas 3^v has 2817531 binary digits. The entire
token family nevertheless has a direct integer exclusion: its seed-phase
fixed points lie in (18,21), and neither seed fixes the only admissible odd
integer 19. A specified initial-cell/delayed-tail pair also passes.

The next live construction must use ordinary source information, supply a
valid reduction to shorter seeds, or separate near-cell selection from a
different far-cell exclusion. Neither counterexample decides the near-cell
version of (C3). The delayed-tail repair still requires an independently
established exclusion of its initial word. Source coverage in GAP A also
remains. No proof or refutation of L526 is claimed.

There is an exact way to state the missing split estimate. At a cyclic cut
W=PQ, let Y0 be the fixed point and Y1=P(Y0), and let D be the full word's
conductor. The second centering with k=l=1 gives

    kappa(P,Q)=D*(Y1-Y0).

Consequently ordinary integrality makes every nonzero cut cross difference a
multiple of D. The 2/3-free part still contains D. A uniform certificate cannot
be obtained by discarding this ordinary phase-difference condition or by
bounding the real range alone. It must prove that some actual cut or a proved
recursive reduction supplies a sufficiently small core. Repetition can enlarge
an uncompressed cut core, while a valid recursive reduction preserves the
smaller seed core; the two estimates must not be identified.

The first finite selection test uses every primitive cyclic three-A word with
41, 42 or 43 B letters, up to cyclic rotation. For each word it evaluates the
2/3-free core at every pair of distinct macro phases. Each of the 946 words
has a pair satisfying (C). This finite success does not extend to unbounded
word length: the complete counterwords above fail every split. It supplies
neither the repaired uniform selector nor the missing original source
representation.

A second finite test retains 65 distinct primitive cyclic words with 3,4,6,8,12,20,32 or 64
A letters, using the smallest B count that makes the conductor positive.
The words include concentrated, nearly equal, shuffled and skewed run lengths.
Each has an explicitly retained cyclic split satisfying (C). The evidence
replays the literal split witnesses without needing to find an optimal cut.
This tests substantially different run profiles but supplies no uniform bound.

The [[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/evidence/_index|retained exact evidence]]
checks both defect certificates, the complete finite remainder of L2906, the
inverse grammar test, this finite split-selection test, the full three-length rational source and its ordinary
shadow. The positive 3x-1 and 5x+1 cycles and negative 3x+1 cycles are accepted
by the general fixed-point identities. The exclusions use the displayed
positive forcing-one macros, powers of three and the stated conductor bounds;
they are not asserted for a sign or multiplier replacement.
