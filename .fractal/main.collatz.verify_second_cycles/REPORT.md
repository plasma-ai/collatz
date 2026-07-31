# Second-Cycle Verification Report — pooled lots ALET + PERTIF

Lot A's pinned package is **refuted-as-stated**. The displayed tape-residue
and endpoint identities survive, but Lemma 2's explicit identification of the
canonical transported value with the seed's \(N\)-th anchor mantissa is false.
Lot B is not adjudicated in this iteration.

## Header block

- **Verify vehicle:** 'main.collatz.verify_second_cycles'
- **Branch:** 'main.collatz.verify_second_cycles'
- **Pinned commit:** '009a3af42b189bd38eb6cf0a99a102c5c69b9313'
- **Map:** \(T(x)=(3x+1)/2\) for odd \(x\), and \(T(x)=x/2\) for even \(x\).
- **Artifact custody:** every mathematical artifact below was read from an
  exact-path 'git archive' of the pinned commit into verifier-owned scratch.
  No Lot A mathematical file was read from a working tree.

The frozen Lot A artifact was:

~~~
math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/_index.md
math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/_index.md
math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/main.py
math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/results.json
math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/verify/README.md
math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/verify/_index.md
math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/verify/lot_d_disjoint.py
math/lemmas.md
~~~

The dependency pages cited by Lot A and read from the same pin were:

~~~
math/g2_divergence/div/L582_finite_word_convergent_completion/_index.md
math/wall/wallb/d1/L260_schedule_rigidity/_index.md
math/g1_tower/L601_tape_infinitude_form/_index.md
math/g1_tower/L577_anchor_clearance_reduction/_index.md
math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index.md
math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index.md
math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/_index.md
~~~

The verdict-time tier authority was the committed live row set read by
'git show main.collatz:math/lemmas.md'. Governing, non-artifact context read
was 'README.md', 'wiki/anatomy.md', 'helm/orders.md',
'wiki/nodes/verify.md', 'wiki/nodes/node_types.md',
'wiki/nodes/node_authoring.md', 'wiki/nodes/steps.md', 'helm/chart.md', and
'wiki/approach_vetting.md'. No proof page or code tree other than those listed
above and this vehicle's own files was read. Nothing in Lot B's package was
read; only its commissioned name appears below.

## Independence

The four isolation facts were re-read from command output immediately before
filing this verdict.

1. **Committed-clean and no merge.**

   ~~~
   $ git status --short --untracked-files=no
   [no output]
   $ test -e "$(git rev-parse --git-path MERGE_HEAD)" || echo merge_head_absent
   merge_head_absent
   $ git log --merges --oneline main.collatz..HEAD
   [no output]
   ~~~

2. **Unmoved merge-base.**

   ~~~
   $ git merge-base HEAD main.collatz
   009a3af42b189bd38eb6cf0a99a102c5c69b9313
   ~~~

   This exactly equals the base recorded at the first PREPARE.

3. **Pin still resolves.**

   ~~~
   $ git cat-file -t 009a3af42b189bd38eb6cf0a99a102c5c69b9313
   commit
   ~~~

4. **Artifact came from the pin.**

   ~~~
   $ git archive 009a3af42b189bd38eb6cf0a99a102c5c69b9313 \
       math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport \
       math/lemmas.md | tar -tf -
   math/
   math/lemmas.md
   math/spine_potential/
   math/spine_potential/L529_no_divergent_orbit/
   math/spine_potential/L529_no_divergent_orbit/leads/
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/_index.md
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/_index.md
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/main.py
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/results.json
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/verify/
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/verify/README.md
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/verify/_index.md
   math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/verify/lot_d_disjoint.py
   ~~~

The first PREPARE found two auto-wired subscriptions to 'main.collatz'
(public sub-id 358 and outbox sub-id 357, both created
'2026-07-31T14:17:06.941Z'). They were removed before any feed was read; zero
messages were consumed. The final subscription probe printed only its header:

~~~
$ fractal radio subs
sub_id,node,target,channel,created_at
~~~

The inbox was empty at PREPARE and remained sealed. There are no arrival UUIDs
to list:

~~~
$ fractal radio messages --json
0 unread (0 total; --all shows everything)
[]
~~~

## Lot A — ALET (L529 lead all_low_endpoint_transport)

### (a) Restatement

The package is an open, no-id lead and labels every rung below tier 0. Given
any infinite binary word \(w=(\omega_0,\omega_1,\ldots)\) and any integer
\(N\geq0\), set

\[
O_N=\sum_{k<N}\omega_k,\quad A_N=3^{O_N},\quad Q_N=2^N,\quad
C_0=0,\quad C_{N+1}=3^{\omega_N}C_N+\omega_N2^N,
\]

\[
S_N=C_N/A_N,\qquad
R_N=[-C_NA_N^{-1}]_{Q_N},\qquad
a_N=(A_NR_N+C_N)/Q_N=T^N(R_N).
\]

Here \(R_N\in[0,2^N)\) is the unique realizer of the length-\(N\) prefix and
\(Q_Na_N/A_N=R_N+S_N\).

1. **THEOREM 1 (candidate proof; tier 0).** For every \(w,N\),
   \(0\leq a_N<A_N\), equivalently \(R_N+S_N<2^N\). Once the prefix contains
   a one, \(a_N=[C_NQ_N^{-1}]_{A_N}\), so the endpoint is the least, low
   representative; the dynamical recursion never takes the high
   representative. The all-ones word attains \(a_N=A_N-1=3^N-1\) for every
   \(N\), so the bound is sharp. No \(3x-1\) analogue is claimed.

2. In the anchor coordinates, positive depths \(d_i\) and positive intervening
   gaps \(g_i\) give

   \[
   D_{N+1}=D_N+d_N,\quad H_{N+1}=H_N+g_N+d_{N+1},
   \]

   \[
   C^a_{N+1}=3^{d_N}C^a_N+2^{H_N}(2^{g_N}-1),
   \quad P^a_N=3^{D_N},\quad Q^a_N=2^{H_N},
   \]

   with empty stage zero, and

   \[
   \bar r_N=[-C^a_N(P^a_N)^{-1}]_{Q^a_N},\qquad
   a^a_N=(P^a_N\bar r_N+C^a_N)/Q^a_N.
   \]

   Put \(G_N=\sum_{k<N}g_k\) and \(n_N=D_N+G_N\).

3. **LEMMA 2 (candidate proof; tier 0).** For every anchor word and every
   stage \(N\geq1\), \(H_N+d_0=n_N+d_N\);
   \(2^{d_0}\bar r_N-1\) is the tape residue
   \(R_{n_N+d_N}\) of
   \(1^{d_0}0^{g_0}\cdots1^{d_N}\); and on its orbit
   \(x_{n_N+d_N}+1=3^{d_N}a^a_N\). The page then explicitly says that
   \(a^a_N\) is that seed's mantissa at the \(N\)-th anchor.

4. **THEOREM 3 (candidate proof; tier 0).** For every anchor word and every
   stage, including stage zero, \(a^a_N\leq P^a_N\). Thus the cited
   high-lift alternative is confined to \(a^a_N=P^a_N\).

5. **THEOREM 4 (candidate proof; tier 0).** For every anchor word and every
   \(N\geq1\), the boundary \(a^a_N=P^a_N\) implies
   \(2^{g_{N-1}}\equiv1\pmod{3^{d_{N-1}}}\), hence
   \(2\cdot3^{d_{N-1}-1}\mid g_{N-1}\), and therefore \(g_{N-1}\) is even.
   The converse is expressly false. In the stated finite census, 7,134 of
   12,108 divisible cases are non-boundary, with stated smallest witness
   \(d=(1,1,1),g=(1,2),N=2\); there are 4,974 boundary cases, with stated
   smallest \(d=(1,1),g=(2),N=1\).

6. **COROLLARY 5 (tier 0).** The cited transfer page fences its object by
   \(3\nmid C^a_N\), equivalently odd \(g_{N-1}\). Theorem 4 therefore
   empties the equality/high-lift branch on that page's admitted words. Its
   proposed high-lift kill fires nowhere, and the low branch is identified
   with the already-filed coset route. The weakening-to-\(B\) and frontier
   rate marginals are untouched.

