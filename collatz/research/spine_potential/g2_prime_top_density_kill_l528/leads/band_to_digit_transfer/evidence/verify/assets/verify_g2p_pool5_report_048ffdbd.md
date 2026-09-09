# Six-lot frozen-docket verification report

**Outcome: Disproved.**

- **Verify vehicle:** `main.collatz.g2p.verify_g2p_pool5`
- **Author branch under audit:** `main.collatz.g2p`
- **Pinned commit:** `8ee55f1541b24c237907c71b685b8a01ad9d845a`
- **Filing state:** all six lots filed.
- **Frozen lead page read for lots 1–4:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index.md`
- **Frozen code/specification tree read for lots 1–4:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/evidence/`
- **Frozen L571 record pages/code read for lot 5:**
  `math/wall/wallb/d4_d5/L571_affine_collapse_repair/` at the docket pin,
  the same tree at judged row pin
  `bfee10d38d829b5326df0e757213070aea9bde8d`, and
  `.fractal/<main.collatz.g2p.verify_g2p_pool3>/REPORT.md` plus
  `.fractal/<main.collatz.g2p.verify_g2p_pool3>/harness/lot1_l571/` at
  committed pool3 record `50226448`.
- **Frozen L302 pages/code read for lot 6:**
  `math/wall/wallb/d4_d5/L302_tao_mechanism/_index.md`, `_proof.md`,
  `evidence/main.py`, `evidence/output/nu2_census.md`, and the repoint-only
  context
  `doors/sigma_variant_refinement/_index.md`.
- **Live dependency ledger:** `math/lemmas.md` as committed on
  `main.collatz.g2p`; all filings read it at parent commit
  `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50`.

## Independence

- **Committed-clean / no merge:** PREPARE ran before any verifier artifact was
  authored and found the branch committed-clean, with no `.git/MERGE_HEAD` and
  no merge commit in `main.collatz.g2p..HEAD`.  At filing, `git log --merges
  main.collatz.g2p..HEAD` still printed no commit; `git status --short` listed
  only this node's report/harness/memory/plan artifacts and no `math/`, `wiki/`,
  or `helm/` path.  The second filing recheck printed the same no-merge state
  and again listed only node-seed artifacts.
- **Merge-base:** PREPARE printed
  `8ee55f1541b24c237907c71b685b8a01ad9d845a`, equal to the pin.  The filing
  recheck printed `1ae4838ccfa078a325330a765e663cd1e7a69eb1`.  Cause probes
  identify that commit as exactly this vehicle's seed-init commit; `HEAD` did
  not move, and the parent acquired that commit through its outward merge of
  `main.collatz`.  No other verifier-branch commit entered the merge-base.
  The pin/hash, subscription, and inbox checks below remained green, so the
  standing pre-adjudication rule permits proceeding through this movement.
  PREPARE and filing for lots 3–4 both printed the same re-based hash, with no
  further movement.  Filing for lots 5–6 again printed that exact hash and no
  merge commit.
- **Pin resolution:** `git cat-file -e
  8ee55f1541b24c237907c71b685b8a01ad9d845a^{commit}` printed `OK`; the second
  filing's `git cat-file -t` printed `commit`.
- **Archive-only artifact:** PREPARE extracted `git archive
  8ee55f1541b24c237907c71b685b8a01ad9d845a` under the node's
  `tmp/pin_8ee55f15/`.  The extracted lead page and
  `git show 8ee55f1541b24c237907c71b685b8a01ad9d845a:<lead-page>` independently
  hashed to the same SHA-256,
  `3b03d6598cb2878d006f2c4ffecf5dc92fa1c9e43e5c9686c6fc3c912371ce1d`.
  The second filing repeated the two-hash comparison with the same result.  No
  target working tree was read.  Lot 5 and Lot 6 were independently
  re-extracted by bounded `git archive` commands; their complete SHA-256
  manifest is `tmp/execute/frozen_sha256.txt`.  In particular, the frozen L571
  and L302 cards hash respectively to
  `8cd4304a85f857503be7b72de0021df5ec49bf930c4cd6a399f6498c2a553dcb`
  and
  `05af58a3365bf75648f0972d4324eebd36b29fd7d09cc2e01bb63b29f3b33ebe`.
- **Subscriptions:** two auto-wired parent subscriptions were removed in
  PREPARE before any feed read.  Both first PLAN and filing-time
  `fractal radio subs --json` printed `[]`; PREPARE, EXECUTE, and filing for
  lots 3–4 again printed `[]`; the Lot-5/Lot-6 filing printed the empty
  header once more.  No subscription was added.
- **Inbox UUID log:** PREPARE, first EXECUTE check, and filing-time
  `fractal radio messages --all --json` for the first filing each printed
  `[]`; PREPARE, EXECUTE, and filing for the second filing again printed `[]`
  (0 unread/0 total).  There are no UUIDs to log.  No inbox body, reply,
  reaction, or feed was opened.  The final passive Lot-5/Lot-6 listing again
  printed `[]`.
- **Excluded material:** no author plan, memory, detached record, post-pin
  demand-law flank, or upstream working-tree artifact was read.

## Harness index

All verifier harness arithmetic is exact: Python arbitrary-precision integers
and `fractions.Fraction`, with no floats and no third-party package.

- `harness/lot1_digit_reverse.py`

  ```sh
  timeout 120s python3 \
    .fractal/<main.collatz.g2p.verify_g2p_pool5>/harness/lot1_digit_reverse.py \
    --alphabet-max 3 --hops 4
  ```

- `harness/lot2_backward_weld.py`

  ```sh
  timeout 120s python3 \
    .fractal/<main.collatz.g2p.verify_g2p_pool5>/harness/lot2_backward_weld.py \
    --max-modulus 63 --digits 6
  ```

- `harness/lot3_interface_identity.py`

  ```sh
  timeout 120s python3 \
    .fractal/<main.collatz.g2p.verify_g2p_pool5>/harness/lot3_interface_identity.py \
    --hops 9
  ```

- `harness/lot4_parity_certificate.py`

  ```sh
  timeout 120s python3 \
    .fractal/<main.collatz.g2p.verify_g2p_pool5>/harness/lot4_parity_certificate.py \
    --hops 10 --endpoint-lifts 4
  ```

- `harness/lot5_record_audit.py`

  ```sh
  timeout 120s python3 \
    .fractal/<main.collatz.g2p.verify_g2p_pool5>/harness/lot5_record_audit.py \
    --root .
  ```

- `harness/lot6_mechanism_census.py`

  ```sh
  timeout 120s python3 \
    .fractal/<main.collatz.g2p.verify_g2p_pool5>/harness/lot6_mechanism_census.py \
    --root . --level 14
  ```

`harness/README.md` states the route disjointness and a falsifying input for
every verifier leg.  Author-evidence reruns and their bounded commands are
listed in the corresponding strongest-attack sections below.

## Lot 1 (bdt§A) — restatement

The map convention is the positive \(3x+1\) shortcut map read at odd anchors
\(x=2^dm-1\); after \(d\) shortcut-odd steps and \(g\) halvings its exact hop
law has the positive Mersenne carry \(2^g-1\).  For every infinite sequence of
positive integer pairs
\((d_j,g_j)_{j\geq0}\), define \(D_N,H_N,C_N\) by the lead's recurrences and
put \(S_N=C_N/3^{D_N}\).  The telescope

\[
S_N=\sum_{k<N}\frac{2^{H_k}(2^{g_k}-1)}{3^{D_{k+1}}}
\]

converges in \(\mathbb Z_2\) to a value denoted \(S_2\).  Section (A) asserts,
for every \(N\geq0\),

