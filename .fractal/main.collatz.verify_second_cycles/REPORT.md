# Second-Cycle Verification Report — pooled lots ALET + PERTIF

Lot A's pinned package is **refuted-as-stated**. The displayed tape-residue
and endpoint identities survive, but Lemma 2's explicit identification of the
canonical transported value with the seed's \(N\)-th anchor mantissa is false.
Lot B's pinned package is also **refuted-as-stated**. Its three displayed
periodic-tape rungs survive, but the final owner-grade consequence says the
record excludes eventually periodic words from the `TIF*` class, contradicting
both the theorem and the exact pure-period `1110` witness on the same page.

## Header block

- **Verify vehicle:** 'main.collatz.verify_second_cycles'
- **Branch:** 'main.collatz.verify_second_cycles'
- **Pinned commit:** '009a3af42b189bd38eb6cf0a99a102c5c69b9313'
- **Map:** \(T(x)=(3x+1)/2\) for odd \(x\), and \(T(x)=x/2\) for even \(x\).
- **Artifact custody:** every mathematical artifact below was read from an
  exact-path 'git archive' of the pinned commit into verifier-owned scratch.
  No mathematical file from either lot was read from a working tree.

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

The frozen Lot B artifact was:

~~~
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/_index.md
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/_index.md
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/main.py
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/periodic_tif.py
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/consequence_check.py
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/mutation_audit.py
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/output/consequence_check.json
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/output/consequence_check.py.log
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/output/periodic_tif.py.log
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/output/results.json
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/verify/README.md
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/verify/_index.md
math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/verify/lot_b_disjoint.py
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
above, the cited primary literature in Lot B's classical-contact check, and
this vehicle's own files was read.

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

### Iteration 107.2 isolation supplement (Lot B)

The verify PREPARE ran the same four controls before any Lot B mission write.
The command output recorded there was:

1. **Committed-clean and no merge.** `git status` ended with
   `nothing to commit, working tree clean`; no `MERGE_HEAD` existed, and
   `git log --merges main.collatz..HEAD` printed nothing. The later intended
   report/harness writes do not retroactively replace this boundary check.

2. **Merge-base unmoved.** PREPARE and the verdict-time recheck both printed:

   ~~~
   $ git merge-base HEAD main.collatz
   009a3af42b189bd38eb6cf0a99a102c5c69b9313
   $ git log --merges --oneline main.collatz..HEAD
   [no output]
   ~~~

   This is literal-hash equal to the first-iteration value and the freeze pin.

3. **Pin still resolves.** PREPARE's `git cat-file -e` succeeded; the
   verdict-time typed check printed:

   ~~~
   $ git cat-file -t 009a3af42b189bd38eb6cf0a99a102c5c69b9313
   commit
   ~~~

4. **Lot B came from the pin.** The fresh extraction used `git archive`, and
   the later listing of the same exact command printed:

   ~~~
   $ git archive 009a3af42b189bd38eb6cf0a99a102c5c69b9313 \
       math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif \
       math/lemmas.md | tar -tf -
   math/
   math/lemmas.md
   math/spine_potential/
   math/spine_potential/L527_g1_tower_kill/
   math/spine_potential/L527_g1_tower_kill/leads/
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/_index.md
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/_index.md
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/consequence_check.py
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/main.py
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/mutation_audit.py
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/output/
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/output/consequence_check.json
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/output/consequence_check.py.log
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/output/periodic_tif.py.log
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/output/results.json
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/periodic_tif.py
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/verify/
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/verify/README.md
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/verify/_index.md
   math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/verify/lot_b_disjoint.py
   ~~~

The subscription and inbox controls remained empty:

~~~
$ fractal radio subs
sub_id,node,target,channel,created_at
$ fractal radio messages --json
0 unread (0 total; --all shows everything)
[]
~~~

There were no inbox arrival UUIDs and no KILL/STOP directive. The attack list
was frozen before the first-cycle `evidence/verify/` files were opened; its
SHA-256 is
`dea242edb3f003cc43d0395340793a7de8ee03c518611e1acf4ccb5cd827b0f8`.

