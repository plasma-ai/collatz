---
name: research/models_computation/ct_finite_orbits/evidence/verify/two_generators/report
title: Independent review of the two-transposition finite-orbit decision
desc: |
  Fresh-context adversarial examination of the complete two-generator
  decision theorem and implementation. The review found no substantive defect;
  separate arithmetic and graph checks cover all pairs through modulus eight
  and larger sampled inputs. No tier or acceptance grade is asserted.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T00:00:00Z
---

# Independent review of the two-transposition finite-orbit decision

***

## Subject and verdict

**Examination date:** 2026-11-03 UTC.

**Role:** independent mathematical reviewer, commissioned to try to refute the
whole decision claim. This is a focused review with no tier assertion or
acceptance grading.

**Frozen mathematical subject:**

- `wiki/research/models_computation/ct_finite_orbits/two_generators.md`, the
  mathematical body from “Target and notation” through “Examples and executable
  checks,” frozen on 2026-11-03 UTC.
- `wiki/research/models_computation/ct_finite_orbits/evidence/two_generators.py`,
  the complete implementation frozen on the same date.

The claim reviewed is that, given two individual canonical class
transpositions of the integers, the supplied finite algorithm decides whether
every orbit of their generated group is finite. A class transposition pairs
`r + m*k` with `s + n*k` for every integer `k`, with positive moduli, canonical
residues, and disjoint classes. The two generators may coincide. No uniform
bound on finite orbit sizes is required.

**Verdict: refutation-failed.** No counterexample, missing case, or unproved
essential implication was found in the complete decision argument. The finite
algorithm terminates and its mathematical criterion is correct under the stated
input convention. The supplied implementation agrees with the independently
derived calculations described below. This verdict neither asserts a tier nor
substitutes for any separately required acceptance process.

## Independence, assumptions, and reading scope

The review began in a fresh context, separate from construction of the argument.
Only the supplied frozen mathematical body and implementation were read, along
with the commissioned focused-review, independence, exact-subject, and durable
evidence rules in `docs/verification.md` and the supplied repository
instructions. No author discussion, working draft, earlier review, source card,
standing prose, or mutable canonical subject was read. No substantive
reconciliation was received during the review.

The argument was assessed as self-contained. Its elementary facts about integer
congruences, cyclic groups, and degree-two graphs were checked directly. No
Iskra theorem, finite-order bound, universality result, or Kohl table entry was
assumed. External primary sources were not retrieved: the historical attribution
to Iskra and the comparison with Kohl's published table are outside this
report's source-verification scope. The numerical census, the displayed maps,
and the unbounded finite-orbit property of the displayed example were checked
independently.

The conclusion concerns exactly two individual canonical class transpositions,
not two arbitrary products of class transpositions. Positivity of the moduli,
canonical residues, and disjointness within each generator are essential input
conditions, not conclusions of the decision procedure.

## Mathematical attacks and findings

### 1. Canonical partial maps: translations, signs, and both infinite directions

The first attack was to look for an infinite component of one partial affine
map whose domain and image are not nested. For

`F(r + d*t) = s + e*t`,

the stated integer affine coordinate

`Y(x) = (d-e)*x - (d*s-e*r)`

satisfies `d*Y(F(x)) = e*Y(x)`. Writing `e/d = p/q` in lowest terms, an infinite
forward trajectory when `q > 1` forces `q^j` to divide the fixed integer `Y(x)`
for every `j`; an infinite backward trajectory when `p > 1` similarly forces
arbitrarily large powers of `p`. If both exceed one, either trajectory therefore
has `Y(x) = 0`, which is a fixed point, not an infinite trajectory. This argument
uses integer divisibility and applies equally to negative integers.

The graph of an injective partial function has at most one incoming and one
outgoing edge at every vertex. An infinite component must contain an infinite
forward or backward trajectory. In particular, orientation cannot change along
an interior path vertex to evade the divisibility argument.

If `e = p*d` with `p > 1`, the image progression either lies inside the domain
or is disjoint from it. In the nested case the domain is forward invariant.
The proposed point `x = r+d` has

`F(x)-x = s+e-r-d > 0`.