7. **THEOREM D (candidate proof; tier 0).** For every parity word and every
   \(N\geq0\),

   \[
   \operatorname{bit}_N(\nu(w))=(a_N+\omega_N)\bmod2,\qquad
   a_N=[C_NQ_N^{-1}]_{A_N}.
   \]

   On the expressly fenced class 'DIV*' and 'H1', TIF* is therefore
   equivalent to \(a_N\not\equiv\omega_N\pmod2\) for infinitely many \(N\).
   For fixed odd \(P\geq3\), \(\gcd(C,P)=1\), the zero-letter case is the
   fixed-modulus binary expansion of \(-C/P\); the one-letter case needs the
   \(+\omega_N\) correction.

8. **Scope fence.** The package claims no orbit exclusion, no
   Archimedean/2-adic comparison, and no consequence for L527, L528, L529, or
   Collatz. Theorem 1 is only normalization. Theorems 3--4 only re-scope a
   separate tier-0 lead.

9. **Evidence claims.** The author page claims exact-integer exhaustive
   evidence for all binary words of length at most 12 (8,190 words) and all
   anchor words with at most three gaps, depths at most three, and gaps at most
   six (54,486 stage-cases), with 17 checks, zero failures, 4,974 boundaries,
   12,108 divisible cases, 7,134 non-boundary divisible cases, and four
   advertised mutations firing. These are bounded evidence, not universal
   proof.

### (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all” — not applicable / no violation.**
   The universal statements have algebraic candidate proofs, not density-one
   premises.
2. **Induction presupposing termination — no violation.** Theorem 1 is
   induction on finite prefix length \(N\), with no orbit-termination premise.
3. **Probabilistic or averaging heuristic as proof — not applicable.**
4. **Circular use of a Collatz-equivalent statement — no violation.** L601's
   tier-0 equivalence theorem is not consumed; only definitions are imported.
5. **Exceptional sets dropped from density arguments — not applicable.**
6. **2-adic conjugacy misuse — no violation.** The tape claims use finite
   residues/digits, explicitly decline Archimedean transport, and do not infer
   integer realizability from a shift-space statement.
7. **Finite verification overreach — no such inference, but a coverage defect
   is filed.** The boxes are labeled bounded evidence. The false Lemma 2
   sentence is supported by a purported exact proof, not extrapolated from the
   box. Its evidence page nevertheless overstates the checked predicate.
8. **Relaxed or averaged convergence substituted for the orbit — not
   applicable.**

Named patterns:

1. **Model-class transport instead of entailment — not applicable.**
2. **Uniformity over an infinite family from finite instances — no
   violation.** Universal constants come from symbolic arguments.
3. **Consequence sentences are claim surfaces — violation, and decisive.**
   The displayed residue and endpoint equalities in Lemma 2 do not entail its
   “i.e.” sentence. The exact tuple \(d=(1,2),g=(1),N=1\) gives
   \(a^a_1=2\), which is even and is not the claimed anchor mantissa.
4. **Sequence quantifiers carry inventory bounds — no separate violation.**
   The refuting tuple is a finite, genuinely realizable anchor word inside the
   stated inventory. The error is canonical-representative transport, not a
   missing infinite-inventory fence.
5. **Reproducibility notes are claims — violation in coverage, not counts.**
   The documented command reproduces the 17 rows and counts, but the evidence
   page's claim that Leg 2 checks the “mantissa display” is false: it never
   tests terminal oddness, exact depth, the next zero, or actual block exit.
6. **Verdict words spelled in full — satisfied here.** The verdict below is
   written only as 'refuted-as-stated'.
7. **Certified-bracket functions fail loudly — not applicable.**
8. **Harness leg with no failing input — existing sites pass.** Every author
   report site was made to fail first under a content mutation, and both new
   reproduction mutations fail nonzero on named witnesses. The false mantissa
   clause instead has no evidence leg.