**Prior process-listing exposure, restated.** During COMMIT after Lot A's
verdict and audit, that step's mandated process listing printed one sibling
node's shell command line. It included the sibling branch label
`main.collatz.g2p.verify_g2p_pool7` and a fragment of its own `RECORD.md` about
an L582 adoption record. This was not an archive/corpus search; the content was
custody metadata about a Lot A dependency already classified from the live
ledger, and it disclosed no Lot A proof method, no Lot B artifact, and no Lot B
first-cycle method. It was recorded immediately, reported to the commissioner,
and no further sibling surface was opened or acted on. The 107.2 attack was
therefore fresh with respect to PERTIF.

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

### (a) Restatement

The package is an open lead and labels every rung Tier 0. Let `w` be a binary
parity word consisting of a prefix of length `L >= 0`, followed forever by a
block of positive period `p` containing `k` ones. Write `O_L` and `C_L` for
the prefix one-count and conductor and `C_p` for the conductor of the period in
tail coordinates. The three displayed rungs are:

1. for every such word, `DIV*(w)` holds exactly when `3^k > 2^p`;
2. in that regime, `D := 3^k - 2^p > 0` and
   `nu(w) = -(2^L C_p + D C_L)/(D 3^{O_L}) < 0`; for `L = 0`,
   `nu(w) = -C_p/D`;
3. a 2-adic integer has finitely many nonzero binary digits exactly when it is
   a nonnegative ordinary integer; a negative rational element of `Z_2` is
   therefore nonterminating.

The displayed consequence is universal on this inventory and carries no `H1`
hypothesis: every eventually periodic word on the `DIV*` rung satisfies
`TIF*`, so every `TIF*` counterexample is not eventually periodic (the page
calls it aperiodic).

The structured-numerator consequence is explicitly narrower. Eventually
periodic parity implies a rational 2-adic seed, but the reverse implication is
the Bernstein--Lagarias Periodicity Conjecture and is not imported. Hence the
page obtains no unconditional rational-seed classification and no
unconditional L568 weld. It also refutes bare rational/`TIF*` disjointness with
the pure period `1110`:

~~~
k = 3, p = 4, C_p = 19, D = 27 - 16 = 11, nu = -19/11.
~~~

This word is exact-rational, eventually periodic, in `DIV*`, and in `TIF*`.
Only the exclusion of eventually periodic words from the **`TIF*`
counterexample class** survives. Any extension to all rational seeds is
conditional on the open converse.

The classical-contact fence claims no novelty for the conjugacy, fixed-point,
or sign formulas. The primary Bernstein--Lagarias paper confirms the
implication direction and formulates equality as the Periodicity Conjecture.
L601 supplies vocabulary only: the page directly proves its finite-support
fact and does not consume L601's Tier-0 equivalence theorem.

The whole package contains one additional consequence surface. Its final owner
grade, while saying that the scope clause is carried “verbatim,” instead says
that the record excludes eventually periodic words from the **`TIF*` class**.
That sentence is part of this restatement and is not silently corrected. It is
the sentence refuted below. The package's evidence claims eight named author
checks (five plus three), three author mutations, and one preserved first-cycle
leg; all are bounded evidence and were rerun.

### (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all” — not applicable / no violation.** The
   universal eventually-periodic result has an exact block proof and no
   density premise.
2. **Induction presupposing termination — no violation.** The only induction
   implicit in the conductor identity is on finite word length.
3. **Probabilistic or averaging heuristic as proof — not applicable.**
4. **Circular use of a Collatz-equivalent statement — no violation.** The
   Tier-0 L601 equivalence is not consumed. `nu`, `DIV*`, and `TIF*` are
   definitional vocabulary, and the needed digit criterion is reproved.
5. **Exceptional sets dropped from density arguments — not applicable.**
6. **2-adic conjugacy misuse — no violation in the three theorem rungs.** The
   page derives a 2-adic rational and does not infer positive-integer
   realizability. It expressly leaves rational-to-periodic open.
7. **Finite verification overreach — no such inference.** The six author
   periods, 24 prefix cases, finite high bands, 254 second-cycle pure systems,
   and 1,922 prefix/period systems are all stated as bounded checks; the
   universal theorem rests on the symbolic proof below.
8. **Relaxed or averaged convergence substituted for the orbit — no
   violation.** `DIV*` is handled through the exact `P_N(1+S_N)` expression,
   not an averaged orbit.

Named patterns:

1. **Model-class transport instead of entailment — not applicable.**
2. **Uniformity over an infinite family from finite instances — no
   violation.** The all-word statement follows from a phase-wise geometric
   identity; the finite scripts are not offered as uniform proof.
3. **Consequence sentences are claim surfaces — violation, decisive.** Frozen
   `_index.md:156-161` excludes eventually periodic words from `TIF*`, whereas
   `_index.md:69-71` says all such `DIV*` words satisfy `TIF*` and
   `_index.md:103-111` supplies the exact member `1110`. The later owner-grade
   sentence is false as written.
4. **Sequence quantifiers carry inventory bounds — no separate violation.**
   The prefix/period inventory is explicit; `p >= 1` and `L >= 0` are the
   standard meanings of period and prefix. The refuting word is inside it.
5. **Reproducibility notes are claims — author and first-cycle run claims
   reproduce, but page-clause coverage fails.** All advertised counts and
   mutations reran. No author or first-cycle leg reads the false owner-grade
   sentence, so their passing output cannot warrant that consequence.
6. **Verdict words spelled in full — satisfied here.** The only verdict below
   is `refuted-as-stated`.
7. **Certified-bracket functions fail loudly — satisfied / otherwise not
   applicable.** The first verifier's capped Brent routine raises on cap
   exhaustion; no author bracket routine exists.
8. **Harness leg with no failing input — satisfied for every runnable leg.**
   The author mutations die at N1(i), B1, and B2; the first verifier dies on
   `--expect-period 5`; the new legs die on `--expect-cp 20`,
   `--expect-witness-num -18`, and `--expect-identical 0`.

The neighbouring dedupe-before-testing discipline is not applicable. The
neighbouring evidence-tests-its-own-clauses discipline **fails**: changing the
owner-grade class noun leaves the author driver's console and JSON byte-for-byte
unchanged. The commission's all-block checker term is not applicable to any
firing-certificate loop here; the new exhaustive loops have no early break and
visit every tuple inside their stated bounds.

An additional corpus-law finding does not drive the mathematical verdict:
`_index.md:36-39` cites a prior `.fractal/.../memory/verification_report.md`
path. That is a forbidden other-world/session reference under the anatomy.
Repair shape: replace it with the durable pinned commit and adopted corpus
keeper path, or remove the node-memory path; do not cite a node branch as the
load-bearing verification record.

### (c) Weakest steps re-derived

The attack families were fixed before first-cycle disclosure in
`verify/lot_b/attack_list_prefreeze.md`, SHA-256
`dea242edb3f003cc43d0395340793a7de8ee03c518611e1acf4ccb5cd827b0f8`.

**1. The `DIV*` dichotomy, with every prefix and phase.** Let the period block
be `b_0,...,b_(p-1)`, let `o_r` count its first `r` ones, and put
`q = 3^k/2^p`, `Q = 1/q`. For `N = L + mp + r`, `0 <= r < p`, exact counting
gives

~~~
P_N = (3^(O_L+o_r)/2^(L+r)) q^m.
~~~

If

~~~
B   = sum_(j<p, b_j=1) 2^j / 3^(ones through j),
B_r = the corresponding partial sum through phase r,
~~~

then splitting `S_N` into period copies gives the exact identity

~~~
S_N = S_L + (2^L/3^O_L) [B sum_(t=0)^(m-1) Q^t + Q^m B_r].
~~~

If `q > 1`, `P_N` tends to infinity on every phase, while `1+S_N >= 1`, so
`DIV*` holds. If `q < 1`, multiplying the displayed geometric sum by
`P_N` cancels `q^m Q^m = 1`; every phase of `P_N(1+S_N)` is bounded, and there
are only `p` phases. Equality would give `3^k = 2^p`, impossible for `p >= 1`
by unique factorization. Thus rung (1) is exact; the prefix changes constants,
not the dichotomy. This all-phase derivation is absent from the first-cycle
leg, which checks the multiplier and finite pure blocks.

**2. The periodic/prefixed seed formula.** For a finite bit word `v` of length
`m`, define its conductor directly by

~~~
C(v) = sum_(j: v_j=1) 2^j 3^(number of ones strictly after j).
~~~

Finite induction on the shortcut branches gives
`2^m x_m = 3^(O_m) x_0 + C(v)`. Closing the period at tail value `y` gives

