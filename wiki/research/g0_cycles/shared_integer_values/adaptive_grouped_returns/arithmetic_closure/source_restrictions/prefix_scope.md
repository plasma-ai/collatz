---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/prefix_scope
title: "Prefix scope and the open cross-divisor supplier"
desc: "Exact local scope, parallel redundancy, full-prefix reconstruction and bounded tests."
created: 2026-10-29T05:11:14Z
updated: 2026-10-29T05:11:14Z
---

# Prefix scope and the open cross-divisor supplier

***

For a positive physical exponent prefix, put

    S_j = e_0+...+e_(j-1),
    c_0 = 0, c_(j+1) = 3c_j+2^S_j,
    x_j(M) = (3^j M+c_j)/2^S_j.

For odd integral M, x_j(M) is odd integral exactly when all j prescribed
valuations are correct. A first underestimate produces an even intermediate
value, whose following division cannot stay integral; an overestimate
produces a negative 2-adic valuation that all subsequent rows preserve.
At the terminal row, oddness also rules out an underestimate. Thus the
necessary and sufficient class is

    M = r_j mod 2^(S_j+1),
    r_j = (2^S_j-c_j) 3^(-j) mod 2^(S_j+1).

 If j* is the first j with 2^(S_j+1)>U,
there is at most one representative in 5<=M<U. One must check both
5<=r_j* and r_j*<U; a residue 1 or 3 is not a candidate in this interval.


For the present R_B sources, the simulation version needs at most one
complete physical period, not an unspecified number of repeated laps.
Write the true least rational phase as n/q in lowest terms. Its common
denominator divides D=2^e-3^k. Therefore

    q U <= k 2^e / 3 < 2^(2e+1),

since e=k+4N and k>=4. The full physical period has exponent sum 2e.
Its odd prefix class modulo L=2^(2e+1) is the class of n/q: q is odd,
and the actual rational cycle has all its prescribed 2-adic valuations.
If an ordinary M in 5<=M<U follows this entire word, then

    qM = n mod L,       |qM-n| < qU < L,

so qM=n. In lowest terms this forces q=1. Conversely, if q=1, its
actual least phase is a permitted integer and follows the word.

**Standing.** The full-prefix exclusion for a fixed word is equivalent to
q>1. Uniform simulation coverage on the specified source class is therefore
equivalent to GAP3a, the absence of an ordinary source in that class.
L8709, which uses only the specified image windows and empty sections,
implies GAP3a; its converse has not been proved. No strictly weaker-keystone
claim follows.

`evidence/util/native_and_prefix.py` checks the full-period congruence on
word_419h: q has 4532 bits, L has 9084 bits, and the least residue has
9083 bits and is above U. The proof of the displayed inequality is uniform;
the computation is its calibration, not its warrant.

## Local scope

Restrict throughout to points on the exact first connecting path. At every
rectangle, endpoint oddness and incoming mod-three conditions, together
with the four content conditions, are congruences after clearing dyadic
denominators. A candidate failing the image test is not in this necessary
integer section. At least one of its local congruences or an integrality
condition therefore fails at a prime among 2, 3 and the content primes.

Two qualifications are essential.

1. The exact connecting path is an equality, not a finite congruence.
   The local description applies after imposing it; the whole affine line
   cannot literally be described by the displayed finite congruences alone.
2. The required dyadic precision is not always 2^(s+1). The matched
   endpoints can require additional powers of two. On word_419h at cuts
   (0,14), the path exponent is s=17, but the X-section modulus is
   1572864=3*2^19. Here the second matching is (Y-1)/2. Its required
   oddness contributes the additional precision.

For a rational true point with denominator q, all these p-local conditions
hold for p not dividing q. Thus an inconsistency at the true rational point
must use a denominator prime. At a formal integer height, however, incoming
mod-three and dyadic conditions can fail before any new content information
is used. A difference between the candidate's and the true point's residues
at a content prime is not itself evidence that a necessary congruence fails
there.

The rational-reconstruction lemma is correct
provided 0<n/q<U, gcd(L,q)=1 and the combined conditions really imply
qM=n mod L. The inequality L>qU then forces qM=n. It says nothing
against a q=1 source: its actual integer remains in the allowed set.
The existence or size of a suitable combined modulus remains a supplier
obligation if it is not supplied by the full prefix of the full-prefix argument above.

### A strict window caused by incoming modulo three

For the [complete 419-return padding word](evidence/assets/word_419h.json), the actual rectangle (0,11) gives

    contents = (1,1,175099,1),  175099=23^2*331,
    (X,Y) = (30719,664301) + (49152,1062882) Z,
    H = -5252940 - 8404704 Z,
    gap = 3151764,   zero forbidden.

At the proposed candidate M=14335 the first path is ordinary and gives
Y=310007. Its four matched endpoints are

    14335, 310007, 28671, 2480057.

Every content divisibility holds. The four normalized differences are

    295672, -281336, 14, -2465722,

all integers. Their sum is H=-2451372, strictly inside the image gap.
The actual failed rows are incoming mod three: all four prescribed incoming
residues are 2, while X=1 mod3 and its opposite 2X+1=0 mod3.
Equivalently, 14335 has the correct residue modulo 2^14 for this path but
does not equal 30719 modulo 3*2^14. No factor 23 or 331 remains in that
section's X modulus. In fact the least possible ordinary X for this
section is 30719, already above U<17196.

This refutes the stated attribution of the witness to primes 23 and 331.
It does not refute the witness's exclusion, or prove that no other
rectangle uses genuinely extra odd content information.

### Nonmembership does not imply a strict image window

At rectangle (0,1) of the same source, the section is

    (X,Y)=(11,17)+(12,18) Z,
    H identically 0.