The neighbouring dedupe-before-testing discipline is not applicable. The
neighbouring evidence-tests-its-own-clauses discipline **fails** and is filed
under the strongest attack: the terminal-mantissa clause has no check.

### (c) Weakest steps re-derived

**1. Anchor-to-tape dictionary and exact terminal anchor.** The index identity
is correct:

\[
H_N=G_N+D_N+d_N-d_0,\qquad H_N+d_0=n_N+d_N.
\]

If \(x=2^{d_j}m_j-1\) begins an exact anchor block, \(d_j\) odd steps give
\(3^{d_j}m_j-1\). A gap of \(g_j\) even steps followed by the next depth
\(d_{j+1}\) gives

\[
2^{g_j+d_{j+1}}m_{j+1}
=3^{d_j}m_j+(2^{g_j}-1).
\]

Composition yields
\(2^{H_N}m_N=3^{D_N}m_0+C^a_N\). Solving this congruence makes
\(\bar r_N\) the least source representative and does identify
\(2^{d_0}\bar r_N-1\) with the finite tape prefix through the \(d_N\) listed
one-letters. It does **not** force the following letter to be zero.
Equivalently, it does not force the quotient \(a^a_N\) to be odd. Oddness is
exactly what is needed for \(d_N=v_2(x_{n_N}+1)\) and for time
\(n_N+d_N\) to be the even block exit. The proof at pinned lines 121--124
silently replaces “realizes this finite one-prefix” by “realizes the exact
anchor word through stage \(N\).” That implication is false.

**2. Boundary equality propagated backward.** For tape conductor \(A\), let
\(\delta=A-a\geq1\). Across a one-letter, the two endpoint-lift cases give

\[
\delta'=(3\delta-1)/2
\quad\text{or}\quad
\delta'=(3A+3\delta-1)/2.
\]

