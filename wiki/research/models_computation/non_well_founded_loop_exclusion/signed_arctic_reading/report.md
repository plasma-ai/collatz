---
name: research/models_computation/non_well_founded_loop_exclusion/signed_arctic_reading/report
title: "Focused reading of the signed max-plus scalar obstruction"
desc: "Independent focused assessment of the scalar support, rate and integer-matching chain in L5354 and L5355."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T21:06:56Z
---

# Focused reading of the signed max-plus scalar obstruction

**Answer.** The scalar implication survives the focused adversarial reading.
Under the binary reading convention and finiteness hypotheses below, the
argument excludes a fixed positive scalar drop on every even step, every odd
step above 1, or every step above 1. The consumed sparse minimum-entry and
matching arguments can be justified in arbitrary finite dimension; they are
not inferred from finite support enumeration. The dependent translation in
L5354 does not invalidate its smoothing estimate.

The verdict is **refutation-failed within the focused scalar scope**. No tier,
whole-L1201 verdict, contextual AZ/YAH consequence, or proof of L526 follows
from this report. In particular, closing this scalar certificate class says
nothing by itself about the existence of Collatz cycles. Ordinary sum-product
real constructions are outside the exclusion, and their viability is not
established here.

## Subject and independence

The examination date is 2026-10-26. The subject was frozen on 2026-10-26 at
20:23 UTC. The reviewer was an isolated mathematical reader using gpt-6-astra,
with a fresh context and no participation in constructing the subject. The
reader used only the supplied extraction, its manifest, and permitted
operating instructions. No author notebook, prior verdict, live mathematical
subject, outside search, or substantive message was read. The subscription
listing was empty and the inbox listing reported a seal. The review did not
unseal it. There was no excluded exposure.

The exact question was whether L5354 and the support/rate/matching argument
of L5355 justify the scalar exclusion, treating their original finite-support
input as uncertain. The deciding tests were dependent-translation smoothing,
minimum finite-entry rates in sparse products, common support alignment, and
the negative-rate contracting case on one positive integer segment.

The retained [manifest](evidence/assets/manifest.json) maps the extraction to
the following source paths. Its revision identifier is omitted and its extract
paths are rebased into `frozen/`; the listed mathematical extracts are preserved
without substantive alteration under
`evidence/assets/frozen/`.

| Source | Extract and reading depth |
| --- | --- |
| `wiki/theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index.md` | [Statement field](evidence/assets/frozen/L5354_statement.md), inspected completely. |
| `wiki/theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_proof.md` | [Proof](evidence/assets/frozen/L5354_proof.md), Sections 1-4 re-derived; Section 5 inspected for scope and controls. |
| `wiki/theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/evidence/main.py` | [Program source](evidence/assets/frozen/evidence/main.py), inspected; not executed or imported. |
| `wiki/theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_index.md` | [Statement field](evidence/assets/frozen/L5355_statement.md), scalar clause inspected; contextual consequence excluded. |
| `wiki/theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_proof.md` | [Proof](evidence/assets/frozen/L5355_proof.md), Sections 1-5 checked to scalar scope; Section 6 inspected, with contextual and lexicographic consequences outside the verdict. |
| `wiki/theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof.md` | [Sections A-F](evidence/assets/frozen/L1201_A_F.md), C and E checked to the scope consumed, F's finite support alignment checked, A-B read for notation, D inspected but its separate U/W arithmetic theorem not certified. |
| `wiki/theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index.md` and `wiki/standing.md` | [Supplied statement and row](evidence/assets/frozen/premises.md.txt), inspected; no upstream theorem or tier taken as a premise. |
| `wiki/theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/evidence/main.py` | [Program source](evidence/assets/frozen/L5355_evidence.py), inspected; not executed or imported. |
| Focused convention | [Scope text](evidence/assets/frozen/scope.md), inspected completely. |

The independent reasoning is below. The separately written
[checker](evidence/main.py) uses only the standard library and rejects a
checkout on its import path. Its rerun command and finite coverage are in the
[evidence description](evidence/_index.md). Executable checks corroborate exact
identities and selected instances; the arbitrary-dimension and limiting claims
rest on the mathematical argument.

## Exact surviving hypotheses

Let `w(n)` be the canonical binary word of a positive integer with its leading
1 omitted, read from most significant to least significant digit. Every finite
binary word occurs this way, including the empty word. Let

    g(n) = u A_{w(n)} v