~~~
(2^p - 3^k)y = C_p,
y = -C_p/D  when D = 3^k - 2^p > 0.
~~~

Pulling this value back through the prefix identity
`2^L y = 3^O_L nu + C_L` gives exactly

~~~
nu = -(2^L C_p + D C_L)/(D 3^O_L).
~~~

On the divergent rung, `k >= 1`, hence `C_p > 0`; also `C_L >= 0`, and every
denominator factor is positive and odd. Thus `nu < 0`. The third-route global
linear-system harness independently reproduces this without conductor
recursion, modular inverses, affine-map composition, inverse branches, or
orbit iteration.

**3. Finite support and the fatal class noun.** A finite 2-adic binary support
is literally a finite sum of nonnegative powers of two and hence a nonnegative
ordinary integer; conversely, every nonnegative integer has finite binary
support. A negative rational in `Z_2` cannot equal such an integer, so the seed
above has infinitely many nonzero bits. Therefore the correct consequence is

~~~
eventually periodic DIV* word  =>  member of TIF*
                                =>  not a TIF* counterexample.
~~~

It is the opposite of “excluded from the TIF* class.” The first cycle attacked
the affine fixed point, exact witness, finite pure blocks, and five prefixes,
but it never bound the owner-grade prose. The frozen comparison is
`verify/lot_b/first_cycle_comparison.md`; the semantic and page-mutation
families above are absent from that record.

### (d) Strongest attack

#### Exact contradiction

The false sentence is at frozen `_index.md:156-161`; the correct theorem is at
`:69-71`, the exact witness at `:103-111`, and the faithful scope clause at
`:134-138`. For period `1110`, direct polynomial evaluation gives

~~~
C_p = 3^2 2^0 + 3^1 2^1 + 3^0 2^2 = 9 + 6 + 4 = 19,
D = 3^3 - 2^4 = 27 - 16 = 11,
nu = -19/11.
~~~

The word is purely periodic. Since `27 > 16`, it is in `DIV*`. Its seed is a
negative rational 2-adic integer (denominator 11 is odd), so it cannot be a
finite nonnegative binary sum and is in `TIF*`. It is therefore a direct member
of the very class from which the owner-grade sentence excludes every
eventually periodic word.

All Lot B rerun blocks below use this fresh frozen-byte prelude from the
repository root:

~~~
PIN=009a3af42b189bd38eb6cf0a99a102c5c69b9313
LOT=math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif
ROOT=$(mktemp -d .fractal/main.collatz.verify_second_cycles/tmp/lot_b_report.XXXXXX)
git archive "$PIN" "$LOT" math/lemmas.md | tar -xf - -C "$ROOT"
~~~

The keeper leg is `verify/lot_b/semantic_contradiction.py` (SHA-256
`9ca190d65ad502b7ccdd5cbebb89ea0c5290775a74ab1ec514f0a0b47b7eabcc`).
From a fresh archive extraction `ROOT`, the exact rerun and printed output are:

~~~
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/semantic_contradiction.py \
    --root "$ROOT" --output-dir "$ROOT/reruns/second_cycle_semantic/output"
PASS S1 frozen page binds both theorem and owner-grade consequence :: sha_match=1 theorem=1 aperiodicity=1 correct_scope=1 false_grade=1
PASS S2 exact pure-period 1110 data :: p=4 k=3 C_p=19 expected_C_p=19 D=11 nu_num=-19 nu_den=11
PASS S3 1110 is eventually periodic, in DIV*, and in TIF* :: eventually_periodic=1 three_power=27 two_power=16 negative_rational=1 finite_support_impossible=1 TIF_star=1
PASS S4 owner-grade exclusion from the TIF* class is refuted :: owner_excludes_eventual_from_TIF_star=1 eventual_member_of_TIF_star=1 contradiction=1
CHECKS=4 FAILURES=0
RESULT PASS
~~~

Its named failing input is the wrong conductor `--expect-cp 20`:

~~~
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/semantic_contradiction.py \
    --root "$ROOT" --output-dir "$ROOT/reruns/second_cycle_semantic_negative/output" \
    --expect-cp 20