\[
v_2(S_2-S_N)=H_N.
\]

Consequently the seed \(m_*=-S_2\) agrees with
\(-C_N3^{-D_N}\) modulo \(2^{H_N}\), while modulo \(2^{H_N+1}\) its exact next
bit is represented by
\((2^{H_N}-C_N)3^{-D_N}\).  Thus the finite rational and seed first differ at
bit \(H_N\).  The assertion is for general positive \(d,g\); gap one is only a
specialization.  It does not identify the real and 2-adic limits.

## Lot 1 (bdt§A) — checklist

**Canonical modes**

1. **“Almost all” upgraded to “all”: passes.**  The argument is pointwise in an
   arbitrary word and \(N\); it invokes no density statement.
2. **Induction presupposing termination: not applicable.**  Only a finite
   telescope and a convergent 2-adic tail are used.
3. **Probabilistic/averaging heuristic: not applicable.**
4. **Circular use of a Collatz-equivalent statement: passes.**  The identity is
   formal algebra for arbitrary positive \(d,g\), not an orbit-kill premise.
5. **Exceptional set dropped: passes.**  Positivity \(d_j,g_j\geq1\) is stated
   in Conventions and is preserved throughout.
6. **2-adic conjugacy misuse: passes.**  The proof remains in
   \(\mathbb Q\subset\mathbb Q_2\), and explicitly refuses to equate the real
   and 2-adic limits.
7. **Finite verification overreach: passes.**  The finite checks are described
   as checks; the generality comes from the written parity proof.
8. **Relaxed/averaged convergence substituted for an orbit: not applicable.**

**Named patterns**

1. **Model-class transport instead of entailment: not applicable.**
2. **Infinite-family uniformity inferred from finite instances: passes.**  No
   numerical constant is inferred; \(H_{k+1}-H_k\ge2\) is uniform directly
   from the quantified hypotheses.
3. **Consequence sentences: passes.**  The telescope, exact valuation, both
   congruences, sharp cutoff, general-\((d,g)\) scope, and
   real/2-adic-separation sentence were attacked separately.
4. **Sequence inventory bounds: passes.**  The inventory is explicitly every
   infinite positive-\((d,g)\) word; no realizability claim is smuggled into
   this algebraic lemma.
5. **Reproducibility notes: mathematical legs pass, one ancillary prose defect
   found.**  The frozen `main.py`, `independent_verify.py`,
   `r1_digit_extraction.py`, `review_audit.py`, and, after the documented full
   primary setup, `independent_audit.py`, all printed their pass sentinels.
   However the evidence-page phrase “all stdlib exact integers/Fraction” is
   literally false: `review_audit.py:171` computes
   `math.log2(rbar + float(SN))`.  The value is assigned to `lhs` and never
   consumed, so this is a non-load-bearing evidence-description/dead-code
   defect rather than a defect in (A).
6. **Verdict spelling: satisfied in the verdict section.**
7. **Certified-bracket loud failure: not applicable.**
8. **Decoration leg: author defect noted, verifier legs pass.**  The unused
   floating `lhs` has no failing input and should be deleted or made
   exit-determining.  Every verifier leg names and fires a mutation.

**Pointed-elsewhere disciplines**

- **Dedupe before testing:** not applicable; no orbit ensemble statistic occurs.
- **Evidence tests its own clauses:** the (A) clauses have exit-determining
  author and verifier checks.  The unused floating calculation is the sole
  clause-irrelevant operation found.

## Lot 1 (bdt§A) — weakest steps

1. **Telescope.**  From
   \(C_{N+1}=3^{d_N}C_N+2^{H_N}(2^{g_N}-1)\) and
   \(D_{N+1}=D_N+d_N\),

   \[
   \frac{C_{N+1}}{3^{D_{N+1}}}
   -\frac{C_N}{3^{D_N}}
   =\frac{2^{H_N}(2^{g_N}-1)}{3^{D_{N+1}}}.
   \]

   Summing gives the displayed formula.  Since
   \(H_{k+1}-H_k=g_k+d_{k+1}\ge2\), term valuations tend strictly to infinity,
   proving 2-adic convergence.

2. **Exact, not lower-bounded, tail valuation.**  Write
   \(u_k=(2^{g_k}-1)3^{-D_{k+1}}\in\mathbb Z_2^\times\).  Then

   \[
   2^{-H_N}(S_2-S_N)
     =u_N+\sum_{k>N}2^{H_k-H_N}u_k .
   \]

   The first term is odd; every later term is divisible by
   \(2^{H_{N+1}-H_N}\), hence by \(4\).  The normalized tail is therefore odd,
   which proves equality \(v_2(S_2-S_N)=H_N\), including \(N=0\).

3. **The extra cylinder bit.**  Modulo \(2^{H_N}\) the tail vanishes.  Modulo
   \(2^{H_N+1}\) it equals \(2^{H_N}\), whose negative is the same residue.
   Because \(3^{-D_N}\) is odd,
   \(2^{H_N}3^{-D_N}\equiv2^{H_N}\pmod{2^{H_N+1}}\).  This yields exactly both
   stated congruences and shows that the cutoff cannot be extended by one bit.

## Lot 1 (bdt§A) — strongest attack

The attack targeted the only plausible shared bug: a forward-recurrence
off-by-one that all author implementations could inherit.  The author route
forms \(C_N\) forward and uses rational numerator valuations or modular
inverses.  `harness/lot1_digit_reverse.py` instead:

- enumerates word coordinates terminal-first;
- forms \(C_N\) from the closed, unrolled telescope;
- builds odd-denominator binary inverses one bit at a time, without
  `pow(...,-1,...)`; and
- checks \(N=0\), every internal cut of 19,683 words, and a large-coordinate
  boundary word.

The printed rerun reports 78,732 exact-tail cuts and 98,415 telescope checks.
The mutations “tail divisible by \(2^{H_N+1}\)” and “agreement extends through
bit \(H_N\)” fail on all 78,732 cuts.  This route cannot share a forward-carry
index bug or a built-in valuation bug with the author route.

The frozen evidence was also rerun rather than trusted:

```sh
timeout 600s python3 main.py
timeout 600s python3 independent_verify.py
timeout 600s python3 r1_digit_extraction.py
```

The green gate printed all eight `ok` lines and `EVIDENCE PASS`;
`independent_verify.py` printed 4,782,969 exact valuations; the separately
invoked `r1_digit_extraction.py` printed its result sentinel.  A direct
`independent_audit.py` invocation was deliberately tried and failed for missing
default-name primary artifacts.  Running all seven documented primary drivers
with bounded defaults and then rerunning it printed 8,192 words, 40,960
internal tails, all mutations present, and its pass sentinel.  Thus setup order
explains that trap.  The algebraic attack, boundary attack, and disjoint
recomputation found no counterexample.

## Lot 1 (bdt§A) — dependency check

The proof consumes no claim row.  It uses only the recurrences and positivity
declared in the lead's Conventions.  The cross-links to the corner grammar and
anchor form identify context but supply no inference in the telescope or
valuation proof.  Thus no tier-0 or stale premise is load-bearing, and there is
no batch-internal edge.  The live ledger movement involving L583/L584 is
irrelevant to this lot.

## Lot 1 (bdt§A) — verdict

**refutation-failed.**

The mathematical assertion and its candidate proof survived the strongest
attacks.  The evidence page's all-exact description should be repaired because
of one unused floating calculation, but that ancillary defect does not support
or invalidate the exact proof.

## Lot 2 (bdt§B) — restatement