The pair (14335,21503) lies on the literal path but not in this section;
nevertheless its H is the allowed zero and excludes no height. Thus the
converse from a local inconsistency to an image-window certificate is
false even on the actual source class for an individual consumer. A
statement about the union over all rectangles would need its own proof.
The general assertion that a sound family covers *exactly when*
its local data is inconsistent is not justified by locality.

### Locality does not establish a uniform impossibility theorem

Soundness says that a hypothetical ordinary source satisfies every necessary
row. A contradiction proof may combine those rows with estimates that no
such source can satisfy. Showing that this would prove q>1 is the desired
implication, not an obstruction to proving it. Neither a proof-theoretic
restriction nor a countermodel for a uniform word-dependent argument was
supplied by this locality statement. It therefore does not restrict every
possible proof to checking one word at a time.

The two-block proof of L11793 is a concrete example of a local necessary
divisibility combined with a uniform word estimate. It does not prove
L8709, but it illustrates the precise missing kind of input that the
local description alone does not prohibit.

**Standing.** The qualified locality lemma and rational-reconstruction
lemma are proved. The fixed dyadic-modulus description and the claimed
23/331 explanation are false. The asserted obstruction to all uniform
proofs is unproved, and the reverse implication from inconsistency to an
individual strict window is false. L8709 remains open.

## Parallel-content redundancy

The first and third contents cannot add an odd congruence once their
respective endpoints are ordinary and the first literal path is imposed.
The first path gives

    2^s(Y-X) = C-(2^s-3^r)X.

Both right-hand coefficients are divisible by its content g_1, while
2^s is invertible modulo that odd content. The opposite matching
conjugates this path to the actual third segment, as an affine identity
in X. Its constant term agrees because the identity holds at the actual
source, and its slopes agree by the physical matching clocks. Thus the
same reasoning applies to g_3. No closure of a separately chosen point
is being assumed here.

Consequently any odd information beyond the prefix and the matched endpoint
rows must come from the two cross contents g_2,g_4. The word_419h witness
has g_2=g_4=1, so it was never a test of that additional information.

The cross-content test requires a candidate below U that passes incoming
mod three and the prefix minimum inequalities. A rectangle is examined
before that candidate leaves the prescribed physical word, and all four
matched endpoint parity/mod-three rows must pass before any failure is
credited to cross content. The test also checks the automatic g_1,g_3
conditions explicitly whenever a rectangle reaches this stage.

`evidence/util/cross_content_test.py`, seed 1943, tests 100 complete words
with N=419,A=1189. Ninety-nine lie in the stated missing-43 distinct-value
domain. Fourteen have 5<=r*<U. **None passes the incoming mod-three row.**
Thus this calibration did not reach an eligible cross-content test. It
provides no positive or negative verdict on uniform cross-content supply.
The script records the eligibility counts so that this cannot be reported
as a successful cross-content census.

**Standing.** Parallel-content redundancy is proved. The extra cross-content
supplier remains open. A harder count/height calibration is needed before
another finite test can distinguish its mechanism; merely repeating the
current counts will only rediscover ordinary-prefix rejection.



## Bounded denominator and combined-section tests



For odd q prime to three, an ordinary canonical anchor has
n=50q mod81 and is odd. Its next padding is forced:

    a=v2(n+q)-1,
    z=(n+q)/2^(a+1),
    n'=(3^(a+4)z+q)/128,

and n' is odd integral exactly when the numerator is 128 mod256.
The graph test enumerates every coprime canonical n with
1<=n<=1024q for every 1<=q<=1999, gcd(q,6)=1, then detects every
cycle contained in that box. It imposes no separate word-length cutoff.
An orbit leaving the box is explicitly outside its coverage.

`evidence/util/local_and_forcing.py` checks 3848336 starts and retains
28908 edges. Its only cycles are the three fixed anchors

    (q,n,a)=(175,83,0), (269,247,1), (295,737,2).

No nonconstant or missing-43 calibration is found. This is a complete
bounded graph computation, not a uniform small-q theorem. In particular,
it does not exclude a long small-q cycle with an anchor above 1024q.
The finite calibration is complete; the unbounded problem remains open.

### Combined sections and the idealized modulus

Define the combined-section modulus as follows. Pull a nonempty
section X_i=b_i+d_i Z back through X_i=(3^i M+c_i)/2^S_i. It gives

    3^i M = 2^S_i b_i-c_i mod 2^S_i d_i.

Divide by the coefficient gcd when possible and combine the resulting
ordinary-M congruences by generalized CRT. Denote the combined class
R mod L. An inconsistent pullback is an exclusion; otherwise this is
one specific L(w), not an unspecified product of content primes.

`evidence/util/combined_section.py` runs this construction on all 86736
rectangles of the complete coprime_contents_61 source. Its exact result
is in `evidence/output/combined_section.json`: all pullbacks are compatible,
L has 1497 bits, q has 652 bits, v2(L)=660, and L>qU. The least
nonnegative combined residue has 1496 bits and exceeds U. Thus the
combined ordinary-M congruences exclude this rational word's entire
height interval, even though every individual rectangle section is
nonempty. This supplies a reproducible first test of the modulus proposal.
A general lower bound L(w)>q(w)U(w)
for this combined-section definition remains unproved. Even such a bound
would pin a q=1 source to its actual integer; it would not by itself
exclude that source. The full-prefix argument above supplies
the reconstruction bound uniformly but still requires q>1 for exclusion.


The [[theory/g0_cycles/L11794_prefix_refined_image_gap/_index|prefix-refinement lemma]] supplies a conditional conversion from nonmembership to strict windows; the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/calibrations|complete-source examples]] state its scope.