PASS S1 frozen page binds both theorem and owner-grade consequence :: sha_match=1 theorem=1 aperiodicity=1 correct_scope=1 false_grade=1
FAIL S2 exact pure-period 1110 data :: p=4 k=3 C_p=19 expected_C_p=20 D=11 nu_num=-19 nu_den=11
PASS S3 1110 is eventually periodic, in DIV*, and in TIF* :: eventually_periodic=1 three_power=27 two_power=16 negative_rational=1 finite_support_impossible=1 TIF_star=1
PASS S4 owner-grade exclusion from the TIF* class is refuted :: owner_excludes_eventual_from_TIF_star=1 eventual_member_of_TIF_star=1 contradiction=1
CHECKS=4 FAILURES=1
RESULT FAIL
SEMANTIC_NEGATIVE_RC=1
~~~

Repair shape: at `:158-159`, insert `counterexample` so the object is the
`TIF* counterexample class`; reconcile the surrounding quotation to the actual
scope clause and only then retain “carried verbatim.” This verifier did not
repair the frozen page.

#### Structurally disjoint reproduction

The author route recursively computes cylinder conductors and compares modular
2-adic residues. The first verifier composes scalar affine maps over
`Fraction`, constructs inverse prefixes, iterates the rational shortcut orbit,
and uses Brent cycle detection. The second-cycle reproduction instead places
all states in one cyclic system

~~~
2 x_(i+1) - 3^(bit_i) x_i = bit_i,   x_(L+p) = x_L,
~~~

and solves the global matrix by exact row reduction; an independent Bareiss
determinant checks the period divisor. It uses no modular inverse, conductor
recurrence, affine-map composition, inverse-branch walk, orbit iteration, or
cycle detector. Shared exact rational arithmetic is only the coefficient
domain, not the algorithmic primitive. This is structurally disjoint from both
earlier routes.

The leg is `verify/lot_b/linear_system_reproduction.py` (SHA-256
`84e4053661184627f8758e77a7d63817aacbeff001a1ad0123e6a73a39f2c5d9`).
It covers the retained fragments, not only the false passage: the one-way
logical bridge, `1110`, all pure blocks through length 7, every prefix through
length 4 crossed with every period through length 5, the prefixed formula and
sign, the gcd-23 out-of-`DIV*` word, and exact-rational/`TIF*` overlap.

~~~
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/linear_system_reproduction.py \
    --root "$ROOT" --output-dir "$ROOT/reruns/second_cycle_linear/output" \
    --max-period 7 --max-prefix 4
PASS R1 frozen-page binding :: sha_match=1
PASS R2 eventual-to-rational does not entail its converse :: eventual=0 rational=1 forward=1 converse=0
PASS R3 global cyclic-system solution for pure period 1110 :: seed_num=-19 expected_num=-19 seed_den=11 determinant=11 parities_match=1
PASS R4 lexicographic pure-period linear-system census :: max_period=7 systems=254 expected_systems=254 divergent=68 contracting=186 bad=0
PASS R5 exhaustive prefix-period global-system reproduction :: max_prefix=4 period_cap=5 systems=1922 expected_systems=1922 divergent=527 bad=0
PASS R6 gcd-23 witness lies outside DIV* :: p=11 k=2 three_power=9 two_power=2048 D=-2039 seed_num=20 seed_den=2039
PASS R7 retained TIF* and exact-rational-overlap fragment :: eventually_periodic=1 exact_rational=1 negative_Z2=1 finite_binary_support=0 TIF_star=1
CHECKS=7 FAILURES=0
RESULT PASS
~~~

The wrong expected witness numerator is its failing input:

~~~
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/linear_system_reproduction.py \
    --root "$ROOT" --output-dir "$ROOT/reruns/second_cycle_linear_negative/output" \
    --max-period 7 --max-prefix 4 --expect-witness-num -18