The map convention is the same positive \(3x+1\) anchor form; its carry gives
the \(+C\) long-division state, while the \(-C\) state reads the \(3x-1\) twin
orientation.  Section (B) opens with the hypotheses “\(P\ge3\) odd” and
\(\gcd(C,P)=1\), then sets

\[
s_0=C,\qquad \epsilon_i=s_i\bmod2,\qquad
s_{i+1}=(s_i+\epsilon_iP)/2.
\]

It asserts that \((\epsilon_i)\) is the least-significant-bit-first expansion
of \(-C/P\), that \(s_i\equiv C2^{-i}\pmod P\), and that a length-\(\ell\)
zero block from \(i\) is equivalent to
\(s_i=2^\ell s_{i+\ell}\).  “Inside the canonical strip” is parenthetically
written as \(s_i<P\); there the run endpoint is claimed to be the least residue
\([C2^{-(i+\ell)}]_P\), smaller than \(P2^{-\ell}\).  The section also asserts
that the state must use \(+C\), that reducing a high integer lift can change a
digit, and, for corner carries, that the unit condition is exactly
\(g_{N-1}\) odd.

## Lot 2 (bdt§B) — checklist

**Canonical modes**

1. **“Almost all” upgraded to “all”: finding.**  The intended positive-\(C\)
   theorem is pointwise, but the written generic hypotheses also admit negative
   \(C\), where the parenthetical characterization of the canonical strip is
   false.
2. **Induction presupposing termination: not applicable.**
3. **Probabilistic/averaging heuristic: not applicable.**
4. **Circular Collatz-equivalent premise: passes.**  The long-division algebra
   is elementary.  L568 labels the dictionary but is not needed to derive it.
5. **Exceptional set dropped: finding.**  The missing exception is \(C\le0\),
   or equivalently the missing lower inequality in the written strip.
6. **2-adic conjugacy misuse: passes on the intended domain.**  The exact
   invariant really gives the digits of \(-C/P\), and changing the state to
   \(-C\) reverses the orientation.
7. **Finite verification overreach: passes.**  The finite counts are not the
   written proof, though they also omit the negative-\(C\) boundary.
8. **Relaxed/averaged convergence: not applicable.**

**Named patterns**

1. **Model-class transport instead of entailment: not applicable.**
2. **Infinite-family uniformity from finite cases: passes for \(C>0\), but does
   not cure the stated-domain defect.**  The exact invariant supplies the
   general proof.
3. **Consequence sentences: finding.**  The digit identity, sign, lift, zero-run
   biconditional, and odd-\(g\) criterion survive.  The consequence identifying
   \(s_{i+\ell}\) with a least residue under the written condition \(s_i<P\)
   fails.
4. **Sequence inventory bounds: not applicable to the finite-state lemma.**
   Corner specialization is explicitly restricted by the unit condition.
5. **Reproducibility notes: passes after setup, with the same ancillary
   all-exact prose defect as lot 1.**  `main.py`, `independent_verify.py`, and
   `r2_dictionary.py` printed the advertised counts and pass sentinels.  The
   author domains use \(C>0\), so they do not test the written negative boundary.
6. **Verdict spelling: satisfied in the verdict section.**
7. **Certified-bracket loud failure: not applicable.**
8. **Decoration leg: the primary script labels one tautological lift expression
   as such and separately checks the substantive congruence.**  The sign and
   discarded-lift mutations have genuine failing inputs.  The unused floating
   line in `review_audit.py` remains an ancillary evidence-tree defect.

**Pointed-elsewhere disciplines**

- **Dedupe before testing:** not applicable.
- **Evidence tests its own clauses:** finding.  The positive-\(C\) clauses have
  firing legs, but no author leg tests the unstated-sign boundary on which the
  displayed canonical-strip consequence fails.

## Lot 2 (bdt§B) — weakest steps

1. **Lifted digit invariant.**  If
   \(E_i=\sum_{j<i}\epsilon_j2^j\), induction on the exact recurrence gives

   \[
   2^is_i=C+PE_i.
   \]

   Hence \(s_i\equiv C2^{-i}\pmod P\) and
   \(-C/P=E_i-2^is_i/P\).  The last term tends to zero 2-adically, so the
   infinite digit stream is indeed \(-C/P\).  This part holds even for signed
   \(C\).

2. **Zero-run converse.**  Iterating only \(\ell\) steps gives

   \[
   2^\ell s_{i+\ell}
      =s_i+P\sum_{j=0}^{\ell-1}\epsilon_{i+j}2^j.
   \]

   Since each digit is \(0\) or \(1\), equality with \(s_i\) holds if and only
   if all \(\ell\) digits vanish.  This is stronger and cleaner than an appeal
   to successive inequalities.

3. **Canonical and unit fences.**  If the missing \(C>0\) hypothesis is added,
   every state is positive; once \(s_i<P\), congruence makes it the least
   positive residue and the strip persists.  A zero block then yields
   \(s_{i+\ell}/P<2^{-\ell}\).  For corner carries,

   \[
   C_N\equiv
   2^{H_{N-1}}(2^{g_{N-1}}-1)\pmod3,
   \]

   so \(3\nmid C_N\) exactly when \(g_{N-1}\) is odd.  These intended-domain
   conclusions are correct.

## Lot 2 (bdt§B) — strongest attack

The literal generic statement admits the exact counterexample

\[
P=3,\qquad C=-2,\qquad i=0,\qquad \ell=1.
\]

Its written hypotheses hold:
\(P\ge3\) is odd and \(\gcd(-2,3)=1\).  The recurrence gives
\(\epsilon_0=(-2)\bmod2=0\) and \(s_1=-1\), so the displayed zero-run
biconditional holds: \(s_0=2s_1\).  Moreover the section's parenthetical strip
condition \(s_0<P\) is true, because \(-2<3\).  But

\[
[C2^{-1}]_3=[-2\cdot2]_3=2\ne-1=s_1.
\]

Thus the asserted run-end identification under its written hypotheses is
false.  Replacing the strip condition by \(0<s_i<P\), or adding \(C>0\) to the
generic lemma (as the corner application \(C=C_N\) already satisfies), repairs
this counterexample.

The verifier harness is structurally disjoint: author routes start at \(C\) and
iterate forward or scan canonical residue orbits; the verifier chooses a
terminal state and a bit string and reconstructs
\(s_i=2s_{i+1}-\epsilon_iP\) backwards.  On 26,780 positive paths it confirms
160,680 state identities and 562,380 zero-run windows, while firing wrong-sign
and discarded-lift mutations.  It then asserts and prints the signed
counterexample above.  The exact rerun is in the Harness index.

Author reruns:

```sh
timeout 600s python3 main.py
timeout 600s python3 independent_verify.py
timeout 600s python3 r2_dictionary.py
```

printed respectively 909,774 canonical positions, 326,338 checked zero-run
equivalences, and 3,450,816 bidirectional run windows, with the sign/lift
mutations firing.  They establish that the intended positive-\(C\) repair is
sound; because all enumerate \(C>0\), they cannot answer the counterexample.

## Lot 2 (bdt§B) — dependency check

The live ledger carries L568 as `status: proved`, tier 0, with no stale marker.
Primary classification: section (B) proves the digit invariant and zero-run
dictionary directly, so its link to L568 is an identification/terminology
target, not a consumed premise; on that reading (e) passes.  Under the stricter
alternative reading that “the zero-run dictionary of L568” imports the row
rather than names the rederived result, (e) would fail because L568 is tier 0.
The commission's explicit in-area lead rule permits this use and requires the
tier to be recorded honestly; no tier is imputed here.  No other claim row is
load-bearing, no batch-internal citation occurs, and L583/L584 are irrelevant.