Subsequent differences multiply by `p`, so this point gives a strictly
increasing infinite trajectory. The case `d = q*e` is the same argument for
the inverse. Equal moduli give either disjoint progressions or the identity,
because the residues are canonical.

This last condition resolves the principal potential exception: a nonzero
translation of one progression would have an infinite component without
proper containment, but equal canonical domain and image residues exclude that
translation. The proof separately establishes canonicity for every induced
partial map, so the exclusion is justified where the lemma is used.

### 2. The routing bound and exact pattern domains

Disjointness of the two classes of `a` implies their residues differ modulo
`g = gcd(m0,m1)`. Three occurring routing patterns would give three distinct
corners of the stated rectangle in a single coset of the cyclic subgroup
generated by `(n0,n1)`. Their differences put both `(delta,0)` and `(0,delta)`
in that subgroup, up to signs. If `delta` has order `h > 1`, these two elements
generate a subgroup of order `h^2` and exponent `h`, which cannot be cyclic.
This proves the bound for every modulus, including composite moduli. There is
no omitted `g = 1` input: two residue classes cannot be disjoint in that case.

The two pattern congruences express exactly that the two endpoints of a `b`
edge belong to the specified classes of `a`. Each linear congruence has either
no solution or one residue class; their intersection is empty or one residue
class by generalized CRT. The full pattern, not just a subset of its edges,
is therefore represented.

For its least nonnegative edge index `ell0`, the numerator defining the
contracted residue `r` is an integer multiple of `m_i`, greater than `-m_i`
and less than `n0*L`. Its step is the positive integer `n0*L/m_i`. These facts
give `0 <= r < d`; the same argument gives `0 <= s < e`. Thus the first use
of the canonical partial-map lemma is valid, including at negative indices.

### 3. Adjacent routing: could the extra matching join infinitely many paths?

Swapping the names of the two classes of `a` complements both pattern labels;
swapping the classes of `b` transposes the two labels. These operations, and
interchanging the generators, reduce every adjacent routing set to a subset of
`{00,01}` without changing either involution.

After contracting the `a` matching, pattern `01` is exactly one injective
partial map `F`. Pattern `00` gives a matching `E`: each contracted vertex
has only one `A0` point, and that point has only one `b` partner. Every endpoint
of `E` lacks an outgoing `F` edge because both would need the same `A0` point.

The attempted failure was an infinite chain of finite `F` components linked by
`E`. It cannot occur. A finite path component of `F`, including an isolated
vertex, has exactly one sink, and a directed cycle has none. Since `E` is a
matching on sinks, each finite `F` component can join at most one other finite
component. No bound on the sizes of those finite components is used.

An `F` loop consumes both original slots of its contracted vertex and cannot
have an `E` attachment. An `E` loop would identify two distinct `A0` points
with the same index, which is impossible. Duplicate original `a` and `b`
edges thus do not create an exception.

A `b` edge leaving the support of `a` adds a leaf: its outside endpoint has no
`a` edge and has already used its sole `b` edge. There are at most two such
leaves per contracted vertex. Points outside the support of `a` otherwise form
isolated `b` edges or isolated vertices. These additions and undoing the
contraction preserve component finiteness. Consequently, the equivalence with
finiteness of all `F` components is justified in both directions.

### 4. Opposite routing: fixed itineraries and possible omitted domains

When neither routing set is adjacent, the routing bound leaves exactly the two
opposite patterns in each set. For every step that remains in the common
support, the other generator's slot is therefore either always preserved or
always flipped, as encoded by the two `epsilon` values. The bit operations in
the proof are correct. Applying `a,b,a,b` returns both cell labels to their
starting values for all four possible pairs of `epsilon` values.

At each step, remaining in the common support is equivalent to entering the
single cell prescribed by these labels. There is no second admissible cell
silently discarded by the construction. With the branch sequence fixed, the
four-letter word is one positive rational affine formula in the original
integer. Every intervening membership condition becomes a linear congruence
after clearing denominators. A finite intersection of these conditions is
empty or one two-sided arithmetic progression. Its affine image is likewise
one arithmetic progression with positive integer step.