PASS R1 frozen-page binding :: sha_match=1
PASS R2 eventual-to-rational does not entail its converse :: eventual=0 rational=1 forward=1 converse=0
FAIL R3 global cyclic-system solution for pure period 1110 :: seed_num=-19 expected_num=-18 seed_den=11 determinant=11 parities_match=1
PASS R4 lexicographic pure-period linear-system census :: max_period=7 systems=254 expected_systems=254 divergent=68 contracting=186 bad=0
PASS R5 exhaustive prefix-period global-system reproduction :: max_prefix=4 period_cap=5 systems=1922 expected_systems=1922 divergent=527 bad=0
PASS R6 gcd-23 witness lies outside DIV* :: p=11 k=2 three_power=9 two_power=2048 D=-2039 seed_num=20 seed_den=2039
PASS R7 retained TIF* and exact-rational-overlap fragment :: eventually_periodic=1 exact_rational=1 negative_Z2=1 finite_binary_support=0 TIF_star=1
CHECKS=7 FAILURES=1
RESULT FAIL
LINEAR_NEGATIVE_RC=1
~~~

#### Evidence-clause mutation

`verify/lot_b/page_mutation_blindness.py` (SHA-256
`49b7ab4b1857b6edef7ace59c2902ddb34d321abb6ecdff417f753c5be1a8b90`)
changes exactly the false owner-grade class noun on a scratch page, runs the
unchanged author driver on false and repaired variants, and compares both
outputs.

~~~
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/page_mutation_blindness.py \
    --root "$ROOT" --output-dir "$ROOT/reruns/second_cycle_page_mutation/output"
PASS M1 frozen page and unique repair anchor :: sha_match=1 anchor_count=1 page_changed=1
PASS M2 author driver passes both false and repaired page variants :: false_page_rc=0 repaired_page_rc=0 false_page_pass=1 repaired_page_pass=1
PASS M3 owner-grade class noun is invisible to author evidence :: expected_identical=1 console_identical=1 results_identical=1 actual_identical=1
CHECKS=3 FAILURES=0
RESULT PASS
~~~

The leg itself fails on an instruction that wrongly expects different output:

~~~
$ python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/page_mutation_blindness.py \
    --root "$ROOT" --output-dir "$ROOT/reruns/second_cycle_page_mutation_negative/output" \
    --expect-identical 0
PASS M1 frozen page and unique repair anchor :: sha_match=1 anchor_count=1 page_changed=1
PASS M2 author driver passes both false and repaired page variants :: false_page_rc=0 repaired_page_rc=0 false_page_pass=1 repaired_page_pass=1
FAIL M3 owner-grade class noun is invisible to author evidence :: expected_identical=0 console_identical=1 results_identical=1 actual_identical=1
CHECKS=3 FAILURES=1
RESULT FAIL
PAGE_MUTATION_NEGATIVE_RC=1
~~~

#### Frozen author evidence: `periodic_tif.py`

Exact rerun:

~~~
$ (cd "$ROOT/$LOT/evidence" && python3 periodic_tif.py)
PASS N1(i) purely periodic: nu(w) = -C_p/D exactly, D = 3^k - 2^p :: p=11 k=8 div=True D=4513 C_p=50440; p=11 k=8 div=True D=4513 C_p=8065; p=5 k=5 div=True D=211 C_p=211; p=7 k=6 div=True D=601 C_p=1330; p=3 k=3 div=True D=19 C_p=19; p=13 k=9 div=True D=11491 C_p=306736
PASS N1(ii) DIV* holds iff 3^k > 2^p on purely periodic words :: p=11,k=8: 3^k>2^p=True P(1+S)@30p=1.798e+16; p=11,k=8: 3^k>2^p=True P(1+S)@30p=4.115e+15; p=5,k=5: 3^k>2^p=True P(1+S)@30p=5.185e+26; p=7,k=6: 3^k>2^p=True P(1+S)@30p=1.487e+23; p=3,k=3: 3^k>2^p=True P(1+S)@30p=1.410e+16; p=13,k=9: 3^k>2^p=True P(1+S)@30p=7.302e+12
PASS N1(iii) divergent-regime periodic words have nu < 0 and a nonzero bit in every high band checked :: p=11,k=8: nu=-11.176601 <0, ones in bits[250,300)=26; p=11,k=8: nu=-1.787060 <0, ones in bits[250,300)=24; p=5,k=5: nu=-1.000000 <0, ones in bits[250,300)=50; p=7,k=6: nu=-2.212978 <0, ones in bits[250,300)=18; p=3,k=3: nu=-1.000000 <0, ones in bits[250,300)=50; p=13,k=9: nu=-26.693586 <0, ones in bits[250,300)=24
PASS N1(iv) eventually periodic: nu = -(2^L C_p + D C_L)/(D 3^{O_L}) < 0, matching the raw residue at every depth checked :: 24 cases, all nu < 0
PASS N1(v) the gcd-23 witness word fails DIV* (2 ones per 11 letters) :: 3^2 = 9 < 2^11 = 2048; P(1+S) at N=110,220,330 = ['0.0098', '0.0098', '0.0098']