The signed counterexample is independent of L568 and therefore survives either
dependency classification.

## Lot 2 (bdt§B) — verdict

**refuted-as-stated.**

The intended corner specialization \(C=C_N>0\), including the sign, lift,
zero-run, and odd-\(g\) fences, survived.  The generic section nevertheless
states weaker hypotheses, and its own parenthetical \(s_i<P\) admits the
counterexample above.

## Lot 3 (bdt§D) — restatement

The map convention is again the positive \(3x+1\) shortcut map in anchor
coordinates.  On the gap-one depth-\(\{1,2\}\), NT-and-H2 hypothesis class,
put

\[
P_N=3^{D_N},\quad Q_N=2^{H_N},\quad S_N=C_N/P_N,
\]

let

\[
\bar r_N=[-C_NP_N^{-1}]_{Q_N},\qquad
a_N=(P_N\bar r_N+C_N)/Q_N,
\]

and assume the class supplies a finite bound \(0\le S_N\le B\).
Section (C) introduces an exponent \(L_N\) only through the anchored lower
bound

\[
a_N\ge P_N2^{-L_N},\qquad F_N=H_N-L_N.
\]

Section (D), labeled “proved statement,” asserts that the exact identity

\[
\frac{Q_Na_N}{P_N}=\bar r_N+S_N
\]

makes \(F_N\), to within one bit, the binary logarithm of
\(\bar r_N+S_N\), and hence

\[
F_N\longrightarrow\infty
\quad\Longleftrightarrow\quad
\bar r_N\longrightarrow\infty
\quad\Longleftrightarrow\quad
\text{the word has no positive-integer realization}.
\]

For a realization by \(m_0\), the logarithm's argument is eventually
\(m_0+S_N\) and is bounded.  The section concludes that an anchored-floor
engine of this strength is an equivalent reformulation of the kill, not a
strictly weaker imported arithmetic lemma.  Its L582 sentence about the
unanchored full coset is an ancillary comparison, not part of this equivalence.

## Lot 3 (bdt§D) — checklist

**Canonical modes**

1. **“Almost all” upgraded to “all”: finding.**  No density argument occurs,
   but the displayed identity silently drops all admissible nonminimal choices
   of \(L_N\).  The proof and code handle only the best exponent while the page
   quantifies or defines no such choice.
2. **Induction presupposing termination: not applicable.**  The repaired
   statement uses finite congruences and nested residues.
3. **Probabilistic/averaging heuristic: passes.**  The adaptive paragraph is
   explicitly computational evidence and is not used in the theorem.
4. **Circular use of a Collatz-equivalent statement: passes after the missing
   definition is repaired.**  The equivalence with realization follows from
   nested cylinder residues; it need not assume an orbit kill.  The fact that
   the result is only a re-expression of the kill is the theorem's point.
5. **Exceptional set dropped: finding.**  Every
   \(L_N>L_N^{\min}\) still satisfies the displayed anchored lower bound.
   Those choices are omitted without a minimality or existential quantifier.
6. **2-adic conjugacy misuse: passes.**  The relevant fact is about exact
   finite residue classes modulo increasing powers of two, not a transfer from
   the shift to positive integers.
7. **Finite verification overreach: finding in the evidence prose, not in the
   repaired algebra.**  The direct CV1 driver tests 594 indices and then prints
   that the engine hypothesis is equivalent.  Generality actually requires the
   missing minimal-\(L_N\) argument; the finite run cannot supply it.
8. **Relaxed/averaged convergence substituted for an orbit: passes.**  The
   proof uses the pointwise bound \(0\le S_N\le B(w)\), not convergence of an
   averaged system.

**Named patterns**

1. **Model-class transport instead of entailment: not applicable.**
2. **Infinite-family uniformity inferred from finite instances: finding.**
   The page's pointwise bounded-\(S\) transfer is uniform by algebra, but the
   author run only establishes the best-exponent formula on selected words and
   silently generalizes that formula to the undefined \(L_N\) of the text.
3. **Consequence sentences: finding.**  With
   \(L_N=L_N^{\min}\), the conclusion is
   \(F_N=\lfloor\log_2(\bar r_N+S_N)\rfloor\), not the literal equality printed
   by `converge_attack.py`.  The page itself says “up to one bit,” but neither
   it nor section (C) defines the minimal exponent that makes even that version
   true.
4. **Sequence inventory bounds: finding.**  The word inventory is named, but
   the sequence \((L_N)\) has no quantifier, selection rule, or minimality
   condition.
5. **Reproducibility notes: mixed.**  The frozen green gate printed eight
   `ok` rows and `EVIDENCE PASS`; direct `converge_attack.py` and
   `r3_criterion_stress.py` runs printed their advertised terminal sentinels.
   Those runs reproducibly verify the *repaired*, minimally selected exponent,
   not the frozen text.  The CV1 driver also prints “exact” for a generally
   nonintegral logarithm.
6. **Verdict spelling: satisfied in the verdict section.**
7. **Certified-bracket loud failure: not applicable.**
8. **Decoration leg: finding in author coverage; verifier leg passes.**  The
   CV1 routine has no firing mutation for the hidden minimality choice, and
   `main.py` does not run `converge_attack.py` or the adaptive CV1 stress.
   The verifier leg gives both a wrong-sign failure and an off-by-one floor
   failure, then separately exhibits the unmutated \(L_N\)-ambiguity.

**Pointed-elsewhere disciplines**

- **Dedupe before testing:** not applicable; no orbit-ensemble significance
  statistic is used.
- **Evidence tests its own clauses:** finding.  Every author CV1 implementation
  selects \(L_N^{\min}\), so no author leg tests the section's actual,
  nonminimality-fenced surface.  The verifier's exact ambiguity witness makes
  that coverage failure concrete.

## Lot 3 (bdt§D) — weakest steps

1. **What the correct exponent is.**  Define

   \[
   L_N^{\min}=\min\{L\in\mathbb Z_{\ge0}:2^La_N\ge P_N\},\qquad
   F_N^{\mathrm{best}}=H_N-L_N^{\min}.
   \]

   On the low-lift branch \(a_N<P_N\), minimality gives

   \[
   2^{L_N^{\min}-1}a_N<P_N\le2^{L_N^{\min}}a_N.
   \]

   Multiplication by \(Q_N/P_N\), followed by the exact interface identity,
   yields

   \[
   2^{F_N^{\mathrm{best}}}
   \le \bar r_N+S_N
   <2^{F_N^{\mathrm{best}}+1}.
   \]

   Thus the corrected integer statement is exactly
   \(F_N^{\mathrm{best}}=\lfloor\log_2(\bar r_N+S_N)\rfloor\).
   On the high-lift branch \(L_N^{\min}=0\); bounded \(S_N\) and
   \(0\le\bar r_N<Q_N\) give the same one-bit localization eventually.

2. **Divergence transfer.**  Since \(0\le S_N\le B\),

   \[
   \bar r_N\le \bar r_N+S_N\le\bar r_N+B.
   \]

   Hence \(\bar r_N+S_N\to\infty\) if and only if
   \(\bar r_N\to\infty\).  Taking the exact binary floor above preserves this
   equivalence.

3. **Realization versus residue escape.**  The carry congruences make the
   least residues \(\bar r_N\) nested:
   \(\bar r_{N+1}\equiv\bar r_N\pmod{Q_N}\), with
   \(0\le\bar r_N<Q_N\).  They are therefore nondecreasing.  If bounded, they
   eventually equal one positive integer \(m_0\), which lies in every finite
   cylinder and realizes the word.  Conversely, a positive realizer \(m_0\)
   lies in every cylinder, so \(\bar r_N=m_0\) once \(Q_N>m_0\).  Thus
   non-realization is equivalent to \(\bar r_N\to\infty\).  This part of the
   proposed theorem is sound and does not repair the undefined \(F_N\).