Hence terminal \(\delta'=1\) forces the first case and predecessor
\(\delta=1\); equality propagates backward through the listed one-prefix.
A zero-letter is multiplication by \(2^{-1}\) modulo odd \(A\), and after
\(d\) listed one-letters the endpoint is \(-1\bmod 3^d\). Therefore the
boundary \(a^a_N=P^a_N\), which is \(\delta=1\) at the relevant tape endpoint,
still yields

\[
2^{g_{N-1}}\equiv1\pmod{3^{d_{N-1}}}.
\]

Using L582(ii)'s exact order gives
\(2\cdot3^{d_{N-1}-1}\mid g_{N-1}\). This derivation uses the finite prefix
and equality, not the false assertion that the terminal quotient is odd.
Thus the counterexample refutes Lemma 2's semantic consequence without, by
itself, refuting the retained boundary implication.

**3. Digit formula and infinite-bit consequence.** Write
\(R_{N+1}=R_N+b_N2^N\), \(b_N\in\{0,1\}\). The two time-\(N\) endpoints are
\(a_N\) and \(a_N+A_N\); because \(A_N\) is odd,
\(\omega_N\equiv a_N+b_N\pmod2\). Thus

\[
b_N=(a_N+\omega_N)\bmod2.
\]

These \(b_N\) are precisely the binary digits of \(\nu(w)\). On the named
'DIV*' and 'H1' class, the page uses TIF* only as the definition that
infinitely many of those digits are nonzero. The iff therefore needs no
tier-0 theorem from L601.

### (d) Strongest attack

The attack list was frozen before the first-cycle record was opened at
'verify/lot_a/attack_list_prefreeze.md'; its SHA-256 is
'52d184a30b2ebb73c593049e086f9cefc694c8e04c94106e4719075321c3be17'.
The later route comparison is
'verify/lot_a/first_cycle_comparison.md'.

#### Exact counterexample

Take the valid one-hop anchor word

\[
d=(1,2),\qquad g=(1),\qquad N=1.
\]

Its stage-one coordinates are

\[
P^a_1=3,\quad Q^a_1=8,\quad C^a_1=1,\quad
\bar r_1=[-3^{-1}]_8=5,\quad a^a_1=(3\cdot5+1)/8=2.
\]

The canonical seed asserted by Lemma 2 is \(2\bar r_1-1=9\), whose shortcut
orbit begins

\[
9,14,7,11,17,26.
\]

It realizes the finite parity prefix \(1011=1^1 0^1 1^2\), and the displayed
identity is true:

\[
x_4+1=17+1=18=3^2\cdot2.
\]

But \(v_2(x_2+1)=v_2(8)=3\), not the declared terminal depth \(2\);
\(a^a_1=2\) is even; and \(x_4=17\) is odd, not the block exit. The tuple is
not a spurious formal word: the next representative \(m_0=5+8=13\), seed
25, has orbit

\[
25,38,19,29,44,22,
\]

with exact initial depth 1, exact gap 1, exact next depth 2, and odd next
mantissa \((19+1)/4=5\). Thus a genuine anchor word exists in the cylinder,
but its least representative need not preserve exact terminal depth.

The preserved exact certificate is
'verify/lot_a/anchor_mantissa_counterexample.py'. It fails nonzero if any
coordinate or orbit equality is lost, if the canonical terminal value becomes
odd, if seed 9 really has depth 2, or if seed 25 ceases to realize the exact
word. Exact rerun and printed output:

~~~
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_a/anchor_mantissa_counterexample.py
PASS canonical_anchor_coordinates :: P=3 Q=8 C=1 rbar=5 aa=2
PASS canonical_parity_prefix :: seed=9 orbit=[9, 14, 7, 11, 17, 26] prefix=1011
PASS displayed_endpoint_identity_survives :: x_4+1=18=3^2*2
PASS mantissa_consequence_is_false :: aa=2 is even; at time 2 depth is 3, and time 4 remains odd
PASS anchor_word_is_genuinely_realizable :: m0=13 seed=25 orbit=[25, 38, 19, 29, 44, 22] m1=5
LOT_A_REFUTATION_CERTIFICATE_PASS d=(1,2) g=(1) N=1 canonical_seed=9 aa=2 actual_depth=3 exact_anchor_seed=25 exact_mantissa=5
~~~

This refutes the explicit sentence at the pinned '_index.md' lines 109--110
and the proof assertion at lines 121--124. Repair shape: retain the finite
residue and endpoint identities, but delete the canonical-mantissa/whole-anchor
identification; or lift one further dyadic bit, require the next tape letter
to be zero (equivalently the terminal quotient odd), and choose the
corresponding representative rather than automatically choosing the least one.

#### Structurally disjoint reproduction

The disjointness triple is:

- **Author:** enumerate words, test two residue lifts by replaying \(T\), and
  use a bespoke \((D,H,C)\) anchor recurrence.
- **First verifier:** enumerate a word-prefix endpoint automaton and use
  materially the same bespoke anchor recurrence.
- **Second verifier:** enumerate seed residues and observe their words directly
  (no lift selection), then compose generic exact \(2\times2\) affine matrices
  and solve their congruences (no bespoke anchor-state update).

The second route cannot share a missed-lift/digit-selection bug with either
word-first route because it never selects a lift. Its matrix primitive cannot
share an index/update bug in the two custom anchor recurrences because it has
no such recurrence. This seed-first/matrix family is absent from the
preserved first cycle.

The runnable leg is 'verify/lot_a/repro_disjoint.py'. Each check throws the
first exact seed/word or \((d,g,N)\) that disagrees. It covers the retained
all-low/canonical/digit/tightness statements, displayed anchor/tape identities,
Theorem 3, the boundary implication, scope parity, all four author census
counts and smallest witnesses, and generated boundary cases beyond the author
bounds. It also inventories the omitted terminal-oddness predicate.

~~~
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_a/repro_disjoint.py \
    --max-seed-bits 17
PASS seed_first_tape {'seed_residues': 131072, 'unique_words': 131072, 'prefix_checks': 2359296, 'digit_checks': 2228224, 'canonical_checks': 2097153, 'nonempty_word_inventory': 262142}
PASS matrix_anchor {'stage_cases': 54486, 'boundary': 4974, 'divisible': 12108, 'nonboundary_divisible': 7134, 'intermediate_oddness': 107946, 'terminal_even': 22888, 'smallest_boundary': (4, (1, 1), (2,), 1), 'smallest_converse': (6, (1, 1, 1), (1, 2), 2), 'smallest_terminal_even': (4, (1, 2), (1,), 1, 5, 2)}
PASS large_order_boundaries {'cases': 48, 'max_order': 4374, 'max_gap': 13122}
LOT_A_SECOND_REPRO_PASS
~~~

The 22,888 even terminal transported values show the flaw is systematic. The
smallest is the witness above. Generated cases reach multiplicative order
4,374 and gap 13,122, beyond the author's \(d\leq3,g\leq6\) census.

Two discriminating mutations name the input that makes the leg fail:

~~~
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_a/repro_disjoint.py \
    --max-seed-bits 8 --mutate-drop-letter
LOT_A_SECOND_REPRO_FAIL seed_first_digit seed=1 prefix=0 letter=1 endpoint=0 digit=1 predicted=0
[return 1]

$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_a/repro_disjoint.py \
    --max-seed-bits 8 --mutate-anchor-carry-sign
LOT_A_SECOND_REPRO_FAIL matrix_anchor_residue d=(1, 1) g=(1,) stage=1 tape_R=1 expected=5
[return 1]
~~~

No firing-certificate loop over blocks is used, so the special
start-\(\leq p\) checker term is not triggered.

#### Frozen author evidence

The evidence page's command was run literally from the extracted frozen
evidence directory. Its output was read, not inferred from the return code:

~~~
$ python3 main.py --output results.json
PASS T1.all_low_endpoint :: words=8190 bad=0
PASS T1.canonical_form :: bad=0
PASS T1.closed_residue :: bad=0
PASS T1.three_never_divides_C :: bad=0
PASS T1.tight_at_all_ones :: length=12
PASS T1.mutation_sign_flip_fires :: fired=73758
PASS D.bit_rule :: bad=0
PASS D.bits_reassemble_R :: bad=0
PASS D.zero_letter_reduction :: bad=0
PASS D.mutation_drop_w_fires :: fired=45057
PASS L2.dictionary :: stage_cases=54486 bad=0
PASS L2.mutation_index_shift_fires :: fired=30489
PASS T3.aa_at_most_P :: bad=0
PASS T4.boundary_divisibility :: boundary_cases=4974 bad=0
PASS T4.no_boundary_in_scope :: every boundary case has g_(N-1) even, i.e. outside the g-odd fence
PASS T4.mutation_odd_version_fires :: violations=4974
PASS T4.converse_is_false :: divisible=12108 not_boundary=7134 smallest=(6, (1, 1, 1), (1, 2), 2)

checks=17 failures=0 words=8190 stage_cases=54486 boundary=4974
output=results.json
~~~

Before that scratch overwrite, a fresh output and the committed frozen
'results.json' were byte-identical:

~~~
committed_sha256=4656452b7d750ba6916b5e55659dded6151e697005808b545fc0bfb634254482
rerun_sha256=4656452b7d750ba6916b5e55659dded6151e697005808b545fc0bfb634254482
BYTE_IDENTICAL
~~~

Thus the numerical reproducibility statements are exact. They do not save the
package: 'L2.dictionary' checks only the finite parity prefix, residue,
endpoint identity, and ceiling. It never requires \(a^a_N\) odd, the final
declared depth exact, the next parity zero, or the stated time to be an even
block exit.

The preserved mutation audit 'verify/lot_a/mutation_teeth.py' mutates every
one of the 17 'report(...)' sites in a scratch copy. A fully reproducible
rerun first extracts the frozen author file:

~~~
$ tmp=$(mktemp -d .fractal/main.collatz.verify_second_cycles/tmp/mutation_rerun.XXXXXX)
$ git archive 009a3af42b189bd38eb6cf0a99a102c5c69b9313 \
    math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/main.py \
    | tar -x -C "$tmp"
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_a/mutation_teeth.py \
    --author-main "$tmp/math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/main.py" \
    --scratch-root "$tmp/mutation_runs"
MUTATION_PASS T1.all_low_endpoint :: tighten a_N < A_N to a_N < A_N-1; return=1 first_fail=T1.all_low_endpoint witness=N=0 already hits the changed bound; all-ones hits equality A_N-1
MUTATION_PASS T1.canonical_form :: shift the canonical residue by one; return=1 first_fail=T1.canonical_form witness=word 1 at its first post-one endpoint
MUTATION_PASS T1.closed_residue :: reverse the sign in the closed residue; return=1 first_fail=T1.closed_residue witness=a nonzero word prefix, e.g. word 1
MUTATION_PASS T1.three_never_divides_C :: replace the guarded prime 3 by 5; return=1 first_fail=T1.three_never_divides_C witness=word 11 has carry C_2=5
MUTATION_PASS T1.tight_at_all_ones :: replace 3^N-1 by 3^N; return=1 first_fail=T1.tight_at_all_ones witness=the length-one all-ones prefix
MUTATION_PASS T1.mutation_sign_flip_fires :: replace the planted +C residue by the correct -C residue; return=1 first_fail=T1.mutation_sign_flip_fires witness=every nonempty prefix then restores defining divisibility
MUTATION_PASS D.bit_rule :: delete omega_N from the checked digit rule; return=1 first_fail=D.bit_rule witness=seed-residue bit 1 at N=0 for word starting in 1
MUTATION_PASS D.bits_reassemble_R :: shift every reconstructed residue bit one place left; return=1 first_fail=D.bits_reassemble_R witness=any word with nonzero residue, e.g. word 1
MUTATION_PASS D.zero_letter_reduction :: flip the expected zero-letter parity; return=1 first_fail=D.zero_letter_reduction witness=any checked zero letter
MUTATION_PASS D.mutation_drop_w_fires :: replace the planted dropped-letter mutant by the correct rule; return=1 first_fail=D.mutation_drop_w_fires witness=every checked digit then agrees and the firing count becomes zero
MUTATION_PASS L2.dictionary :: compare the dictionary seed with tape time t_N-1; return=1 first_fail=L2.dictionary witness=d=(1,1), g=(1), N=1
MUTATION_PASS L2.mutation_index_shift_fires :: replace the shifted-time mutant by the correct time; return=1 first_fail=L2.mutation_index_shift_fires witness=every anchor tuple then makes the firing count zero
MUTATION_PASS T3.aa_at_most_P :: strengthen a_N <= P_N to a_N < P_N; return=1 first_fail=T3.aa_at_most_P witness=boundary d=(1,1), g=(2), N=1 has equality
MUTATION_PASS T4.boundary_divisibility :: double the claimed multiplicative order; return=1 first_fail=T4.boundary_divisibility witness=boundary d=(1,1), g=(2), N=1 has order 2, not 4
MUTATION_PASS T4.no_boundary_in_scope :: strengthen even gap to divisibility by four; return=1 first_fail=T4.no_boundary_in_scope witness=boundary d=(1,1), g=(2), N=1
MUTATION_PASS T4.mutation_odd_version_fires :: count odd rather than even boundary gaps as violations; return=1 first_fail=T4.mutation_odd_version_fires witness=all genuine boundary gaps in the bounded domain are even
MUTATION_PASS T4.converse_is_false :: replace non-boundary by the impossible a_N>P_N predicate; return=1 first_fail=T4.converse_is_false witness=d=(1,1,1), g=(1,2), N=2 is divisible and non-boundary
MUTATION_TEETH_PASS count=17
~~~

The mutation leg fails on any missing/duplicated site, any falsifying mutation
that exits zero, or any first failure not naming its target. All existing sites
therefore have teeth. The defect is the missing eighteenth semantic site:
terminal transported oddness/exact depth.

#### Frozen first-cycle evidence

The preserved first-cycle leg was rerun from frozen bytes:

~~~
$ python3 lot_d_disjoint.py --max-word-length 17
PASS endpoint_graph_all_low: 262142 prefix extensions through length 17
PASS endpoint_graph_digit_formula: moving-modulus digit failures=0
PASS endpoint_graph_tightness: the all-ones endpoint is 3^N-1 through N=17
PASS anchor_dictionary_and_ceiling: 173766 stage-cases checked by endpoint-state propagation
PASS anchor_boundary_law: boundary=15954, divisible=36495; every boundary passed
PASS anchor_converse_attack: non-boundary divisible cases=20541, smallest=(6, (1, 1, 1), (1, 2), 2)
LOT_D_DISJOINT_PASS
~~~

The command was issued from the pinned extraction's 'evidence/verify'
directory. Its documented mutation has teeth:

~~~
$ python3 lot_d_disjoint.py --max-word-length 8 --mutate-drop-letter
PASS endpoint_graph_all_low: 510 prefix extensions through length 8
FAIL endpoint_graph_digit_formula: moving-modulus digit failures=255
[return 1]
~~~

Calling its frozen anchor checker on the newly found tuple prints:

~~~
check_anchor_tuple((1, 2), (1,)) = (0, 0, 0, None)
~~~

So the first cycle accepts the refuting tuple: like the author leg, it stops at
the final listed one-prefix and never tests the next parity, exact final depth,
or oddness of the alleged mantissa. The second cycle therefore attacks
precisely a family absent from the first record.

### (e) Dependency check

The live ledger was read again at verdict filing:

~~~
L260 area=wall standing=proved tier=2 stale=False
L577 area=g1_tower standing=proved tier=1 stale=False
L582 area=g2_divergence standing=proved tier=2 stale=False
L601 area=g1_tower standing=proved tier=0 stale=False
L527 area=spine_potential standing=open tier=(blank) stale=False
L528 area=spine_potential standing=open tier=(blank) stale=False
L529 area=spine_potential standing=open tier=(blank) stale=False
~~~

- **L260(T1), tier 2:** the finite parity-vector bijection is load-bearing and
  satisfies clause (e).
- **L582(i)--(ii), tier 2:** \(3\nmid C_N\) and
  \(\operatorname{ord}_{3^d}(2)=2\cdot3^{d-1}\) are load-bearing and satisfy
  clause (e). The pinned page's “tier 1” label merely under-reads the live row.
- **L577(D), tier 1:** the block-exit identity is load-bearing and satisfies
  clause (e); it was also directly re-derived. The pinned page's “tier 0”
  label under-reads the live row.
- **L601, tier 0:** only the independently meaningful definitions of \(C_N\),
  \(\nu(w)\), and TIF* as infinitely many nonzero binary digits on the named
  word class are imported. The package does not consume L601's
  'L527 iff TIF*' theorem, positionality assertion, or H1-implies-DIV* note.
  This is admissible definition-only use.
- 'band_to_digit_transfer' and 'floor_forced_word_law' are tier-0 lead pages,
  but serve as coordinate/scope declarations and the explicit target being
  re-scoped, not as unproved load-bearing premises. Direct inspection confirms
  the quoted high/low branch, \(3\nmid C^a_N\) iff odd final gap, and low-branch
  coset identity. 'tail_fed_floor_instrument' is only contextual.
- L527/L528/L529 are identification targets, not premises.

Clause (e) therefore passes. There is no cross-lot dependency; Lot A and Lot B
are independent. The clean dependency chain does not cure the internal
counterexample.

### Verdict

**refuted-as-stated.**

The exact witness \(d=(1,2),g=(1),N=1\) refutes Lemma 2's explicit assertion
that the least cylinder representative's transported value is its \(N\)-th
anchor mantissa. It also refutes the evidence page's claim that Leg 2 checks
that mantissa consequence. Theorem 1, the finite tape-residue identity, the
displayed endpoint identity, Theorem 3's ceiling, Theorem 4's boundary
implication, Corollary 5's stated re-scoping, and Theorem D survived the
separate attacks recorded above; that fragment inventory does not change the
whole-package verdict. This is a verdict on the tier-0 lead package, not a
refutation or proof of L529.

## Lot B — PERTIF (L527 lead eventually_periodic_tif)

PENDING — next iteration.