Canonicity of the image follows without assuming that the affine composition
has any particular slope. Each original generator preserves nonnegative and
negative integers separately: its paired class indices have the same sign.
If the domain is `r+d*Z` with `0 <= r < d`, then its two consecutive points
`r-d` and `r` map to `s-e < 0` and `s >= 0`. Hence `0 <= s < e`.
This also excludes a hidden nonzero translation when the four-step slope is
one, the most plausible way the partial-map criterion could have failed.

### 5. Infinite components, rays, and the four-step equivalence

An infinite connected component of the union of two matchings is an infinite
path or ray. Suppressing duplicate edges causes no problem: a duplicate edge
already uses both generators at both endpoints and therefore forms a finite
component on its own.

Every interior vertex of an infinite component is in both supports, and the
edge colors alternate. Remove a possible initial endpoint and advance by one
vertex if needed so the outward edge has color `a`. Following `a,b,a,b`
repeatedly then travels outward along the ray, without repetitions. Every
four-step block begins in the same cell and satisfies all of that cell's
domain conditions. It is therefore an infinite forward trajectory of one
fixed `H_ij`, not a sequence of different partial maps.

Conversely, each edge of any `H_ij` is a word in the original generators, so
an infinite component of that partial map lies in an infinite group orbit.
Backward trajectories are covered too, because the reverse four-letter word
retraces the same intermediate points. Together with the partial-map lemma,
these observations prove the claimed equivalence and exhaust the second case.

### 6. Arithmetic implementation, witnesses, and termination

The implementation's linear-congruence reduction divides by the appropriate
gcd before taking a modular inverse. Its generalized CRT formula uses coprime
reduced moduli and treats modulus one separately. Negative right-hand sides
are normalized by integer remainders. The divisions used to construct routing
maps are exact once the congruences have been solved.

For image restriction, `z = s+e*t0` with `0 <= z < L` and `0 <= s < e`
implies `0 <= t0 < L/e`. The refined domain residue is therefore canonical,
not merely congruent to a canonical residue. The affine move routine has the
required source-class precondition because the preceding restriction placed
its whole image in that class. Its output formula and new image step are
exact. The four-step routine implements every required intermediate cell
restriction and returns the correct final cell.

In the adjacent case, applying `b` and then `a` to the `A0` representative
of a contracted index realizes `F`; reversing that word realizes its inverse.
In the opposite case, the four-letter word realizes `H`, and reversing it
realizes its inverse. The selected witness is the canonical residue plus one
step in the expanding direction. Thus every negative classification supplies
the advertised integer and a word of length two or four with infinite
iterates. Reversing the class presentation of a generator changes its tuple
representation but not the generator itself.

The decision routine uses a bounded number of routing and partial-map
constructions and only terminating exact integer operations. It performs no
orbit search. The separate bounded trajectory routine can fail on an exhausted
bound; it is correctly presented as a consistency check and is not used to
justify a positive decision for an arbitrary input.

### 7. The examples and unbounded finite orbit sizes

Independent construction reproduces the four displayed maps for
`a = tau_{0(4),1(6)}` and `b = tau_{0(5),1(5)}`. Their slope ratios reduce to
`9/4` or `4/9`, so neither progression contains the other and all group orbits
are finite.

Unbounded orbit size follows directly, without an external source. For any
positive integer `N`, set

`x_j = 80 * 4^(N-j) * 9^j`, for `0 <= j <= N`.

For `j < N`, these points are in the domain `80*Z` of the cell `00` map and
`H_00(x_j) = x_(j+1)`. The points strictly increase. Their finite group orbit
therefore has at least `N+1` elements. This proves that finite orbit sizes in
this example are unbounded and confirms that the decision theorem does not
implicitly assume a bound.

For `a = tau_{0(2),1(4)}` and `b = tau_{0(3),1(3)}`, the independent
construction gives `0+6*Z -> 0+24*Z`. The point `6` expands under the specified
four-letter word, as claimed.

## Retained executable checks

The independent implementation is
`wiki/research/models_computation/ct_finite_orbits/evidence/verify/two_generators/independent_checks.py`.
It uses only the Python standard library, rejects assertion-disabled execution,
reads the subject from its canonical relative location or an explicit subject
argument, and writes generated results only to its sibling `output/` directory
or an explicit output directory. It regenerates all computations; it reads no
cached success record. The exact sampled pairs are also emitted as data.

