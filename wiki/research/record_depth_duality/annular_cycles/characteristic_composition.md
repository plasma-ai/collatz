---
name: research/record_depth_duality/annular_cycles/characteristic_composition
desc: |
  The exact characteristic phase repairs continued-fraction word recursion.
  Full native source cylinders and coherent relative relations compose
  without restarting the endpoint; their all-scale growth law is open.
tags: []
sources: []
created: 2026-10-27T23:17:52Z
updated: 2026-10-28T00:20:46Z
---

# research/record_depth_duality/annular_cycles/characteristic_composition

***

Let c be the anchored exponent word from
[[research/record_depth_duality/annular_cycles/anchored_windows|the cut construction]],
and alpha=log2(3)-1. Anchored prefixes P_q=c[0:q] do not obey
the standard-word recurrence:

    P_2 P_2 P_1=BBBBB, whereas P_5=BBABA;
    P_12^3 P_5 differs from P_41 at position 13.

The repair is an exact shift of the infinite driver. For j>=1,

    c_j-1=floor((j+1)alpha)-floor(j alpha).

Thus c is one initial B followed by the characteristic word C_alpha,
with binary 0 relabelled A and 1 relabelled B. If
alpha=[0;a_1,a_2,...], define

    S_(-1)=B, S_0=A, S_1=A^(a_1-1)B,
    S_n=S_(n-1)^(a_n) S_(n-2), n>=2.

For n>=1 these are nested prefixes of c[1:], with lengths the
convergent denominators q_n. The first blocks are B, BA, BABAB,
BABABBABABBA. The initial B must remain separate; neither its
native image nor the original minimum may be reset between blocks.

## Word identity and its source

This specialization is the standard characteristic-word construction
in [[../library/lothaire_2002_algebraic_combinatorics_words/_index|Lothaire, chapter 2]],
Corollaries 2.2.20--22 and Proposition 2.2.24, chapter-file pages 65--67.
The convention matters when a_1=1: the prefix assertion used here is
for n>=1, since S_0=A is then not a prefix. The source's printed
unqualified wording about every S_n is not used at that endpoint.

For completeness, C_beta(n)=floor((n+2)beta)-floor((n+1)beta).
Complement E sends C_beta to C_(1-beta). The morphism
H:0->0,1->01 sends it to C_(beta/(1+beta)): the zero-based
position of its kth 1 is ceil(k/beta)-2; under H this position
increases by k, giving ceil(k/(beta/(1+beta)))-2.
Consequently theta_a=H^(a-1) E H sends C_beta to
C_(1/(a+beta)), with images 0^(a-1)1 and 0^(a-1)10.

For h_n=theta_(a_1)...theta_(a_n), induction gives
h_n(0)=S_n and h_n(1)=S_n S_(n-1). Applying h_n to the
remaining characteristic tail proves the prefix assertion, since both
images begin with S_n. Their lengths tend to infinity. This also
proves the infinite identity without any assumption about the native
integer maps or their long-term behavior.

The finite test bounds log 2 and log 3 by rational atanh series
with explicit tails. It certifies the partial quotients
1,1,2,2,3,1,5,2,23,2 and verifies the shifted prefix identity at
lengths 1,2,5,12,41,53,306,665,15601,31867 by exact bit lengths
of powers of three. This checks words, not larger endpoint ranges.

## Original-source CRT composition

Suppose U has row (r,v), modulus Q_U and numerator slope P_U,
and V has row (s,t), modulus Q_V and slope P_V. Solve

    h0=P_U^(-1)(s-v) modulo Q_V.

Since the P's are powers of two and the Q's powers of three, the
inverse exists. The concatenated row is

    r'=r+Q_U h0,
    v'=t+P_V(v+P_U h0-s)/Q_V,
    Q'=Q_U Q_V, P'=P_U P_V.

Writing the branch numerators as Q_U v-P_U r and Q_V t-P_V s
gives N_UV=P_V N_U+Q_U N_V. These equations preserve the
original source class and its exact image. To use them for the cut
question, carry all intermediate inequalities against the original
3m/2 as well. A terminal image alone does not encode the itinerary.
The existing full native CRT checks test this composition against
letterwise maps; the new characteristic identity supplies its correct
block sequence.

## Bounded relative relations

Let R_W(M) be the complete relation of starting and ending relative
triples that stay at diameter at most M through W. The
[[research/record_depth_duality/annular_cycles/relative_paths|common-base lifting lemma]]
makes R_UV exact relational composition: every finite sequence of
common residue choices has one native original base class. Use the
S_n recurrence on these whole relations, composing the initial B
separately to recover c. This does not claim that a free base class
contains any prescribed small m.

At M=96, recursive composition and independent letterwise construction
agree on every starting and ending tuple, giving:

| Block length | Nonempty starting rows | Relation edges |
|---:|---:|---:|
| 1 | 2556 | 5412 |
| 2 | 588 | 588 |
| 5 | 117 | 259 |
| 12 | 10 | 10 |
| 41 | 4 | 12 |
| 53 | 0 | 0 |

The length-5 block has fixed tuples (2,18),(16,18); the length-12
block has (4,40),(36,40). Apart from fixed tuples, the tested block
relations have no cyclic strongly connected components in this arena.
Nevertheless the actual combination S_5=S_4^3 S_3 followed by
S_4, namely S_6, has no survivor. At M=48, S_5 is already empty.
These exact finite results allow the relative-cycle counterexamples;
they do not prune them by a false per-block growth rule.

The [[theory/models_computation/L7971_characteristic_relative_return_exclusion/_index|complete cyclic carry theorem]]
excludes fixed relative triples at every diameter for the blocks of
lengths 41,53,306,665, and for all powers of the first three. This
strengthens the fixed-return test without changing the permitted
returns of the smaller blocks. Its
[[research/record_depth_duality/annular_cycles/carry_kernels|open-endpoint continuation]]
retains complete endpoint masses and the boundary defect; the derived
cyclic carry bound does not apply to arbitrary transients.

**Post-mortem and open input.** A phase-free recursion is false, but
the shifted characteristic recursion is proved. A positive charge for
every block is false, but incompatibility across a mixture of blocks
has a nontrivial finite first test. The remaining theorem would bound
the size or lifetime of the full relations at all scales, allowing
their individual returns and zero lifts. The
[[research/record_depth_duality/annular_cycles/relative_paths|quantitative supplier and its conditional consequences]]
state precisely how strong that bound must be. Row counts at M=96
do not supply it; no asymptotic conclusion or whole-target solution
is claimed.