in max-plus arithmetic, with finitely many states, fixed real finite weights,
and missing entries equal to minus infinity. Initial and final entries are
fixed. The scalar must be a finite real number on **every** such word. An
affine scalar representation is included when its usual constant coordinate
gives such a finite word automaton.

The proposed certificate must satisfy, for one fixed `delta>0`,

    g(n) >= g(T(n)) + delta 1_E(n)       for every integer n>=2,

where `T(n)=n/2` for even `n` and `T(n)=(3n+1)/2` for odd `n`. The permitted
sets `E` are all even `n>=2`, all odd `n>=3`, or all `n>=2`. Weak descent on
the other parity is part of the hypothesis.

These are the premises that a proposed construction must supply. Finiteness
only on selected words, a different digit-reading convention, comparisons on
only a selected set of integers, margins tending to zero, and an interpretation
whose contextual comparisons have not been reduced to this scalar inequality
are outside this conclusion. The reduction from downstream syntactic orders
to these hypotheses is not assessed here.

No further assumption of positive matrices, synchronizing supports, rational
weights, independence of the endpoint pieces, or normality of individual
integer orbits is needed. The argument below supplies the consumed C/E input;
the whole statement of L1201 is not granted as an upstream theorem.

## 1. Dependent translation survives smoothing

For a fixed tail, swapping parity `01` to `10` in positions `j,j+1` changes
the inverse residue by `2^j 3^(-s-1)`, where `s` counts earlier odd steps.
Disjoint swaps retain all later odd counts. After conditioning on mixed-pair
locations and all other tail data, the top `V` bits have the form

    a + w sum_j e_j c_j  (mod N),
    N=2^V,  w=3^(-S),  v_2(c_j)=2j,

with independent fair coins `e_j`. The translation `a` can depend on the entire
early word and on `w`. Conditioning on `w` alone does not make `a` independent,
and the argument does not require that assertion.