## Lot 3 (bdt§D) — strongest attack

The first hop of the frozen page's live \(P/Q\) macro words already refutes the
written interface.  Take \(d_0=1,g_0=1,d_1=2\).  Then

\[
D_1=1,\quad H_1=3,\quad C_1=1,\quad P_1=3,\quad Q_1=8,
\quad \bar r_1=5,\quad a_1=2,
\]

and

\[
\bar r_1+S_1=5+\frac13=\frac{16}{3}.
\]

Both \(L_1=1\) and \(L_1=4\) satisfy every lower-bound condition written in
section (C):

\[
2=a_1\ge3\cdot2^{-1},\qquad
2=a_1\ge3\cdot2^{-4}.
\]

But they produce respectively \(F_1=2\) and \(F_1=-1\).  The first is the
binary floor of \(16/3\); the second is more than one bit away.  Thus the frozen
data do not define \(F_N\), and the claimed pointwise identity is false for an
admissible \(L_N\).  At sequence level the defect persists: for any word, if
\(L_N^{\min}\) is the best choice, then
\(L'_N=L_N^{\min}+H_N\) also satisfies the same anchored lower bound at every
index, but

\[
H_N-L'_N=F_N^{\mathrm{best}}-H_N\le0.
\]

Consequently \(\bar r_N\to\infty\) cannot imply
\(H_N-L'_N\to\infty\).  The theorem becomes correct by defining \(L_N\) to be
minimal, or by explicitly stating the existential proposition “there exists an
admissible \(L_N\) with \(H_N-L_N\to\infty\).”

The independent harness uses a route disjoint from all forward-carry author
implementations: it enumerates 1,024 gap-one depth words terminal-first, forms
\(C_N\) by the closed telescope, and solves
\(P_N\bar r_N+C_N\equiv0\pmod{2^{H_N}}\) one binary digit at a time, without a
built-in modular inverse.  It printed 9,216 exact states, 8,192 nested-residue
checks, 9,216 floor-shift failures, 9,216 wrong-sign failures, and the concrete
tuple

```text
(n,D,H,C,P,Q,rbar,a,Lbest,Fbest,Lloose,Floose)
=(1,1,3,1,3,8,5,2,1,2,4,-1).
```

It also verified the repaired minimal-exponent identity at every state.  The
exact rerun command is in the Harness index.  Frozen author runs were:

```sh
timeout 600s python3 main.py
timeout 600s python3 converge_attack.py
timeout 600s python3 r3_criterion_stress.py
```

They printed `EVIDENCE PASS`, `ALL PASS`, and `RESULT ALL PASS`,
respectively, but source inspection shows that they all choose the minimal
exponent absent from the page.  Agreement therefore validates the repair, not
the frozen statement.

## Lot 3 (bdt§D) — dependency check

The displayed interface and the residue/realization equivalence are
self-contained consequences of the section's recurrences, bounded-\(S\)
hypothesis, and nested-cylinder definitions.  The link to
`floor_forced_word_law` identifies the hypothesis class and an earlier wording;
no assertion of that tier-0 lead is needed after boundedness is taken as the
stated hypothesis.  Under the commission's primary reading, (e) therefore has
no consumed claim row and passes.

The ancillary unanchored-coset sentence cites L582(ii).  The live parent ledger
at filing carries L582 as proved, tier 1, with no stale mark, so even treating
that comparison as consumed would pass (e).  No result from section (E), no
post-pin demand-law flank, and no batch-internal lot is used.  The
\(L_N\)-ambiguity is independent of every citation and survives any alternative
dependency classification.

## Lot 3 (bdt§D) — verdict

**refuted-as-stated.**

The best-exponent repair proves the intended equivalent formulation, but the
frozen section never defines or quantifies that best exponent.  Its own written
anchored lower bound admits exact choices for which the asserted one-bit
identity and reverse implication fail.

## Lot 4 (bdt§E′) — restatement

On the same positive anchor map, now restricted to the gap-one corner so the
last gap is odd, define the conductor-canonical endpoint

\[
b_N=[C_N2^{-H_N}]_{3^{D_N}}\in[0,3^{D_N}).
\]

Section (E′), labeled “proved statement,” asserts the one-way parity criterion:
if \(b_N\) is even for infinitely many \(N\), then the word has no
positive-integer realization.  More sharply, for every positive realizer
\(m_0\), each even index supplies the exact certificate

\[
m_0+S_N\ge2^{H_N}.
\]

The reason given is that after the onset
\(m_0+S_N<2^{H_N}\), the endpoint lies in the canonical conductor strip and
\(b_N=m_N\); an anchor mantissa \(m_N\) is odd.  The section presents the test
as sufficient only, reports finite even densities and adaptive finite stress,
and gives the constant depth-two negative-seed control
\(b_N=3^{D_N}-1\).

## Lot 4 (bdt§E′) — checklist

**Canonical modes**

1. **“Almost all” upgraded to “all”: passes.**  The theorem is a pointwise
   implication at each even index, followed by an infinite-subsequence
   contradiction.  The measured densities are not used.
2. **Induction presupposing termination: not applicable.**
3. **Probabilistic/averaging heuristic: passes.**  Coin-flip language and
   adaptive densities are explicitly computational evidence; the proof is
   exact.
4. **Circular use of a Collatz-equivalent statement: passes.**  Only the finite
   lifted identity and parity of an anchor mantissa are used.
5. **Exceptional set dropped: passes.**  The unit condition is
   \(g_{N-1}\) odd and is automatic at gap one.  The degenerate \(N=0\)
   residue contributes at most one index and its certificate is harmless.
6. **2-adic conjugacy misuse: passes.**  The proof is an ordinary integer
   congruence modulo \(3^{D_N}\), not a shift-to-integer transfer.
7. **Finite verification overreach: passes for the commissioned one-way
   result.**  The finite evidence illustrates the exact implication; the
   general proof is the two-line order argument below.
8. **Relaxed/averaged convergence substituted for an orbit: passes.**  A
   hypothetical exact realizer is used, and \(S_N\le B\) is pointwise.

**Named patterns**

1. **Model-class transport instead of entailment: not applicable.**
2. **Infinite-family uniformity inferred from finite instances: passes.**  No
   empirical density or family-uniform constant enters the sufficient
   criterion.
3. **Consequence sentences: main consequences pass; one scope phrase is
   under-supported if read strongly.**  The exact threshold \(2^{H_N}\), the
   onset \(b_N=m_N\), the four reported 0.48–0.52 densities, the constant-word
   formula, and adaptive densities \(0.3886,0.5891,0.4333\) all reproduced.
   The words “not necessary,” if read as asserting an infinite word that is
   non-realizable yet has only finitely many even \(b_N\), are not proved by
   145 *finite* odd indices.  The commissioned theorem is explicitly the
   sufficient direction, so this report reads the phrase as “necessity is not
   claimed”; that stronger converse-negation is not used in the verdict.
4. **Sequence inventory bounds: passes.**  The inventory is the indices of a
   gap-one corner word; \(H_{N+1}-H_N=1+d_{N+1}\ge2\) guarantees
   \(H_N\to\infty\).
5. **Reproducibility notes: passes for all quantitative statements used.**
   `main.py` printed eight `ok` rows and `EVIDENCE PASS`;
   `cv4_parity_criterion.py` printed 59 constant-word indices, six realizable
   controls, densities \(0.5063,0.4837,0.5188,0.4912\), 145 odd finite
   controls, and `ALL PASS`; `r3_criterion_stress.py` printed the adaptive
   densities and `RESULT ALL PASS`.  JSON read-back confirmed that the NT guard
   forced 215 of 300 letter choices.
6. **Verdict spelling: satisfied in the verdict section.**
7. **Certified-bracket loud failure: not applicable.**
8. **Decoration leg: verifier legs pass; author converse mutation is
   narrowly scoped.**  The author “145 odd indices” mutation refutes the false
   *pointwise* converse “odd \(b_N\) implies realization,” but it does not
   refute necessity of the infinite condition.  The verifier supplies genuine
   failing inputs for both the parity trigger and the exact certificate
   threshold.

**Pointed-elsewhere disciplines**

- **Dedupe before testing:** not applicable; the density tables are descriptive
  exact counts, not a significance claim over merged orbits.
- **Evidence tests its own clauses:** the one-way theorem has realizable
  controls and two-sided verifier mutations.  No evidence leg is treated as a
  proof of the infinite quantifier.

## Lot 4 (bdt§E′) — weakest steps

1. **Onset equality.**  For a positive realization, the exact lift gives

   \[
   Q_Nm_N=P_Nm_0+C_N,\qquad
   m_N=\frac{P_N}{Q_N}(m_0+S_N).
   \]

   Also \(Q_Nb_N\equiv C_N\pmod{P_N}\), hence
   \(b_N\equiv m_N\pmod{P_N}\).  If
   \(m_0+S_N<Q_N\), then \(0<m_N<P_N\); both \(b_N\) and \(m_N\) are the same
   canonical representative, so \(b_N=m_N\), which is odd.

2. **Per-index certificate.**  Taking the contrapositive of the preceding
   implication, an even \(b_N\) rules out
   \(m_0+S_N<Q_N\).  Therefore

   \[
   b_N\ \text{even}\quad\Longrightarrow\quad
   m_0+S_N\ge Q_N=2^{H_N}.
   \]

   The weak inequality is sharp; equality is not accidentally discarded.

3. **Infinite sufficiency.**  On the hypothesis class,
   \(S_N\le B<\infty\) and \(H_N\to\infty\).  A fixed positive integer
   \(m_0\) would therefore satisfy \(m_0+B\ge2^{H_N}\) at every even index.
   This is impossible along infinitely many such indices.  Hence no positive
   realizer exists.

## Lot 4 (bdt§E′) — strongest attack

The attack targeted the parity sign, the onset index, and the exact power of
two in the certificate.  The smallest strengthened-bound witness is

\[
d_0=1,\quad g_0=1,\quad d_1=2,\qquad
(D_1,H_1,C_1,P_1,Q_1)=(1,3,1,3,8).
\]

Repeated modular halving gives \(b_1=2\), even.  The positive seed \(m_0=13\)
realizes this hop and has endpoint \(m_1=5\), since

\[
8\cdot5=3\cdot13+1.
\]

Its certificate is

\[
m_0+S_1=13+\frac13=\frac{40}{3}\ge8,
\]

but \(40/3<16\).  Thus \(2^{H_N}\) is the correct threshold and replacing it
by \(2^{H_N+1}\) fails.  On the opposite side,
\((D,H,C,P,Q,b,m_0,m_1)=(1,2,1,3,4,1,1,1)\) is the realized \(d=g=1\)
control, with

\[
m_0+S_1=\frac43<4.
\]

Flipping the trigger from even to odd would therefore produce a false
certificate immediately.

The independent harness is structurally disjoint from the author code.  It
enumerates 2,048 depth words terminal-first, constructs each carry from the
closed sum rather than the recurrence, obtains \(b_N\) by repeated modular
halving rather than `pow(...,-1,...)`, and generates possible realizers
backwards from endpoint lifts \(m_N=b_N+kP_N\).  It then reconstructs every
intermediate endpoint from closed prefix states and requires it to be a
positive odd integer.  The printed result was 20,480 states, 40,960 positive
odd endpoint lifts, and 19,770 even-\(b_N\) certificates; the odd-trigger and
\(2^{H+1}\)-threshold mutations fired 10,595 and 9,885 times, respectively.
The exact rerun command is in the Harness index.

Frozen author reruns:

```sh
timeout 600s python3 main.py
timeout 600s python3 cv4_parity_criterion.py
timeout 600s python3 r3_criterion_stress.py
```

printed their complete tables and pass sentinels.  As a separate attempt to
falsify the section's loose “not necessary” phrase, an exact bounded search
enumerated every periodic gap-one depth word of period at most 12 and tested
400 indices; it found no supercritical word whose \(b_N\) tail was all odd
after index 200.  This is finite negative evidence only and is not used to
upgrade the one-way theorem.

## Lot 4 (bdt§E′) — dependency check

The proof consumes only the recurrences and definitions in Conventions, the
least-residue definition of \(b_N\), and the hypothesis that the positive carry
series is bounded on the stated class.  Section (E)'s mod-\(\le8\) branch
criterion is not used.  The links to L596 and L557 occur in section (E), outside
this lot; L568 merely supplies corpus vocabulary elsewhere on the page.  Thus
there is no consumed claim row, no batch-internal dependency, and (e) passes.
The parent-ledger changes involving L583/L584 do not touch this proof.

## Lot 4 (bdt§E′) — verdict

**refutation-failed.**

The sufficient parity criterion, onset, and exact per-index certificate
survived the strongest algebraic, boundary, mutation, and disjoint-reproduction
attacks.  The phrase “not necessary” should be rewritten as “not claimed
necessary” unless an infinite counterexample to the converse is supplied; that
scope-language issue does not weaken the commissioned one-way result.

## Lot 5 (L571-record) — restatement

This lot adjudicates the **adoption record**, not L571's mathematics.  The
record says that the whole L571 statement frozen at
`bfee10d38d829b5326df0e757213070aea9bde8d` survived the independent pool3
vehicle's first, dependency-ordered lot.  It attributes a full
refutation-failed result to a three-leg harness: complete-period valuation
census including the exact \(13/512\) anchor, word-first reverse construction
with affine/label tests, and formal-polynomial Farkas cancellation with
positive CRT slices.  It further says that this harness is structurally
disjoint, that the commissioning review seat graded it, and that the warrant is
limited to the statement's witnessed inventory without enlarging any reader,
multiplier, density, or finite-window fence.

The adopted card at the docket pin promotes the row prose/roadmap to tier 1,
leaves the mathematical statement unchanged, and points to the pool3 report at
commit `50226448`.  Under the verifier charter, that adoption also owes a
durable keeper leg in the claim's `evidence/verify/` home and an accurate
description of which reproduction routes are structurally disjoint.

## Lot 5 (L571-record) — checklist

| Audit mode | Verdict |
|---|---|
| “Almost all” upgraded to “all” | Not triggered by the adoption prose.  Its scope sentence preserves the pinned inventory and every explicit fence. |
| Induction presupposes termination | Not applicable to the grading record.  The pool report's induction is finite-depth only, but its mathematics is not this lot's subject. |
| Probabilistic/averaging heuristic as proof | Not triggered.  The record reports exact integer/Fraction legs and a proof audit, not probabilistic evidence. |
| Circular use of a Collatz-equivalent statement | Not triggered.  The record cites L167's finite certificate obstruction, not Collatz or an equivalent convergence assertion. |
| Exceptional sets dropped | Not triggered in the record.  The fence retains the upper-natural-density-zero exceptional set and witnessed inventory. |
| 2-adic conjugacy misuse | Not applicable to the adoption decision.  No shift-space transport is newly asserted by the grading prose. |
| Finite verification overreach | Not triggered by the scope language: bounded counts are reported as reproductions, while the pool report separately supplies algebraic derivations. |
| Relaxed/averaged convergence substituted for an orbit | Not applicable.  The adopted record makes no convergence claim. |
| Model-class transport instead of entailment | Not applicable to the adoption mechanics. |
| Infinite-family uniformity from finite instances | Not triggered by the record; its verdict is expressly fenced to the quantified pinned statement. |
| Consequence sentences as separate surfaces | **Triggered.**  The Tier-1 paragraph's consequence that a “structurally disjoint three-leg harness” warrants adoption is inaccurate as to Leg 1 and omits the required keeper-leg adoption. |
| Sequence quantifier missing an inventory bound | Not triggered.  “Witnessed inventory” and the non-enlargement fence are explicit in both report and card. |
| Reproducibility notes as claims | The three cited pool3 commands were rerun verbatim from bytes matching commit `50226448` and reproduced every printed count.  The separate claim that the keeper evidence was adopted is false by tree enumeration. |
| Verdict words abbreviated | Not triggered.  The pool report and card spell the underlying result in full. |
| Certified-bracket cap artifact | Not applicable.  No enclosure routine is used. |
| Harness leg with no failing input | The substantive reverse, census, and Farkas legs can fail and print named mutations.  The defect is instead that one census leg shares the author's primitive and none of the relied-on legs was graduated into L571's legal keeper home. |

Adjacent disciplines:

- **Merged-orbit deduplication:** not applicable; no ensemble significance
  claim is part of this grading record.
- **Evidence tests its own clauses:** failed at the adoption layer.
  `git ls-tree` at the adopted pin contains no
  `L571_affine_collapse_repair/evidence/verify/` file, so the record's
  independent-evidence carrier is not present where the verifier charter
  requires it.

## Lot 5 (L571-record) — weakest steps

**1. Statement fidelity and fence carriage.**  Extracting the frontmatter
`statement: |` block from the judged and adopted cards gives byte-identical
text.  The only card changes are `tier: 0` to `tier: 1`, standing/adjudication
prose, and roadmap state.  The adopted paragraph repeats the pool verdict's
witnessed-inventory limitation and explicitly refuses to enlarge reader,
multiplier, density, or finite-window scope.  This part survives.

**2. Contract completeness of the underlying report.**  Pool3 Lot 1 has all
six required headings, all sixteen checklist modes, a vehicle/freeze header,
four isolation results, empty subscriptions and UUID log, three weakest-step
derivations, an exhibited attack, the live L167 dependency check, a full
verdict word, and three exact rerun commands.  Removing the dependency heading
in a scratch mutation is detected by `lot5_record_audit.py`.  This part
survives.

**3. Durable, disjoint evidence at adoption.**  The verifier charter requires
keeper legs to graduate to the claim's `evidence/verify/` home at adoption.
The adopted L571 tree has only `_index.md`, `_proof.md`,
`evidence/_index.md`, and `evidence/main.py`; no keeper leg or adopted report
exists there.  In addition, pool3 `predicate_census.py` and author
`five_family_census_ok` both ascend through a complete power-of-two period,
build the same five sets from the same divisibility predicates, intersect
them, and count their union.  Pool3 Leg 1 broadens the grid, but it is not a
different enumeration direction or algorithmic primitive.  The reverse-word
and formal-Farkas legs remain genuinely disjoint, so this finding does not
re-adjudicate the mathematics; it refutes the record's unqualified
three-leg-disjoint description.

## Lot 5 (L571-record) — strongest attack

The strongest attack asked whether the adoption's evidence and disjointness
claims are true of the committed tree, rather than merely described in prose.
It succeeded in two independent ways.

First,

```sh
git ls-tree -r --name-only \
  8ee55f1541b24c237907c71b685b8a01ad9d845a -- \
  math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify
```

printed nothing.  The three pool3 legs are relied on by the card but remain
only under a verifier seed path.  This violates the adoption duty in
`wiki/nodes/verify.md`; a pointer to commit `50226448` is not the mandated
claim-local keeper adoption.

Second, source comparison refuted the report's portrayal of the author as
using only predicted-class construction.  Both the author and pool3 Leg 1 use
`for x in range(period)`, the same CLIMB/DESC/JUMP/compound predicates,
pairwise intersections, and exact union cardinality.  This is a shared bug
class under the contract's definition.  Pool3 Legs 2 and 3 use different
primitives and remain valuable.

The foreign harness itself is reproducible:

- the census printed 15 cells, 342426 scaling memberships, and \(13/512\);
- the reverse leg printed 196596 words, 7200 affine/label checks, and 288
  invariant slices;
- the Farkas leg printed exact cancellations and 720 CRT slices.

The independent preserved checker
`harness/lot5_record_audit.py` binds the seven inputs to their commits,
reconstructs the five residue classes algebraically at modulus 512
(\(3/128\) for four families and \(13/512\) for five), detects four
mutations, and prints both record defects.  Thus reproducibility and statement
fidelity survive, but the adoption record as a whole does not.

## Lot 5 (L571-record) — dependency check

At verdict filing, the sanctioned live ledger at parent commit
`2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50` reports:

```text
id=L167 area=g0_cycles status=proved tier=1
id=L571 area=wall status=proved tier=1
```

Neither carries a stale marker.  L167 is the sole mathematical premise of the
judged L571 proof and is checked in the pool3 report; L571 is the row whose
adoption record is under review, not an external premise.  L204, L249, and
L560 occur only as refuted predecessor/comparison rows and supply nothing to
this adoption.  Dependency check (e) therefore passes.  The fatal findings are
record/adoption defects, not a hidden tier-0 mathematical premise.

## Lot 5 (L571-record) — verdict

**refuted-as-stated.**

This verdict is limited to the frozen **grading/adoption record**.  It makes no
finding on L571's mathematics and moves no tier.  The commissioner decides the
row's standing after repairing or adjudicating the missing keeper adoption and
the overstated Leg-1 disjointness.

## Lot 6 (L302) — restatement

Under Syracuse aggregation
\[
\operatorname{Syr}_{q,c}(n)=\frac{qn+c}{2^{a(n)}},
\qquad a(n)=v_2(qn+c),
\]
the frozen row classifies its own M1--M5 reconstruction, not the cited Tao
paper.  M2 says each valuation \(a(n)=i\) is one odd class modulo
\(2^{i+1}\), giving identical exact count tables for the six
\((q,c)\in\{3,5,9\}\times\{\pm1\}\).  M3 takes the geometric mean
\(\mathbb E a=2\) and declares the logarithmic drift to be
\(\log_2q-2\).  M4 black-boxes first-passage propagation, declaring as inputs
only valuation statistics, value magnitudes, and 3-adic offsets.  M5 is the
integer conjugation identity \(q(-n)+1=-(qn-1)\).

The family verdict says the drift fuel reverses at \(q=5,9\), but expressly
does not disprove the corresponding analog theorem.  The sigma verdict says
the whole reconstruction transports verbatim to \(3x-1\), hence is
sigma-blind at mechanism level.  Fine exceptional-set/value-offset structure
is left open.  The terminal residue sentence and proof repoint their
finite-depth affine-collapse supply from the refuted predecessors onto L571(i),
whose fence allows explicit finite windows but no infinite-horizon density
claim.  The source fence forbids attributing this audit to the external paper.

## Lot 6 (L302) — checklist

| Audit mode | Verdict |
|---|---|
| “Almost all” upgraded to “all” | Not triggered.  The external statement remains “almost all” in logarithmic density and is fenced as the classified target. |
| Induction presupposes termination | Not triggered.  The geometric partial-sum induction is finite and assumes no orbit termination. |
| Probabilistic/averaging heuristic as proof | **Triggered.**  M3 promotes the geometric valuation average to an exact average of the actual Syracuse logarithmic ratio while silently omitting the \(c/(qn)\) term and without defining/proving the needed limit. |
| Circular use of a Collatz-equivalent statement | Not triggered.  The row classifies a mechanism and does not assume the Collatz conclusion. |
| Exceptional sets dropped | Not triggered at the theorem-target surface.  The exceptional-set fine structure is explicitly left open. |
| 2-adic conjugacy misuse | **Triggered at the transport consequence.**  M5 is a valid integer identity, but negating labels does not make every positive-domain joint function of magnitudes and 3-adic offsets invariant. |
| Finite verification overreach | The level-18 census is correctly identified as an instance backed by a general residue-class proof.  The overreach occurs instead when finite-depth L571(i) is used toward M4's propagation interface. |
| Relaxed/averaged convergence substituted for an orbit | **Triggered in M3/M4.**  An averaged multiplier cocycle is treated as the actual drift input without the omitted-term limit, then handed to an unspecified first-passage black box. |
| Model-class transport instead of entailment | **Triggered.**  Naming three input types does not entail that every black box using their joint data commutes with negation. |
| Infinite-family uniformity from finite instances | **Triggered at the repointed interface.**  L571(i) proves each explicit finite window and explicitly disclaims infinite-horizon density; no uniform bridge to M4 is stated. |
| Consequence sentences as separate surfaces | **Triggered.**  “M4's declared inputs carry no sign reader,” “the reconstruction transports verbatim,” and the terminal residue conclusion each require the missing joint-invariance bridge. |
| Sequence quantifier missing an inventory bound | **Triggered.**  M4's iterated-offset/first-passage assertion gives neither the window inventory nor a uniformity hypothesis, while its cited supply is finite-window only. |
| Reproducibility notes as claims | The full frozen author gate was rerun against pinned `tools/` and printed five `[ok]` rows and `ALL CHECKS PASS (5 checks)`.  None checks M4 or the actual logarithmic-ratio equality. |
| Verdict words abbreviated | Not triggered in this report. |
| Certified-bracket cap artifact | Not applicable.  Both author and verifier use exact arithmetic and no enclosure routine. |
| Harness leg with no failing input | The class-count, conjugation, omitted-factor, and odd-character mutations all fail.  The primary evidence is substantive on M2/M5 but has no leg for the load-bearing M4 clause. |

Adjacent disciplines:

- **Merged-orbit deduplication:** not applicable; no statistical significance
  test is filed.
- **Evidence tests its own clauses:** failed.  The five author checks cover the
  class identity, census, conjugation, multiplier sign, and geometric
  partial-sum formula.  Falsifying M4's sign-blindness or changing the actual
  drift equality leaves all five green.

## Lot 6 (L302) — weakest steps

**1. M2's exact census.**  For fixed \(i\ge1\),
\[
qn+c\equiv2^i\pmod {2^{i+1}}
\]
has the unique class
\[
n\equiv q^{-1}(2^i-c)\pmod {2^{i+1}},
\]
which is odd.  In \(0<n<2^{A+2}\) it has exactly
\(2^{A+1-i}\) lifts.  Constructing these classes rather than scanning starts
reproduced six identical tables through \(A=14\).  This step survives.

**2. M3's drift equality.**  The exact identity is
\[
\log_2\!\frac{\operatorname{Syr}_{q,c}(n)}n
=\log_2q-a(n)+\log_2\!\left(1+\frac{c}{qn}\right).
\]
M2 determines the distribution of \(a\), not the last term.  Over every
finite positive-odd census the product of the last factors is strictly greater
than one for \(c=+1\) and strictly between zero and one for \(c=-1\), so the
correction cannot be dropped exactly.  A limiting formulation could repair
the statement, but the frozen row neither states nor proves it.  This step
fails as a self-contained exact derivation.

**3. M4's interface and L571(i).**  L571(i) proves that a fixed finite residue
window is an affine function of the exact word and initial label, with the
window constant linear in \(c\).  It does not say that all joint functions of
valuation data, magnitudes, and offsets are invariant, and it explicitly
disclaims infinite-horizon density.  M4 supplies no quantified interface
theorem closing that gap.  The proof therefore classifies a syntactic list of
inputs rather than proving the required entailment.

## Lot 6 (L302) — strongest attack

The strongest attack constructed an exact model of M4's declared interface
that preserves every named marginal but distinguishes the signs.  Take two
cells with valuation multiset \((1,1)\), magnitude sequence \((8,1)\), and
uniform unit offsets \((1,2)\bmod3\).  Negation changes the offsets to
\((2,1)\), preserving the valuation, magnitude, and offset multisets.  But the
allowed joint reader
\[
R=\sum_j |x_j|\,\chi_3(r_j),\qquad
\chi_3(1)=1,\quad \chi_3(2)=-1,
\]
changes from \(7\) to \(-7\).  Thus even exact offset equidistribution and
negation-blind magnitudes do not entail invariance without a joint
commutation/independence hypothesis.  This is precisely the kind of
mod-3/value coupling the row's own honest-residue paragraph leaves open.

The repointed supply does not close the attack.  L571(i) explains how the
offsets relabel at each fixed window; it neither forbids the odd character nor
provides a uniform density theorem for M4.  Therefore “M4's declared inputs
carry no sign reader” is an unsupported load-bearing assertion.

The independent preserved harness
`harness/lot6_mechanism_census.py` additionally:

- reconstructs M2 class-first through level 14;
- checks \(\sum_{i\le K}i2^{-i}=2-(K+2)2^{-K}\) through \(K=60\);
- checks 420 signed conjugation instances and the multiplier signs;
- certifies with exact products that M3 omitted a nonzero term;
- inventories every L571 occurrence and confirms L571(i)'s fence; and
- detects the decorative refuted L204 frontmatter edge.

The exact fragments survive, but the M3 equality, M4 entailment, and claimed
whole-row self-containedness do not.

## Lot 6 (L302) — dependency check

At verdict filing, the live ledger reports:

```text
id=L204 area=wall status=refuted tier=0
id=L249 area=wall status=refuted tier=0
id=L302 area=wall status=proved (stale) tier=0
id=L560 area=wall status=refuted tier=0
id=L571 area=wall status=proved tier=1
```

No statement or proof site still consumes L204, L249, or L560; their prose
appearances are historical/refutation disclosures.  L571 is the sole actual
repointed premise, stands at tier 1 with no stale marker, and its clause (i)
does supply the finite affine identity and label representation.

The dual reading required by the contract is:

- **Consumption reading:** (e) passes, because actual proof consumption is
  L571 alone.
- **Literal frontmatter reading:** (e) fails, because
  `depends_on: [L204, L571]` retains refuted tier-0 L204.  The card itself calls
  that edge “decorative,” but `wiki/anatomy.md` expressly forbids decorative
  dependency edges.  The 4.10 repoint is therefore incomplete as metadata even
  apart from the mathematical gaps.

L302's own stale tier-0 row is the subject, not a premise; its standing is
exactly why this whole-row pass was commissioned.  L167 is upstream of the
already-tier-1 L571 record and itself remains proved tier 1.

## Lot 6 (L302) — verdict

**refuted-as-stated.**

The verdict binds only to the frozen, self-contained M1--M5 reconstruction and
its repointed supply.  It says nothing about the cited external paper.  M2,
M5, the geometric partial-sum identity, and the multiplier-sign result survive;
the commissioner should not lift L302's stale marker on this record.
