# Six-lot frozen-docket verification report

**Outcome: Partial result.**

- **Verify vehicle:** `main.collatz.g2p.verify_g2p_pool5`
- **Author branch under audit:** `main.collatz.g2p`
- **Pinned commit:** `8ee55f1541b24c237907c71b685b8a01ad9d845a`
- **Filing state:** lots 1–2 filed; lots 3–6 not yet filed.
- **Frozen lead page read for lots 1–2:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index.md`
- **Frozen code/specification tree read for lots 1–2:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/evidence/`
- **Frozen pages reserved for later lots, not yet adjudicated:**
  `math/wall/wallb/d4_d5/L571_affine_collapse_repair/` and
  `math/wall/wallb/d4_d5/L302_tao_mechanism/`.
- **Live dependency ledger:** `math/lemmas.md` as committed on
  `main.collatz.g2p`; for the lot-1/lot-2 filing it was read at parent commit
  `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50`.

## Independence

- **Committed-clean / no merge:** PREPARE ran before any verifier artifact was
  authored and found the branch committed-clean, with no `.git/MERGE_HEAD` and
  no merge commit in `main.collatz.g2p..HEAD`.  At filing, `git log --merges
  main.collatz.g2p..HEAD` still printed no commit; `git status --short` listed
  only this node's report/harness/memory/plan artifacts and no `math/`, `wiki/`,
  or `helm/` path.
- **Merge-base:** PREPARE printed
  `8ee55f1541b24c237907c71b685b8a01ad9d845a`, equal to the pin.  The filing
  recheck printed `1ae4838ccfa078a325330a765e663cd1e7a69eb1`.  Cause probes
  identify that commit as exactly this vehicle's seed-init commit; `HEAD` did
  not move, and the parent acquired that commit through its outward merge of
  `main.collatz`.  No other verifier-branch commit entered the merge-base.
  The pin/hash, subscription, and inbox checks below remained green, so the
  standing pre-adjudication rule permits proceeding through this movement.
- **Pin resolution:** `git cat-file -e
  8ee55f1541b24c237907c71b685b8a01ad9d845a^{commit}` printed `OK`.
- **Archive-only artifact:** PREPARE extracted `git archive
  8ee55f1541b24c237907c71b685b8a01ad9d845a` under the node's
  `tmp/pin_8ee55f15/`.  The extracted lead page and
  `git show 8ee55f1541b24c237907c71b685b8a01ad9d845a:<lead-page>` independently
  hashed to the same SHA-256,
  `3b03d6598cb2878d006f2c4ffecf5dc92fa1c9e43e5c9686c6fc3c912371ce1d`.
  No target working tree was read.
- **Subscriptions:** two auto-wired parent subscriptions were removed in
  PREPARE before any feed read.  Both first PLAN and filing-time
  `fractal radio subs --json` printed `[]`.  No subscription was added.
- **Inbox UUID log:** PREPARE, first EXECUTE check, and filing-time
  `fractal radio messages --all --json` each printed `[]`.  There are no UUIDs
  to log.  No inbox body, reply, reaction, or feed was opened.
- **Excluded material:** no author plan, memory, detached record, post-pin
  demand-law flank, or upstream working-tree artifact was read.

## Harness index

All verifier harness arithmetic is exact: Python arbitrary-precision integers
and `fractions.Fraction`, with no floats and no third-party package.

- `harness/lot1_digit_reverse.py`

  ```sh
  timeout 120s python3 \
    .fractal/main.collatz.g2p.verify_g2p_pool5/harness/lot1_digit_reverse.py \
    --alphabet-max 3 --hops 4
  ```

- `harness/lot2_backward_weld.py`

  ```sh
  timeout 120s python3 \
    .fractal/main.collatz.g2p.verify_g2p_pool5/harness/lot2_backward_weld.py \
    --max-modulus 63 --digits 6
  ```

`harness/README.md` states the route disjointness and a falsifying input for
every verifier leg.  Author-evidence reruns and their bounded commands are
listed in the two strongest-attack sections below.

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

Not yet filed.

## Lot 3 (bdt§D) — checklist

Not yet filed.

## Lot 3 (bdt§D) — weakest steps

Not yet filed.

## Lot 3 (bdt§D) — strongest attack

Not yet filed.

## Lot 3 (bdt§D) — dependency check

Not yet filed.

## Lot 3 (bdt§D) — verdict

Not yet filed.

## Lot 4 (bdt§E′) — restatement

Not yet filed.

## Lot 4 (bdt§E′) — checklist

Not yet filed.

## Lot 4 (bdt§E′) — weakest steps

Not yet filed.

## Lot 4 (bdt§E′) — strongest attack

Not yet filed.

## Lot 4 (bdt§E′) — dependency check

Not yet filed.

## Lot 4 (bdt§E′) — verdict

Not yet filed.

## Lot 5 (L571-record) — restatement

Not yet filed.

## Lot 5 (L571-record) — checklist

Not yet filed.

## Lot 5 (L571-record) — weakest steps

Not yet filed.

## Lot 5 (L571-record) — strongest attack

Not yet filed.

## Lot 5 (L571-record) — dependency check

Not yet filed.

## Lot 5 (L571-record) — verdict

Not yet filed.

## Lot 6 (L302) — restatement

Not yet filed.

## Lot 6 (L302) — checklist

Not yet filed.

## Lot 6 (L302) — weakest steps

Not yet filed.

## Lot 6 (L302) — strongest attack

Not yet filed.

## Lot 6 (L302) — dependency check

Not yet filed.

## Lot 6 (L302) — verdict

Not yet filed.