The principal independent constructions differ from the supplied code:

- Routing is recovered by enumerating a complete period of edge indices,
  without a CRT solver.
- Four-step maps are formed by symbolic rational composition in the original
  variable. Their domains are constrained by complete finite residue lifting,
  rather than by intersecting and reparameterizing the current image.
- Direct generator evaluation checks the resulting domains and values at
  positive and negative points. Separate graph searches enumerate whole sample
  components; they do not infer finiteness from a trajectory cutoff.
- The adjacent case additionally checks disjointness of the same-slot
  matching's two endpoint progressions and disjointness of both from the
  outgoing partial-map domain.

The completed checks gave:

| Check | Exact coverage and result |
| --- | --- |
| Single partial maps | All 6,084 canonical maps with both steps at most 12: 5,712 finite-component cases and 372 cases with an infinite component. The criterion agreed throughout. |
| Finite partial trajectories | 76,104 starting points, checking both directions against the divisibility-derived finite bound. |
| Exhaustive generator pairs | All 15,225 unordered pairs, with repetition, from the 174 canonical class transpositions whose moduli are at most 8: 14,070 all-finite and 1,155 infinite-orbit cases. |
| Routing reductions | 15,117 adjacent cases and 108 opposite cases in that exhaustive set. All routing maps agreed with complete-period enumeration. |
| Symbolic four-step construction | All 432 maps in those 108 opposite cases, including empty maps; 28,679 direct domain-and-value checks. |
| Finite graph searches | 25,763 complete sample components in the modulus-six all-finite cases; none exhausted the 50,000-vertex search limit. |
| Presentation and sign symmetry | 19,320 generator/class-order checks and 2,415 checks under conjugacy by `x -> -1-x`. |
| Larger sampled inputs | 2,000 pairs with moduli at most 60, generated with `Random(184702)`: 1,985 all-finite and 15 infinite-orbit cases. All agreed; their opposite cases added 32 maps and 2,168 direct point checks. |
| Opposite-pattern coverage | The exhaustive and sampled inputs together exercised all four pairs of `epsilon` values. |
| Large integer inputs | 128 common affine embeddings `x -> Q*x+c`, with `Q = 10^40+87` and `c` equal to `0` or `Q-1`; all classification and witness checks agreed. Both verdicts were included. |
| Explicit examples | All four input pairs in the supplied program were checked independently. The unbounded finite-orbit family was also evaluated for `1 <= N <= 60`. |

Every negative result in these pair checks had its supplied word evaluated
directly for 40 strictly increasing iterations; the displayed infinite example
also underwent 100 iterations. These finite evaluations test implementation
consistency. The argument establishing infinite iteration is the invariant
progression and expansion proof above.

The modulus-six census independently reproduces 2,415 pairs, with 2,132
all-finite and 283 infinite-orbit cases; 2,391 use adjacent routing and 24 use
opposite routing. The fully crossing intersection type contributes 573
all-finite and 68 infinite-orbit cases. These counts confirm the subject's
numerical assertions, without separately checking their agreement with the
external published table.

The checks distinguish both sides of the claimed boundary. For instance,
partial maps `(0,2,0,4)` and `(1,2,0,4)` respectively have an infinite component
and only finite components, despite sharing the same slope. A procedure that
omitted the residue condition would fail the latter. The two displayed group
examples similarly reject either constant classification. Incorrect routing
residues, missing cell restrictions, and wrong witness orientation are tested
against separate enumerations or direct action.

## Findings and limits

No substantive defect or requested correction was identified. The reasoning
above audits every reduction needed for the whole decision claim, including
the essential use of canonical residues, signed integer behavior, parallel
edges, sinks, infinite rays, exact domains, and composition of the two cases.
The computation supports the implementation assessment but does not replace
that universal argument.

This review does not establish a useful complexity bound, a bound on finite
orbit sizes, a result for noncanonical pairings, or a decision procedure for
arbitrary products or larger generating sets. It does not independently verify
external source attributions. It makes no formal-proof, tier, or acceptance
claim, and it applies only to the frozen mathematical subject identified
above.