CHECKS=5 FAILURES=0
RESULT PASS
~~~

The content input that makes it fail is the mutation `D = 3^k + 2^p` in its
periodic conductor; the mutation audit below makes N1(i) fail first.

#### Frozen author evidence: `consequence_check.py`

~~~
$ python3 "$ROOT/$LOT/evidence/consequence_check.py" \
    "$ROOT/reruns/consequence_check/output"
PASS B1 the proved implication E=>R does not supply the open converse R=>E :: countermodel E=False, R=True, E=>R=True, R=>E=False
PASS B2 pure period 1110 has the exact rational tape nu=-19/11 :: k=3, p=4, C_p=19, D=11, residues_match=True
PASS B3 the exact-rational 1110 tape also satisfies periodic TIF* :: 3^k=27>2^p=16; high-band one-counts=[20, 20, 20, 20, 20, 20]
CHECKS=3 FAILURES=0
RESULT PASS
~~~

Reversing the implication makes B1 fail; adding one to the conductor makes B2
fail. B3 is also the author leg that directly contradicts the false owner
grade.

#### Frozen author evidence: `main.py`

~~~
$ python3 "$ROOT/$LOT/evidence/main.py" "$ROOT/reruns/main/output"
PASS periodic_tif.py :: checks=5 failures=0
PASS consequence_check.py :: checks=3 failures=0
PASS
~~~

The generated `results.json` was read back: both return codes were zero,
failure counts zero, required-substring lists empty, and the child hashes were
`6e73403aa5db7fa50eef823a91cf6d0b7c3b3de01d429d9fdd5893a1f84da5b2`
and
`979c2f409e5ebafd615bb91f0ba5c5c9fa1aff989e1c9d3ac58a538cfe7f5fe2`.
A nonzero child, missing `RESULT PASS`, positive failure count, too few checks,
or missing required label makes this driver fail.

#### Frozen author evidence: `mutation_audit.py`

~~~
$ python3 "$ROOT/$LOT/evidence/mutation_audit.py" \
    "$ROOT/reruns/mutation_audit/output"
PASS periodic_conductor: rc=1; failed=['FAIL N1(i) purely periodic: nu(w) = -C_p/D exactly, D = 3^k - 2^p :: (11, 2040, 22, 2836472, 3852280)']
PASS reverse_implication: rc=1; failed=['FAIL B1 the proved implication E=>R does not supply the open converse R=>E :: countermodel E=False, R=True, E=>R=True, R=>E=True']
PASS witness_conductor: rc=1; failed=['FAIL B2 pure period 1110 has the exact rational tape nu=-19/11 :: k=3, p=4, C_p=20, D=11, residues_match=True']
PASS
~~~

All three teeth fired nonzero at their intended named first checks. None passed
only through the mutation driver's permissive crash fallback. A surviving
mutation, duplicate/missing anchor, or zero mutant return is its failing input.

#### Frozen first-cycle evidence

Positive control:

~~~
$ python3 "$ROOT/$LOT/evidence/verify/lot_b_disjoint.py" \
    "$ROOT/reruns/first_cycle_positive/output"
PASS B1 affine fixed-point derivation of the 1110 witness :: map(x)=27/16*x+19/16; fixed=-19/11
PASS B2 Brent detection and forward-orbit word :: mu=0, period=4, expected_period=4, bits=[1, 1, 1, 0]
PASS B3 exact witness states, divergent multiplier, and nontermination sign :: states=['-19/11', '-23/11', '-29/11', '-38/11'], multiplier=27/16, fixed=-19/11<0
PASS B4 finite affine-composition cross-check :: blocks=502, divergent=105, contracting=397, bad=0
PASS B5 inverse-branch eventually-periodic construction :: prefixes=5, negative_seeds=['-19/11', '-38/11', '-49/33', '-623/297', '-5050/891'], bad=0
CHECKS=5 FAILURES=0
RESULT PASS
~~~

Required negative control:

~~~
$ python3 "$ROOT/$LOT/evidence/verify/lot_b_disjoint.py" \
    "$ROOT/reruns/first_cycle_negative/output" --expect-period 5
PASS B1 affine fixed-point derivation of the 1110 witness :: map(x)=27/16*x+19/16; fixed=-19/11
FAIL B2 Brent detection and forward-orbit word :: mu=0, period=4, expected_period=5, bits=[1, 1, 1, 0]
PASS B3 exact witness states, divergent multiplier, and nontermination sign :: states=['-19/11', '-23/11', '-29/11', '-38/11'], multiplier=27/16, fixed=-19/11<0
PASS B4 finite affine-composition cross-check :: blocks=502, divergent=105, contracting=397, bad=0
PASS B5 inverse-branch eventually-periodic construction :: prefixes=5, negative_seeds=['-19/11', '-38/11', '-49/33', '-623/297', '-5050/891'], bad=0
CHECKS=5 FAILURES=1
RESULT FAIL
NEGATIVE_CONTROL_RC=1
~~~

The first-cycle method attacked affine mathematics but never read the owner
grade. That is precisely the unshared attack family exploited here.

#### Committed-output cross-check

Committed output carried zero evidentiary weight and was opened only after the
fresh runs. Exact `cmp` of the regenerated periodic log, consequence log,
`results.json`, and `consequence_check.json` printed:

~~~
COMMITTED_SNAPSHOT_CROSSCHECK exact-byte agreement on 4 regenerated files
~~~

### (e) Dependency check

The live tier authority was captured only from parent committed bytes:

~~~
$ git show main.collatz:math/lemmas.md > "$ROOT/live_math_lemmas_main_collatz.md"
$ sha256sum "$ROOT/live_math_lemmas_main_collatz.md"
44d5b9cda1b636e42ec37f5a7e54358227f6382d6d32910d787c91749e43bb92
~~~

The path-scoped row query printed the following classifications:

- L260 and L261: proved, Tier 2, no stale mark; they carry the map convention
  and periodic-schedule formulas.
- L527, L528, and L529: open shells with no tier. L527 is the identification
  target and L528/L529 are commission foundations, not proved premises.
- L601: proved, Tier 0. The page uses definitions and directly proves the digit
  fact; it does **not** consume L601's equivalence theorem. Importing that
  theorem would fail item (e), but the pinned proof does not.
- L568: proved, Tier 0, cited as the weld target/currency; the page expressly
  denies that a weld theorem follows.
- L337: proved, Tier 0, named only in a kill-test inventory.

There is no batch-internal dependency and no citation cycle. Item (e) passes
under the verify charter's definitional-material reading. The exact
classification is preserved in `verify/lot_b/dependency_check.md`.

**Cross-lot check — not applicable by docket.** Lot A and Lot B are
independent, the Lot B page cites no Lot A result, and no cross-lot verification
ordering is required.

**Literature/chain fidelity.** Bernstein and Lagarias, [“The 3x + 1 Conjugacy
Map”](https://doi.org/10.4153/CJM-1996-060-x), pp. 1155–1156, state the known
one-way rationality inclusion and formulate equality as the Periodicity
Conjecture. This confirms the page's direction and embargo. A targeted later
primary-literature search found no resolution; that absence search is reported
cautiously, not treated as proof. Details are in
`verify/lot_b/literature_check.md`.

### Verdict

**refuted-as-stated.** The false owner-grade consequence at
`_index.md:156-161` is refuted by the exact eventually periodic `1110` member
of `TIF*`, already displayed at `:103-111` and independently reconstructed by
the semantic and global-linear-system legs. The first cycle missed this because
its executable leg never bound the page prose.

The following retained fragments survived: the all-phase `DIV*` dichotomy; the
pure and prefixed seed formulas; negativity on the divergent periodic rung;
finite-support equivalence; the correct exclusion from the `TIF*`
**counterexample** class; eventual-periodic-to-rational without its converse;
the `-19/11` exact-rational/`TIF*` overlap; the out-of-`DIV*` gcd-23 witness;
and the conditional, non-weld structured-numerator conclusion. This fragment
inventory does not change the whole-package verdict. It is a verdict on the
Tier-0 PERTIF lead package, not a refutation or proof of L527.