For a probability measure `mu`, let `Q(mu)` sum the squared centered masses
of all cyclic intervals of length `lambda`. Expanding the square counts pairs
of atoms contained in the same translated interval:

    Q(mu)=E k_lambda(Z'-Z)-lambda^2/N.

Consequently translating `mu` by **any** `a` leaves `Q` unchanged, separately
for every early word. For a nonzero coin difference, the first differing pair
gives its exact valuation `2j`; terms of larger valuation cannot cancel it.
The powers of 3 modulo `2^V` form the two residue classes 1 and 3 modulo 8.
Multiplying that difference uniformly by this group therefore makes it
uniform on two cosets of the subgroup with step `2^(2j+3)`.

If `D` divides `lambda`, the average overlap `k_lambda` over any coset of the
subgroup of multiples of `D` is `lambda^2/N`: each residue class modulo `D`
occurs `lambda/D` times in the interval. With the packet's
`V=2I+b+g+1`, every step `D` divides `h'=2^(V-b-g)`, and hence
`lambda=h+h'`. Only equal coin choices retain the zero difference. Thus

    E_w Q(mu_w)=2^(-|J|)(lambda-lambda^2/N).

This identity is still true when the translate is chosen adversarially after
`w`, because it has already disappeared pointwise. Averaging the early
multiplier now costs at most `lambda` times its distance from uniform; it
does not require averaging a joint law of an independent translation.

For each cell of length `h`, there are `h'+1` interval shifts of length
`h+h'` containing it. These shift sets are disjoint for distinct cells. A
positive cell excess `delta_C` forces centered interval mass at least
`delta_C-h'/N`, so

    TV(cells(mu),uniform)
      <= 2^(-g) + sqrt(2^b Q(mu)/(h'+1)).

The estimate is uniform over translated cell partitions. Jensen's inequality,
the energy identity, and `E 2^(-|J|)=(1-p(1-p))^I` give the stated bound.
For fixed `V`, `S` modulo the order of 3 is the finite walk adding 0 or 1;
its positive uniform minorization in a fixed number of steps proves convergence.
The order of choices is `g`, then `I,V`, then the early length. Fixing an
initial parity word changes only a bounded prefix and a multiplier coset.

**Finding.** L5354's high-block marginal assertion is supported. It says
nothing about total variation of the whole biased word from a uniform word.
For later frequency estimates, partition a long digit interval into fixed
large chunks. Each chunk is a high block of a sufficiently long parity prefix.
Its expected short-window error is small by the marginal result and the
elementary variance estimate for a uniform chunk. Markov's inequality bounds
the average chunk error without independence between chunks. This supplies
the finite set of macroscopic frequency conditions consumed by L5355.

## 2. The sparse minimum-entry rate really is componentwise

Shift every finite digit weight by a common `W`, and initial and final weights
by constants, to obtain a nonnegative automaton

    h(w)=g(w)+W|w|+C.

All accepting paths of a word have the same length, so this equality is exact.
The shift is used for rate estimates; no dynamical inequality is imposed on
`h`. Finiteness on all words forbids a zero relation in the global support
monoid.

Here is the needed algebra, including the sparse cases. Choose an idempotent
`E` in the minimal ideal of the finite support monoid `S`. For `R=EXE`,
minimality gives `E=ARB`. Since `R=ERE`, sandwiching this equation yields
`E=(EAE)R(EBE)`. In a finite monoid with identity `E`, a product equal to the
identity makes all its factors units. Hence `ESE` is a group. A nonempty word
representing `E` can always be chosen by taking a suitable power if necessary.

Repeated factorization through `E=E^k` shows that every edge of `E` factors
through a reflexive class. The reflexive rows `beta_i` are the principal
upper sets of their class poset, and all rows are unions of them. An invertible
union-preserving action on this row family permutes its join-irreducible
elements, namely these principal rows. The permutation preserves their
inclusion order. Its finite order supplies paths both ways between a class
and its image, so both lie in the same original support SCC.

Now restrict to one strongly connected component `C` killed by no word. Its
own minimal-idempotent classes form an antichain. Indeed, if `i<j`, a path
from `j` to `i` gives a group element carrying `j` to a class at or below `i`.
An order-preserving permutation cannot carry an element strictly downward:
iterating to its finite order would give a strict order cycle. A path between
any two classes then proves transitivity of the permutation action.

For the product restricted to `C`, let `F(w)` and `f(w)` be its largest and
smallest **finite** entries. No-killing is needed here. With digit weights in
`[0,B]`,

    F(uv)<=F(u)+F(v),   f(uv)>=f(u)+f(v),
    0<=d(w):=F(w)-f(w)<=B|w|.

In particular `d` is subadditive. Set `s=inf_H E d(U_H)/H`. Splitting uniform
words into independent fixed-length blocks gives the upper-tail bound
`d(U_N)/N<=s+eta` with probability tending to one. The expectation is at
least `s` and the variable is bounded, so the lower tail also tends to zero:
if the upper threshold is `s+eta'`, the mass below `s-eta` is at most
`(eta'+B P(upper tail))/(eta+eta')`. Therefore `d(U_N)/N` converges to `s`
in probability. This part needs no irreducible-matrix convergence theorem.

The permutation argument forces `s=0`. The following makes its junction
choice explicit. Represent every group permutation by a word **beginning and
ending in `e`**, say `e x e`. Such representatives exist because the group
elements are exactly `EXE`. This padding is essential when trimming random
blocks: it separates the random junction permutation from the arbitrary
trimmed boundary words. An unpadded representative need not have that effect.
Padding is an available choice under the stated hypotheses, not a new
synchronization assumption.

Take `n+1` independent long uniform blocks of length `H`. Find occurrences
of `e` within `eta H` of both ends of each block; failure is exponentially
unlikely. At an `e` boundary, a lineage in class `i` can be routed to any
coordinate of its transported row at loss at most `B|e|`. The reason is that
the relevant pre-`e` row is a nonempty union of principal rows contained in
one principal row; the antichain property forces equality. Thus lineage
weights add across cores, up to a bounded error per `e` and the
`O(n eta H)` discarded boundary weights.

Choose the padded junction permutations independently and uniformly. Conditional
on all block contents, the boundary permutations are fixed and the junctions
still make the successive core permutations uniform. For centered squared
spread `Var(v)=sum_i(v_i-mean(v))^2`, transitivity gives

    E_pi Var(u+pi v)=Var(u)+Var(v).

The ideal sum of core vectors therefore has expected variance
`O(n r B^2 H^2)`. A total spread of order `s n H`, after sufficiently small
trimming errors, would force variance of order `s^2 n^2 H^2`.

One must still justify that a joined word has large spread if `s>0`. For each
fixed tuple of junction words, concatenation is injective from the full
length-`H` blocks into binary words of a length increased by at most `nJ`.
An exceptional fraction `delta` of uniform words pulls back to at most
`2^(nJ) delta`. First fix sufficiently large `n`, then choose this exceptional
fraction small, then choose the trimming fraction small and `H` large. The
spread concentration leaves a positive fraction of joined words with spread
of order `s n H`, contradicting the variance upper bound. No claim that the
joined words themselves are uniform is used. Thus `s=0`.

Finally, put `Lambda_C=inf_H E F(U_H)/H`. Since `E F(U_H)/H>=Lambda_C`
and `inf_H E d(U_H)/H=0`, some fixed `H` has
`E f(U_H)/H>=Lambda_C-eta`. Superadditivity and concentration of the
independent block sum give

    f(U_N)>=(Lambda_C-2eta)N

with probability tending to one. This is simultaneous for **every finite
entry**. Taking the maximum of any selected starting rows preserves that
lower bound whenever the resulting entry is finite. This checks the
minimum-rate input consumed from L1201 C, for real bounded nonnegative
weights and arbitrary finite dimension.

## 3. Why unequal interacting rates do not invalidate the comparison

At an occurrence of the global `e`, let `I` be the occupied reflexive upper
set. For a fixed exit `z`, only classes whose transported row can reach a
final state through `z` are eligible. The comparison rate is the maximum
`Lambda_C` over those eligible classes. The set is nonempty for a word with
finite scalar output. It is not the rate of the largest occupied component
without this exit test.

For the upper bound, partition a long word into a fixed number of small
macroscopic intervals. A maximizing path changes original SCC at most `D-1`
times; discard the intervals containing these changes. A killed SCC cannot
support an ordinary interval containing its killing word. Inside any other
SCC, average the subadditive `F` bound over all offsets of fixed-length
blocks. Nearly uniform overlapping-window frequencies bound the path's
weight by `(Lambda_C+eta)` times interval length, plus bounded end errors.
An occurrence of global `e` in that interval factors the path through an
occupied class in `C`. Transporting its row to the final `e` retains a path
to the actual exit, so its rate is at most the final eligible maximum.

For the lower bound, follow an eligible class of maximum final rate backwards
through the invertible row transports. It remains in the same original SCC.
In each separately nearly uniform long piece, fix a small deterministic
initial and final fraction and require an occurrence of `e` in each. Apply
the minimum-entry estimate to the deterministic middle piece for every
surviving SCC. This avoids silently asserting that a word selected by a
random stopping position is uniform. On this event, a path within the SCC
can connect the selected row boundaries and gains the minimum-entry lower
bound across the middle. Nonnegative omitted weights do no harm; omitted
lengths cost at most `O(B eta N)` in the comparison. The terminal `e` restores
all coordinates of the transported row. The same argument applies to the
next piece, and the fixed exit completes a finite accepting path.

There are only finitely many boundary supports and SCCs. Taking a union bound
makes these estimates simultaneous for all of them. The two long pieces may
be arbitrarily dependent, as may their bounded intervening and exterior
words. This supplies the consumed C/E comparison without assuming a complete
upstream theorem. All errors can be specified as an arbitrarily prescribed
absolute multiple of `N`, with a remaining constant depending on that
tolerance. No choice of tolerance is made against a hidden unbounded
coefficient of the same tolerance.

An exact stress test demonstrates both pitfalls. Take states `A0,A1,B0,B1`.
Every digit flips phase; on digit 1, `A_i` can additionally enter `B_(1-i)`.
Initial states are `A0,B1` and final states `A0,B0`. The finite edge weights
are listed completely in `fixture()` of the checker. The two recurrent
original SCCs interact in one direction and have rates `5` and `3/2`.
For `e=11`, its rows are

    {A0,B0}, {A1,B1}, {B0}, {B1}.

After the first digit 1, the terminal support cycle alternates
`{A0,B0,B1}` and `{A1,B0,B1}`. The former permits rate 5, whereas the latter
has comparison rate `3/2`: its occupied fast class cannot reach a final
state. For the word `(0011)^k 0`, the scalar is exactly `6k+4`, contradicting
any attempted lower bound assigning rate 5 solely because the fast class is
occupied. For `(0011)^k`, the full reducible product has spread at least
`14k`. Thus extending the minimum-entry lemma to the whole reducible product
would also be false. The frozen argument makes neither extension.

Within each component, for even length `N`, let
`X=sum_j (-1)^j(2w_j-1)`. The spreads are `8|X|` and `3|X|`; for independent
fair bits their second moments are `64N` and `9N`. The centers have rates
5 and `3/2`, with sublinear fluctuations. This independently exposes why
minimum-entry rates coincide within these sparse components despite their
periodicity, but not across them. The checker verifies the exact formulas
over all words of lengths 2, 4, 8 and 12.

## 4. Common support alignment has a uniform positive mass

In the deterministic automaton of reachable state subsets, an absorbing word
exists: send each remaining image state into a terminal SCC in succession.
Already terminal images stay terminal. For the cyclic classes `C_i` of all
terminal SCCs choose `a` minimizing `sum_i |C_i a|`. For any word `v`,

    C_i v a subset C_(i+|v|) a.

Summing the image sizes and using minimality forces equality in every class.
This proves the required alignment, even with several terminal components and
nontrivial periods. It does not assert that all supports synchronize to one
state.

Choose the minimum final comparison rate over every reachable terminal state,
and a fixed prefix taking the initial support to one minimizer `X0`. If its
terminal component has period `d`, choose the free length `L` with
`L+m=0 mod d`. For each fixed middle word `u` of length `m`, alignment says
that some state in the compatible cyclic class maps through `u a` to `X0 a`.
The uniform-digit Markov chain on this finite terminal component reaches every
compatible state with probability at least one fixed `c>0` at all sufficiently
large compatible times. This follows from a positive power of the transition
matrix on each cyclic class. Hence the steering probability is at least `c`
for **each** `u`, before choosing any approximation tolerance.

Besides the periodic test above, the checker changes the support digits so
that 0 flips phase and 1 preserves it, with one-way interaction on 1. In that
aperiodic terminal support chain, exactly half of the free words steer to the
selected minimum support for every intervening word. This checks 381
cylinders, using all middle words of lengths 0 through 6 and free lengths
2, 3 and 6. The general lower bound `c` is justified by the preceding finite
argument, not by these instances.

## 5. Both estimates can hold on one integer segment

Spell the fixed suffix `a e z` in `s` bits, retaining low leading zeros, and
call its residue `r`. Let `eta` be the first `s` parities of `r`. For a
Bernoulli parity block `sigma` of length `K`, set `m=s+K` and let `R` be
the inverse residue of `eta sigma eta` modulo `2^(m+s)`. Take

    n=Q 2^(m+s)+R,

where the canonical top word of `Q` is the fixed steering prefix followed by
`L` free bits, with `3m<=L<3m+d` and the required congruence. The first `m`
parities are `eta sigma`. The next `s` are again `eta`, and the bijectivity
of the parity cylinder gives

    n mod 2^s = T^m(n) mod 2^s = r.

Writing `o` for the number of odd steps gives the actual integer identity

    T^m(n)=3^o Q 2^s+T^m(R),
    0<=T^m(R)<2^(s+1)3^o.

Every point of this finite segment is greater than 1, since even repeated
division by 2 leaves at least `Q 2^s`. Thus all the assumed inequalities
apply along the same positive integer orbit segment. Uniformly in the free
bits, with `ell` denoting canonical length,

    ell(T^m(n))-ell(n)=o log_2(3)-m+O(1),
    ell(n)+ell(T^m(n))=O(m).

Bias `p=1/2` gives contraction and `p=3/4` expansion, with probability tending
to one. Both parity counts are a positive multiple of `m`. The source's free
high block is uniform; its low middle block has the window estimates from
Section 1. The fixed beginning and ending parity blocks affect only bounded
boundary pieces.

The endpoint, after removing its common suffix, is `Z=3^o Q+C_R`. Conditional
on the full parity word, `C_R` and `o` are fixed and `Q` ranges over exactly
`2^L` consecutive integers. Its low `L` endpoint bits are jointly uniform
because multiplication by `3^o` is a bijection modulo `2^L`.

For the high part `floor(Z/2^L)`, each interior value has a number of preimages
differing from `2^L/3^o` by at most one. Keep its lowest
`b=floor(o log_2(3))-Delta` bits. Rounding the preimage counts and grouping a
consecutive interval modulo `2^b` give variation
`O(3^o/2^L)+O(2^(-Delta))`. Since `L>=3m` and `o<=m`, the first term tends
to zero. Everything outside these two long pieces and the fixed suffix has
bounded length for fixed `Delta` and prefix. The two pieces need not be
independent. An absorbing support word occurs in the uniform low piece with
probability tending to one, making the endpoint's pre-suffix support terminal.

Let `A` be the event that the source is in its minimum configuration. Its
probability is at least `c`, conditional on every parity word. Choose all
window, rate, drift, and endpoint errors so that the union of bad events has
probability less than `c`. Then `P(A and all good)>0`. This is the required
simultaneous realization; separate typical endpoints would not suffice.

## 6. The signed correction and controls

Let `lambda_*` be the minimum nonnegative comparison rate and
`alpha=lambda_*-W`. At the simultaneous realization, subtract the shift at
the **two actual word lengths**. Absorbing the difference between word length
and canonical length into constants gives, for arbitrarily small `theta>0`,

    g(n) <= alpha ell(n)+theta m+C_theta,
    g(T^m(n)) >= alpha ell(T^m(n))-theta m-C_theta.

The endpoint may have a larger comparison rate; replacing it by the minimum
is valid even when `alpha` is negative, because its length is nonnegative.
If `alpha>=0`, use expansion; if `alpha<0`, use contraction. In both cases
`alpha(ell(n)-ell(T^m(n)))<=0`. Telescoping the assumed dynamical inequality
therefore yields

    delta c_p m <= g(n)-g(T^m(n)) <= 2 theta m+2 C_theta,

which is impossible after first choosing `2 theta<delta c_p` and then taking
`m` large. The same proof applies to either selected parity, because both
parity counts have positive linear lower bounds.

The checker constructs exact matched segments for the interacting-component
automaton, independently lifting parity cylinders by direct iteration.
Here lengths count the digits below the leading 1.

| Parity bias | Steps | Odd/even counts | Shift `W` | Minimum signed rate | Source/endpoint lengths | Source/endpoint scalar |
| --- | --- | --- | --- | --- | --- | --- |
| `1/2` | 514 | `264/250` | 10 | `-17/2` | `2059/1964` | `-17486/-9940` |
| `3/4` | 514 | `381/133` | 0 | `3/2` | `2059/2149` | `3044/3210` |

Both endpoints have suffix `11`. The first row contracts with negative
minimum rate, and the second expands with positive minimum rate. Both fail
weak descent for this explicit automaton. These witnesses illustrate the
sign logic and matching, not the universal asymptotic assertion.

The controls discriminate the hypotheses as required:

- For the expanding-only map `n -> 3n+1`, the one-state automaton
  `g(n)=-|w(n)|` has a drop at least 1. There is no contracting family to use
  against its negative rate.
- For even-only halving, `g(n)=|w(n)|` has a drop exactly 1. There is no
  expanding family to use against its positive rate.
- For the `3n-1` shortcut map, `5 -> 7 -> 10 -> 5` is an exact positive
  cycle above 1 with both parities. For the `5n+1` shortcut map,
  `13 -> 33 -> 83 -> 208 -> 104 -> 52 -> 26 -> 13` is another. A scalar
  uniform-drop certificate is already impossible on either cycle by
  telescoping. This is fully consistent with an obstruction to certificates.

## Findings and limits

The serious attacks were an arbitrarily multiplier-dependent translation,
sparse products with signed weights before the comparison shift, unequal
interacting component rates, phase-sensitive output eligibility, conditioning
introduced by trimming and joining words, a source event of only fixed
positive mass, correlated endpoint pieces, and negative-rate contraction.
The first survives by pointwise translation invariance. The sparse attack
requires componentwise rates and padded junction representatives. The matching
attack is answered by alignment before error tolerances and one union bound
on the shared parity/free-bit probability space. The negative-rate attack is
answered by subtracting the same shift at both distinct actual lengths.

The exact wrong extensions exposed by the four-state example are not claims
made in the frozen proof. No genuine missing mathematical hypothesis was found
in the inspected scalar chain. The explicit padding and deterministic-middle
choices above expand compressed proof choices available under its stated
hypotheses. They do not add primitivity, a dimension restriction, an upstream
accepted theorem, or an assumption about random integer trajectories.

The finite evidence checks cover 1,793 adjacent swaps through length 9,
20 overlap configurations with worst-case dependent translates, the specified
interacting-component products and steering cylinders, 33 endpoint marginal
counts, two matched long integer segments, and the controls. They neither
establish arbitrary dimension nor provide a useful effective convergence rate.
The supplied evidence programs were source-inspected only.

The scoped decision is therefore to exclude precisely the scalar construction
class stated above. Applying that decision to a particular contextual
interpretation still requires its scalar reduction and uniform margin. No
assessment of the excluded contextual and lexicographic consequences, no
whole-statement tier examination, and no independent verification of the
entire original L1201 theorem is claimed.
