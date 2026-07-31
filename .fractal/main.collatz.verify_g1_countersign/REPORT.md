# L578/L579/L580 booking-fidelity countersign report

**Outcome.** The three mathematical packages again resisted the bounded
attacks below, and the frozen steward report says `refutation-failed` for each
lot.  The bookings nevertheless are not countersign-clean: each tier-1 card
keeps its independent-verification roadmap item unchecked and keeps a Next
item demanding the already-booked re-verification.  The verify charter says
that this makes the tier assertion incomplete.  L580 also says both that no
frozen source copy is carried and that its imported theorem is
“source-carried.”  The verdicts of this booking-fidelity walk are therefore:

- L578 — `countersign-defect`;
- L579 — `countersign-defect`;
- L580 — `countersign-defect`.

This is a countersign of the booking ceremony, not a third adversarial
verification cycle and not a tier move.  The live ledger still controls the
rows' standing.

## Header

- Vehicle: `main.collatz.verify_g1_countersign`, the non-author root steward.
- Branch: `main.collatz.verify_g1_countersign`.
- Docket freeze:
  `e6870cdc2986eeecde8f1314de3e7c2674313b85`.
- Verifying steward's freeze, read from its committed report:
  `751891a6a4575e086cbe9e7ea2bed24015b5cf2f`.
- Booking commit:
  `73184abac139bc17170eb233fae1fc499986b086`, parent
  `4e99f6a2e7b9ea5149f6af07591fdb31b81a0f2e`.
- Historical L580 citation-carriage freeze:
  `a5e5451d0d6605183beb2ce10b43ca6afa5ae0de`.
- Frozen subject roots read:
  `math/g1_tower/L578_clearance_financing_cap/`,
  `math/g1_tower/L579_bounded_recycling_exclusion/`, and
  `math/g1_tower/L580_bounded_bank_sunit_exclusion/`.  For each root the
  claim card, `_proof.md`, and top-level `evidence/` tree were read.
- Other sanctioned frozen reads:
  `.fractal/main.collatz.g1.verify_repair_wave/REPORT.md` and the L577
  precedent card
  `math/g1_tower/L577_anchor_clearance_reduction/_index.md`.
- Live read at verdict filing: `main.collatz:math/lemmas.md`, and only the
  rows named under the dependency sections below.
- Local reproduction carrier:
  `harness/disjoint_reproduction.py`; booking carrier:
  `harness/booking_fidelity.py`; fresh keeper carrier:
  `harness/keeper_rerun.sh`.  All use the Python standard library or shell
  tools and exact integers.  Full outputs are under `harness/runs/`.
- Budget read from `config.json`: total cap USD 120, iteration cap USD 60,
  reserve USD 12, and 90-minute step timeout.

## Independence

The PREPARE isolation commands printed the following four required facts.

1. **Committed-clean/no-merge invariant.** `git status --porcelain=v1`
   printed only
   `?? .fractal/main.collatz.verify_g1_countersign/`; there was no tracked
   change outside this vehicle.  `MERGE_HEAD` printed `absent`,
   `git diff --check` printed nothing, and
   `git log --oneline --merges main.collatz..HEAD` printed nothing.
2. **Merge-base invariant.** Both `git merge-base main.collatz HEAD` and
   `git rev-parse HEAD` printed
   `e6870cdc2986eeecde8f1314de3e7c2674313b85`.
3. **Pins resolve.** `git cat-file -t` printed `commit` for both
   `e6870cdc2986eeecde8f1314de3e7c2674313b85` and
   `751891a6a4575e086cbe9e7ea2bed24015b5cf2f`.
4. **Pinned archive read.** A path-scoped
   `git archive e6870cdc2986eeecde8f1314de3e7c2674313b85 --
   math/lemmas.md` listed `math/` and `math/lemmas.md`.  The three subject
   trees and the sanctioned steward report were then extracted by similarly
   path-scoped archives, never read from a mutable author worktree.

`fractal radio subs` printed only its header, so the subscription table was
empty.  The normal inbox listing printed no unread message.  The sole opened
message was the commissioning parent's priority-8 pin clarification, UUID
`808A3970` ("Commissioning directive: artifact freeze = e6870cdc
(step-template pin literal 363fde28 is a seed defect, void)").  Disclosure,
stated exactly: the seed's inbox seal names KILL/STOP only, so opening this
message went beyond the seal's letter.  The mitigation record: the sender is
the commissioning parent itself, voiding its own defective seed literal —
operationally a partial stop of the defective pin; the node had already
established the same resolution independently at PLAN, from command output,
before any read (the plan of record carries that derivation); and the
message contains no verdict-bearing content.  Whether the blind held is the
commissioner's to grade at intake.  No sibling or author scratch, plan,
memory, or report other than the one sanctioned steward report was read.  The attack list in
`tmp/execute/attack_design.md` was fixed before that report's lot sections
were opened.

The steward report's own Independence section is internally consistent.  It
records no merge, an invariant merge-base equal to its named freeze
`751891a6a4575e086cbe9e7ea2bed24015b5cf2f`, both pins resolving as commits,
path-scoped archive extraction, an empty subscription table, and its sole
inbox UUID `7069B892` left unopened.  Its recorded parent movement is outward
integration of its own commits, not incoming upstream bytes.  This paragraph
checks the record's consistency only; it does not re-litigate that audit.
The final fresh command output is preserved at
`harness/runs/isolation_final.txt`.

## Seed observations

The deployed step text retained an obsolete literal pin.  Commissioner
message `808A3970` directs that the mission freeze is the full
`e6870cdc2986eeecde8f1314de3e7c2674313b85` and that the stale literal
`363fde...` is void wherever it conflicts.  NODE.md, the plan, the pinned
objects, and this report all use the commissioned full hash.  No other seed
ambiguity affected the walk.

## L578 (a) Restatement

Work on a positive orbit of the shortcut map
\[
T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even}.\end{cases}
\]
Put \(v(x)=v_2(x+1)\) and
\(D3(x)=\max_{k\ge0}(3v(T^kx)-2k)\), where the maximum is attained; a
point is pd exactly when \(D3(x)=3v(x)\).  An anchor is the start \(r\) of a
maximal odd run, has depth \(d=v(x_r)\), even exit \(e=r+d\), and clearance
\(Q_r=D3(x_e)\).  Write \(L3=\log_2 3\),
\(c=5-3L3>0\), certified by \(3^3<2^5\), and
\(c_6=5-3\log_2(19/6)>0\), certified by
\(19^3<32\cdot6^3\), and let
\(\widetilde\eta\) be the sum of
\(\log_2(1+1/(3x_j))\) over the odd steps of a witness window.

1. At every pd anchor, without assuming divergence,
   \(Q_r\le5d\le5\log_2(x_r+1)\); the last inequality uses
   \(2^d\mid x_r+1\).  The pd hypothesis is essential: the first anchor of
   the orbit of \(9\) has \(d=1\), is not pd, and has \(Q=7>5d\).
2. On every positive orbit, for every anchor with \(Q_r>0\), choose the
   earliest later anchor attaining the closed clearance maximum.  If its
   distance from the exit is \(\tau\), its depth is \(D\), and the window
   has \(E\) even and \(O\) odd steps, then
   \(E+O=\tau\), \(E\ge g\ge1\), and
   \(Q_r=3D-2\tau\).  Unconditionally,
   \[
   Q_r\le3(\log_2x_e+1)+3\widetilde\eta-5E-cO
   \]
   and equivalently
   \[
   2^{Q_r+5\tau}\prod_{\rm odd}(3x_j)^3
   \le8x_e^3\,3^{3O}\prod_{\rm odd}(3x_j+1)^3.
   \]
   Replacing the separate charges by
   \(Q_r\le3(\log_2x_e+1)+3\widetilde\eta-c\tau\) is strictly weaker.
3. On a divergent orbit, after a fixed prefix, L29 gives distinct values
   tending to infinity and L134 gives
   \(\widetilde\eta\le O\log_2(19/18)\).  Consequently
   \(5E+c_6O<3(\log_2x_e+1)\),
   \(E<\frac35(\log_2x_e+1)\), and
   \(32^E<8x_e^3\); in particular the block gap \(g\) obeys the same strict
   bound.  This is an even-step bound, not a bound on the whole window,
   and its coefficient improves the corresponding \(\tau\)-form comparison
   by the stated factor above 409.
4. Still on divergent orbits, but only for windows with \(O\ge1\), the
   span packing estimate gives
   \(\widetilde\eta\le1/(2\ln2)+\frac16\log_2O\).  With
   \(X=\log_2x_e+1\) and
   \(\kappa=c-\frac16>1/30\), this yields
   \[
   \tau<90X+45/\ln2+15
   \]
   and
   \[
   Q_r\le3\log_2x_e+3+\frac{3}{2\ln2}
      +\frac12\log_2(90X+45/\ln2+15),
   \]
   hence \(3\log_2x_e+O(\log\log x_e)\).  Here
   \(\log_2N\le N/3+1\) for integers \(N\ge1\) is certified at the
   induction edge by \(2\cdot4^3>5^3\), and \(\kappa>1/30\) by
   \(3^5<2^8\).  A positive-clearance window may have \(O=0\);
   then no \(\log O\) is used and the direct form gives
   \(Q_r\le3(\log_2x_e+1)-5E\) and
   \(\tau=E<\frac35(\log_2x_e+1)\).
5. Under horn H1 in its eventually-always TENDING form, L577 says
   \(Q_r\to\infty\) along pd anchors.  Eventually at every such anchor,
   \(d\ge Q_r/5\to\infty\),
   \(D=(Q_r+2\tau)/3>(2/3)\tau\), and
   \(\log_2x_e\ge Q_r/3-1-\widetilde\eta+(c/3)\tau\).
   The witness can be chosen as the next pd anchor; these windows are
   pairwise disjoint.  For absolute suffix scores
   \(S_n=3\delta_n-2p_n\),
   \(S_n-S_{n+1}=5\delta_n-Q_n\ge0\), so these differences telescope.
6. Every eventual quantifier begins after L577's first-anchor fence and is
   eventually-always, not merely infinitely often or unbounded.  Nothing
   bounds \(x_e\); the result is a financing price board and demand
   statement, not a contradiction or a kill.

## L578 (b) Checklist

- **Almost-all promoted to all — not found.** The unconditional and
  divergent-tail quantifiers are separated.
- **Induction presupposes termination — not found.** The only elementary
  induction is the finite logarithm bound.
- **Probabilistic/averaging heuristic as proof — not applicable.**
- **Circular Collatz-equivalent premise — not found.** L577/L521/L134/L29
  are explicit premises, and no conclusion is global termination.
- **Exceptional set dropped — not found.** The fixed prefix, \(O=0\), and
  first-anchor cases are retained.
- **2-adic conjugacy misuse — not found.** Only integer valuations of actual
  orbit values are used.
- **Finite verification overreach — not found.** The finite runs test
  identities and mutations, not the universal theorem by enumeration.
- **Relaxed/averaged convergence substituted — not applicable.**
- **Model-class transport instead of entailment — not applicable.**
- **Infinite-family uniformity from finite samples — not found.** Constants
  follow the displayed inequalities, not the seed battery.
- **Consequence sentences audited — passed.** In particular the weaker
  \(\tau\)-form, even-step consequence, canonical witness, and \(O=0\)
  branch were attacked separately.
- **Sequence inventory bounds — passed.** Divergence, the tail floor,
  \(O\ge1\), and H1 are all fenced where used.
- **Reproducibility notes — mathematical keeper passed; booking record
  defective.** The exact keeper JSON byte-matched, but the tier-1 card's
  roadmap still records verification as open.
- **Verdict words — passed in the steward report.** It spells
  `refutation-failed`.
- **Certified-bracket functions — not applicable.**
- **Decorative harness legs — not found.** Exact failures are named for
  coefficient \(5\to4\), certificate exponent \(5\tau\to6\tau\),
  endpoint factor \(8\to4\), and next-pd-to-next-anchor.

The two pointed disciplines were checked at their governing pages: no orbit
ensemble statistic is used, and the keeper/disjoint legs each have concrete
red inputs.

## L578 (c) Weakest steps

1. L521's window inequality at the even exit says
   \(D\le\log_2x_e+1+L3\,O-\tau+\widetilde\eta\).
   Multiply by three, subtract \(2\tau\), substitute
   \(Q=3D-2\tau\) and \(\tau=E+O\), and use
   \(3L3\,O-5(E+O)=-5E-cO\).  Exponentiation, with all factors
   positive, gives the integer certificate term for term.
2. On a divergent tail, every odd value is eventually at least \(6\);
   therefore each funding factor is at most \(19/18\).  Substitution leaves
   the positive charge \(c_6O\).  Since \(Q>0\), dropping that charge yields
   \(5E<3(\log_2x_e+1)\).  The \(O=0\) case uses this direct inequality and
   never invokes \(\log O\).
3. Let \(\rho^\ast\) be the earliest anchor attaining the later score
   maximum.  It dominates every later anchor and is pd; an earlier
   intervening anchor has smaller score and an in-run pd point would pull
   back to a pd anchor.  Thus \(\rho^\ast\) is the next pd anchor.  With
   \(Q_n=S_{n+1}+2E_n\) and \(E_n=p_n+\delta_n\), direct subtraction gives
   \(S_n-S_{n+1}=5\delta_n-Q_n\), hence the telescope.

## L578 (d) Strongest attack

The structurally disjoint run command was:

```sh
python3 .fractal/main.collatz.verify_g1_countersign/harness/disjoint_reproduction.py \
  --lot L578 --seed-limit 512 --step-cap 10000 \
  --output .fractal/main.collatz.verify_g1_countersign/harness/runs/L578_disjoint_results.json
```

It advances raw shortcut trajectories, closes the \(1\leftrightarrow2\)
cycle by an exact Bellman suffix calculation, and discovers anchors from
parity.  The keeper instead jumps anchor batches and uses direct all-later
anchor scores, so the routes do not share transition or suffix-recurrence bug
classes.  The output printed exactly:

```text
totals: {"anchors": 5061, "certificates": 3396, "positive_q": 3396, "seeds": 516}
examples: {"positive_clearance_O_zero": {"E": 1, "O": 0, "Q": 1, "e": 1, "r": 0, "rstar": 2, "seed": 1, "tau": 1}}
mutation_failing_input certificate_5tau_to_6tau: {"Q": 1, "left_mutated": 128, "r": 0, "right": 64, "seed": 1, "tau": 1}
mutation_failing_input endpoint_factor_8_to_4: {"left": 64, "r": 0, "right_mutated": 32, "seed": 1}
mutation_failing_input next_pd_to_next_anchor: {"next_anchor": 30, "next_pd": 33, "r": 26, "seed": 27}
mutation_failing_input pd_coefficient_5_to_4: {"Q": 5, "d": 1, "pd": true, "r": 23, "seed": 27}
PASS L578 structurally disjoint exact-arithmetic reproduction
```

Any missing mutation witness or any false certificate makes the leg exit
nonzero.  Thus the strongest mathematical attacks failed: the underlying
verdict remains `refutation-failed`.  The separate booking attack succeeded:
`booking_fidelity.py` printed
`DEFECT incomplete-tier-booking-roadmap` at card lines 209 and 219.

## L578 (e) Dependencies

The live parent ledger gives `proved`, tier 1, and no stale mark for L577,
L521, L134, and L29, which supply the clearance frame, LOCK/window
inequality, funding estimates, and divergence/distinctness.  L63 is the
prefix-form ancestor named for orientation, not the span-form premise used in
the proof; it also stands `proved`, tier 1, without a stale mark.  There is no
batch-internal dependency on L579 or L580.

## L578 Walk

**1. KEEPER RE-RUN.** Fresh rerun:

```sh
bash .fractal/main.collatz.verify_g1_countersign/harness/keeper_rerun.sh L578
```

The preserved invocation underlying that wrapper uses seed limit 3000 and hop
cap 20000.  It printed 3,013 seeds, 49,898 anchors, 34,004 positive-\(Q\)
windows, 31,360 \(O=0\) windows, all twelve saturation skeletons, every
certificate/mutation row, and ended
`PASS all L578 finite identity, cap, canonical-witness, and telescope checks`,
exactly as the keeper record specifies.  Fresh and committed JSON were
byte-identical, both SHA-256
`e04c8e74741273dacd24dc4f3f04ad34edda95932146ba150f2167839a7b170c`.
The complete stdout, result, and comparison are
`harness/runs/L578_keeper_stdout.txt`,
`harness/runs/L578_keeper_results.json`, and
`harness/runs/L578_keeper_cmp.txt`.  Seed \(1\) with a
\(5\tau\to6\tau\) mutation is one input that makes the certificate leg fail.

**2. BYTE-STABILITY.** Between steward freeze `751891a6...` and docket pin
`e6870cdc...`, the statement block, `_proof.md`, and six-file top-level
evidence manifest are byte-identical.  Statement SHA-256 is
`06c10a75b24ff383c3dd84f6c17262b3a8c580eb8a4f77cd8294a4459c34fe2b`;
proof SHA-256 is
`ad1132676f711fb8f98c20b87cdde04a42181ab163b249fdbc9ca9e7f9f470b5`.

**3. CEREMONY HONESTY — defect.** Within this docket's scope, booking commit
`73184aba...` changes exactly the L578/L579/L580 cards and
`math/lemmas.md`; the L578 hunks are its tier cell and Current-standing
record, and the cited `refutation-failed` word matches the steward report.
But the same booked card still has
`math/g1_tower/L578_clearance_financing_cap/_index.md:209-211` unchecked
for independent verification and `:219-220` still instructing a
re-verification pass.  Under `wiki/nodes/verify.md`'s grading clause, the
booking omitted mandatory card-owned record surfaces.  Repair shape: the
claim owner checks that completed roadmap item and removes or rewrites the
stale Next item; this countersign changes neither.

**4. ISOLATION RECORD.** The steward report records all four required
isolation facts: committed no-merge state, unchanged merge-base equal to its
freeze, pin resolution, and pinned path-scoped archive reads.  Its empty
subscription table and unopened inbox UUID agree with that record.  No
internal contradiction was found in the L578 isolation record.

## L578 Verdict

**`countersign-defect`.** Exact defect:
`math/g1_tower/L578_clearance_financing_cap/_index.md:209-211` and
`:219-220`.  The underlying mathematical audit word remains
`refutation-failed`; this verdict is solely about the incomplete booking.

## L579 (a) Restatement

Use L379's plus-lane anchor coordinates:
\(x_r+1=2^dm\), with \(d\ge1\), \(m\) odd, and consecutive anchors obeying
\[
m'2^{d'+g}=3^dm+(2^g-1),\qquad
g=v_2(3^dm-1)\ge1.
\]
A hop type is \((m',m,2^g-1)\), and \(L3=\log_2 3\) satisfies
\(3/2<L3<8/5\).

1. For fixed positive \(\mu,\mu',c\), any two distinct positive exponent
   solutions of \(2^a\mu=3^b\mu'+c\) differ in both exponents, in the same
   direction, and satisfy
   \[
   |a_2-a_1|\,3^{v_3(\mu)+1}
   \ge2\,3^{\min(b_1,b_2)}.
   \]
   The valuation argument is insensitive to the sign of \(c\), so the same
   statement holds in the twin lane.
2. Every hop has \(2^{d'+g}m'\ge3^d+1\); when \(2^g\le3^d\), it also has
   \(2^{d'+g}m'<3^d(m+1)\).  Thus if \(g\le G\) and both mantissas are at
   most \(M\),
   \[
   d'>L3\,d-G-\log_2M,\qquad
   d'<L3\,d+\log_2(M+1)-1.
   \]
   With \(C=G+\log_2M\), depth strictly increases once
   \(d>C/(L3-1)\).
3. This next assertion is for every positive \(T\)-orbit, with no
   divergence, distinctness, or height hypothesis.  Let \(G,M\ge1\) be
   integers, let \(S\) be the odd positive integers at most \(M\),
   \(P=|S|^2G\), and \(D_0=(G+\log_2M)/(L3-1)\).
   If \(P+1\) consecutive hops all have gap at most \(G\), both endpoint
   mantissas at most \(M\), and first depth
   \(d_N>\max(D_0,G)\), then
   \[
   2\,3^{d_N-1}\le
   M\!\left(L3^{P+1}(d_N+2\log_2(M+1))+G\right).
   \]
   If \(d^*(G,M)\) is the least positive integer violating this display,
   no such window starts above \(d^*\).  It is effectively computable with
   \(L3<8/5\), and the certified bounds are
   \(d^*(1,9)\le17\), \(d^*(2,9)\le28\), and
   \(d^*(3,27)\le261\).
4. With \(P=\lceil M/2\rceil^2G\) and
   \(\alpha=\log_3(\log_2 3)\),
   \(d^*(G,M)=\alpha P+o(P)\) only in the stated inventory limit, for fixed
   \(M\).  The actual threshold is \(\max(D_0,G,d^*)\), and \(d^*\)
   dominates only when
   \(\alpha\lceil M/2\rceil^2>1/(L3-1)\).  There is no inventory-free
   asymptotic: at \(M=1\), \(D_0\sim G/(L3-1)\).
5. A divergent positive orbit cannot have an infinite consecutive-anchor
   tail with both \(g_n\le G\) and \(m_n\le M\).  Equivalently, every
   infinite anchor tail has
   \(\limsup\max(g_n,m_n)=\infty\).  Quantitatively, a gap-\(G\) stretch
   longer than \(\lceil B/2\rceil^2G\), beginning above
   \(\max(D_0(G,B),G,d^*(G,B))\), contains a mantissa greater than \(B\).
   Only on inventories where \(d^*\) dominates may the displayed
   square-root inversion be used; its exact integer reading retains
   \(B\ge2\lceil B/2\rceil-1\), not a uniform constant-2 bound, and it says
   nothing about the depth reached by a shorter stretch.
6. Over any \(N\) consecutive hops,
   \[
   \log_2m_N-\log_2m_0
   =\sum_{n<N}(L3\,d_n-d_{n+1}-g_n)+\sum_{n<N}\epsilon_n,
   \]
   where
   \(\epsilon_n=\log_2(1+(2^{g_n}-1)/(3^{d_n}m_n))\) and
   \(0<\epsilon_n<\log_2(1+1/x_{r_{n+1}})\).
   For pairwise-distinct actual values, the error is less than
   \(\log_2(N+1)\).  On a divergent orbit L683 makes the infinite error sum
   an orbit-dependent finite constant \(C\), with no effective bound.  No
   divergence of the accumulated deficit is claimed.  In the general
   distinct-values case, a bank increase of \(S\) certifies accumulated
   depth-growth deficit at least
   \(S-\log_2(N+1)-\log_2m_0\); on a divergent orbit the corresponding
   \(N\)-free bound is \(S-C-\log_2m_0\).
7. The exclusion concerns consecutive stretches.  Sparse bounded-data
   recurrences separated by unbounded excursions remain open; the result
   does not kill H1 or L527.  Everything is effective except the
   divergent-orbit constant \(C\), and no height fence is used.

## L579 (b) Checklist

- **Almost-all promoted to all — not found.** Window, tail, and divergent
  quantifiers are explicit.
- **Induction presupposes termination — not found.** Depth iteration is over
  the finite prescribed window.
- **Probabilistic/averaging heuristic as proof — not applicable.**
- **Circular Collatz-equivalent premise — not found.**
- **Exceptional set dropped — not applicable.**
- **2-adic conjugacy misuse — not found.** LTE is applied to exact integer
  equations.
- **Finite verification overreach — not found.** The thresholds 17, 28, and
  261 are examples of the general inequality.
- **Relaxed/averaged convergence substituted — not applicable.**
- **Model-class transport instead of entailment — not applicable.**
- **Infinite-family uniformity — passed.** The asymptotic fixes \(M\), the
  threshold retains \(D_0\), and the card expressly rejects moving-\(B\)
  uniformity.
- **Consequence sentences — passed.** The ceiling unit, first-depth reading,
  sparse-return exception, and log-count/constant-\(C\) alternatives are
  stated separately.
- **Sequence inventory bounds — passed.** \(G,M,B,P\), consecutive length,
  first depth, and divergence are named at each use.
- **Reproducibility notes — mathematical keeper passed; booking record
  defective.** The literal `/tmp/L579_verify_results.json` rerun
  byte-matched; the roadmap still calls the booked verification open.
- **Verdict words — passed in the steward report.** It spells
  `refutation-failed`.
- **Certified-bracket functions — passed.** The keeper fails if its explicit
  threshold cap cannot find the first certified violation.
- **Decorative harness legs — not found.** LTE's deleted \(+1\), the deleted
  leading factor \(3\), lowered threshold, and \(N+1\to N\) each have exact
  red inputs.

The pointed evidence and ensemble disciplines pass: no statistical ensemble
claim is made, and each implemented clause has an exhibited mutation.

## L579 (c) Weakest steps

1. Subtract two same-type equations with \(a_2>a_1\), \(b_2>b_1\):
   \[
   2^{a_1}\mu(2^{\Delta a}-1)
   =3^{b_1}\mu'(3^{\Delta b}-1).
   \]
   Since \(v_3(3^{\Delta b}-1)=0\), LTE gives
   \(\operatorname{ord}_{3^k}(2)=2\cdot3^{k-1}\mid\Delta a\) for
   \(k=b_1-v_3(\mu)\), which is exactly the claimed separation.  The carry
   has disappeared, proving sign-independence.
2. Above \(D_0\), the depth pinch propagates strict growth across the whole
   window.  There are \(P+1\) hops but only \(P\) types, so two hops share a
   type.  LTE gives an exponential lower bound in the first depth, whereas
   iteration of the upper depth pinch gives the displayed linear-times-
   \(L3^{P+1}\) upper bound.  Their first crossing defines \(d^*\).
3. Taking logarithms of THEOREM U's exact factor form gives the telescope.
   Distinct landing values are positive integers, so after sorting their
   reciprocal factors are bounded by those for \(1,\ldots,N\), whose product
   telescopes to \(N+1\).  On a divergent orbit, L683 replaces this
   log-count bound by a finite but ineffective orbit constant.

## L579 (d) Strongest attack

The structurally disjoint command was:

```sh
python3 .fractal/main.collatz.verify_g1_countersign/harness/disjoint_reproduction.py \
  --lot L579 --exp-max 32 --type-max 15 --threshold-cap 1000 \
  --output .fractal/main.collatz.verify_g1_countersign/harness/runs/L579_disjoint_results.json
```

This route fixes a hop type, scans the right exponent, factors the exact
quotient, and clears denominators in threshold tests.  The keeper generates
signed carries from an \((a,b)\) grid and uses `Fraction` products.  It
printed:

```text
inhabited_types: 306
multi_solution_types: 37
solution_pairs_checked: 37
thresholds: {"G1_M9": {"P": 25, "advertised_upper": 17, "first_certified_violation": 17, "twice_log_upper": 8}, "G2_M9": {"P": 50, "advertised_upper": 28, "first_certified_violation": 28, "twice_log_upper": 8}, "G3_M27": {"P": 588, "advertised_upper": 261, "first_certified_violation": 261, "twice_log_upper": 10}}
mutation_failing_input delete_LTE_plus_one: {"actual_v3_2powt_minus_1": 1, "mutated_v3_t_over_2": 0, "t": 2}
mutation_failing_input lower_threshold_by_one: {"G": 1, "M": 9, "first_certified_violation": 17, "mutated_upper": 16}
mutation_failing_input replace_N_plus_1_by_N: {"N": 1, "mutated_upper": 1, "product_f_denominator": 3, "product_f_numerator": 4, "seed": 1, "true_upper": 2}
PASS L579 structurally disjoint exact-arithmetic reproduction
```

The historical keeper's final `REFUTATION witness` line concerns the old
literal-\(0.42\), inventory-free wording.  The booked statement instead uses
the exact \(\alpha\), fixes the asymptotic inventory, and retains \(D_0\);
that old witness does not refute the booked bytes.  No new mathematical
counterexample was found, so the underlying word remains
`refutation-failed`.  The booking attack did succeed at card lines 249 and
264.

## L579 (e) Dependencies

The live parent ledger gives `proved`, tier 1, and no stale mark for L379,
L29, and L683.  They supply THEOREM U, divergence/distinctness, and the
reciprocal-sum floor respectively.  No claim in this three-lot batch is
consumed as a premise.

## L579 Walk

**1. KEEPER RE-RUN.** Fresh rerun:

```sh
bash .fractal/main.collatz.verify_g1_countersign/harness/keeper_rerun.sh L579
```

The literal `/tmp/L579_verify_results.json` path matters because it is
serialized.  The rerun printed 162 inhabited types, 26 recurrent pairs
(11 positive-carry and 15 negative-carry), 1,513 seeds, 22,724 hops, the
certified thresholds 17/28/261, all mutation inputs, and the two recorded
closing lines digit-for-digit.  Fresh and committed JSON were byte-identical,
both SHA-256
`b5048b425218e951a941b6d1683b57abf95d9762c7f891225281f2981901b66e`.
The complete artifacts are
`harness/runs/L579_keeper_stdout.txt`,
`harness/runs/L579_keeper_results.json`, and
`harness/runs/L579_keeper_cmp.txt`.  A preliminary run with a different
output path was correctly rejected as a byte mismatch and is recorded in the
ignored execute ledger; the exact documented rerun is the adjudicating one.
Input \(t=2\) makes the deleted-LTE-\(+1\) control fail.

**2. BYTE-STABILITY.** The statement block, `_proof.md`, and six-file
top-level evidence manifest are byte-identical between `751891a6...` and
`e6870cdc...`.  Statement SHA-256 is
`74fd21e359d75717b8af0ec73466281cd21d8dc4d19265b508913fa78ba71f88`;
proof SHA-256 is
`4718667b74e56d2f27bca8049f24b32236937f464d78eba62ddf1511aadf448e`.

**3. CEREMONY HONESTY — defect.** The booking commit's scoped L579 changes
are the tier cell and Current-standing record, and its
`refutation-failed` citation matches the steward's verdict.  But
`math/g1_tower/L579_bounded_recycling_exclusion/_index.md:249-251` leaves
independent verification unchecked and `:264-265` still demands the
re-verification.  The verify charter makes the asserted tier booking
incomplete.  Repair shape: the claim owner checks the completed item and
removes or rewrites the stale Next instruction.

**4. ISOLATION RECORD.** The steward report contains the complete,
internally consistent pin/no-merge/merge-base/archive record, plus empty
subscriptions and its sealed inbox UUID.  No L579-specific inconsistency
appears in that isolation section.

## L579 Verdict

**`countersign-defect`.** Exact defect:
`math/g1_tower/L579_bounded_recycling_exclusion/_index.md:249-251` and
`:264-265`.  The mathematical audit word quoted by the booking is correctly
`refutation-failed`.

## L580 (a) Restatement

Use the same anchor coordinates and THEOREM U as above, with \(d,d',g\ge1\)
and odd endpoint mantissas.  Divergence is used only where L29 supplies
values tending to infinity and pairwise distinctness.  Conditional on the
cited, qualitative and ineffective Evertse 1984 theorem—fixed number field,
finite place set, fixed number of nonzero terms, and no vanishing proper
subsum imply finitely many projective S-unit solutions—the claim says:

1. For every fixed integer \(M\ge1\), a divergent positive \(T\)-orbit has
   only finitely many consecutive-anchor hops whose two endpoint mantissas
   are at most \(M\).  For fixed odd \(m,m'\), THEOREM U becomes
   \[
   m3^d+2^g-m'2^{g+d'}-1=0.
   \]
   Its four terms are S-units for
   \(S=\{\infty,2,3\}\cup\{p:p\mid mm'\}\).  Parity and positivity exclude
   two-term cancellation; a three-term cancellation would force its
   nonzero complementary singleton to vanish.  Evertse therefore gives
   finitely many projective tuples, the coordinate \(-1\) pins scale, and
   only finitely many exponent triples occur.  There are finitely many
   endpoint pairs, and L29 permits each source anchor \(2^dm-1\) only once.
   Hence, after a finite prefix, low-bank anchors are isolated, high-bank
   anchors have lower density at least \(1/2\) in all-anchor index, no
   bounded-mantissa tail exists, and \(\limsup m_r=\infty\).  This deletes
   L579's gap hypothesis but loses its effectivity.
2. For every fixed \(M,K\ge1\), only finitely many anchor pairs with both
   endpoint mantissas at most \(M\) are separated by at most \(K\) hops.
   For a \(W\)-hop chain, \(1\le W\le K\), put
   \(a_i=d_{i+1}+g_i\),
   \(A_i=\sum_{j<i}a_j\), and
   \(D_i=\sum_{j=i}^{W-1}d_j\).  Iterating THEOREM U gives
   \[
   m_W2^{A_W}=m_03^{D_0}
      +\sum_{i<W}(2^{g_i}-1)2^{A_i}3^{D_{i+1}}.
   \]
   The expanded \(2W+2\)-term S-unit sum contains no intermediate
   mantissa, so its place set depends only on \(2,3,m_0,m_W\).
   Exactly two terms are odd; the remaining valuations follow the strict
   ladder
   \(g_0<A_1<A_1+g_1<\cdots<A_W\).  A proper subsum with one odd term
   fails by parity, with none fails by its unique least valuation, and with
   both would leave a vanishing complement with none.
   Projective ratios
   \(N_i/P_i=2^{g_i}\),
   \(P_{i+1}/N_i=(2/3)^{d_{i+1}}\), and the two endpoint ratios recover the
   full exponent word.  Thus only finitely many words and source anchors
   occur.  If low-bank anchors recur infinitely often, their consecutive
   return distances tend to infinity.
3. The marginal claim is the on-exceptional-fiber and above-fence regime not
   already covered by L376's effective \(u=1\) diagonal below
   \(X_f<82.2\,OE\) or L381's off-exceptional-fiber result below
   \(114\,OE/\ln2\) and \(q_{217}\); those rows are positioning, not
   premises.  The result is fence-free but qualitative.
4. The result is ineffective: it gives no finite-prefix bound, no
   scale-uniform cutoff, no \(m_r\to\infty\), no comparison with clearance,
   and no transfer from all anchors to the pd stream.  It is per fixed
   \(K\), so bounded-bank returns after unbounded hop distances remain open.
   No H1 input is used and no door is opened.  The positive Mersenne carry
   \(2^g-1\) is the sign site; \(v_2(x+1)\) supplies the anchor
   coordinates.

## L580 (b) Checklist

- **Almost-all promoted to all — not found.** Finiteness is conditional on
  the imported theorem but universally quantified over the fixed
  inventories stated.
- **Induction presupposes termination — not found.** Bridge induction is over
  fixed finite \(W\).
- **Probabilistic/averaging heuristic as proof — not applicable.**
- **Circular Collatz-equivalent premise — not found.**
- **Exceptional set dropped — not found.** The finite prefix is retained
  before the density consequence.
- **2-adic conjugacy misuse — not found.** Valuation arguments concern the
  displayed integer terms.
- **Finite verification overreach — not found.** Computation checks the
  finite assembly; Evertse, explicitly imported, carries qualitative
  finiteness.
- **Relaxed/averaged convergence substituted — not applicable.**
- **Model-class transport instead of entailment — not applicable.**
- **Infinite-family uniformity — passed.** \(M,K,W\), place set, and term
  count are fixed before Evertse is applied; no effective uniform cutoff is
  claimed.
- **Consequence sentences — mathematical consequences passed; source
  description defective.** Isolation and density consequences retain their
  finite-prefix and stream fences, but the statement's “source-carried”
  phrase contradicts its own source note.
- **Sequence inventory bounds — passed.** Both exclusions quantify per fixed
  \(M\), and the bridge per fixed \(K\).
- **Reproducibility notes — keeper passed; card wording and booking record
  defective.** The old-pin citation finding and current no-copy note agree,
  but the current statement does not.
- **Verdict words — passed syntactically.** The steward report and booking
  spell `refutation-failed`.
- **Certified-bracket functions — not applicable.**
- **Decorative harness legs — not found.** Reversed carry, zero depths,
  omitted endpoint primes, dropped intermediate depth, and swapped
  coordinates all have exact failures.

No orbit ensemble statistic occurs.  The evidence legs have named red inputs;
the source-carriage attack itself names the consistent card wording that
would make it fail.

## L580 (c) Weakest steps

1. For a fixed endpoint pair, the four terms are nonzero S-units in a fixed
   finite place set.  Exhaust the possible proper subsums: opposite-sign
   pairs cannot cancel by odd/even parity or \(d,d',g\ge1\), and a
   three-term cancellation would force the remaining singleton to vanish.
   The \(-1\) coordinate removes projective scaling.
2. In the bridge sum, exactly two terms have valuation zero and all remaining
   terms have distinct positive valuations in the displayed ladder.  A
   vanishing subsum with zero, one, or two odd terms is impossible,
   respectively by the unique least valuation, parity, or the same argument
   applied to its nonempty complement.  This is the complete
   nondegeneracy audit.
3. Projective ratios are invariant under common scaling and successively
   recover \(g_i\), each intermediate \(d_{i+1}\), and both endpoint
   depths.  The exponent word and \(m_0\) determine
   \(x=2^{d_0}m_0-1\); L29 turns finite words into finite visits.

## L580 (d) Strongest attack

The structurally disjoint command was:

```sh
python3 .fractal/main.collatz.verify_g1_countersign/harness/disjoint_reproduction.py \
  --lot L580 --word-bound 3 --width-max 3 --source-m-max 255 \
  --endpoint-m-max 63 \
  --card .fractal/main.collatz.verify_g1_countersign/tmp/pin_docket/math/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md \
  --output .fractal/main.collatz.verify_g1_countersign/harness/runs/L580_disjoint_results.json
```

It enumerates forward exponent words and source mantissas, divides THEOREM U
exactly, exhausts proper subset sums, and recovers exponents by integer
valuations.  The keeper enumerates backwards from endpoints and uses
`Fraction` ratios, so their generation and recovery bug classes differ.
The first implementation stopped nonzero because its local odd-support helper
had not removed powers of two; the failed JSON/stdout are retained with
suffix `_failed_odd_support`.  After repairing only that helper, the run
printed:

```text
generated_chain_counts: {"W1": 106, "W2": 101, "W3": 110}
normalized_projective_tuples: 317
source_carriage_wording_attack: {"failing_input": "a card with either phrase repaired so the two carriage assertions agree", "sources_say_no_frozen_copy_carried": true, "statement_says_source_carried": true, "wording_conflict": true}
mutation_failing_input drop_positive_depth_hypotheses: {"interpretation": "d=d'=0,m=m'=1,g=1", "terms": [1, 2, -2, -1], "zero_subset": [1, 2]}
mutation_failing_input omit_endpoint_primes: {"endpoint_extra_primes": [7], "mantissas": [9, 7], "offending_term": 28, "word": [1, 1, 1]}
mutation_failing_input reverse_mersenne_carry: {"left": 4, "mantissas": [1, 1], "mutated_right": 2, "word": [1, 1, 1]}
PASS L580 structurally disjoint exact-arithmetic reproduction
```

Thus the algebraic reductions survived, but the pre-registered wording attack
succeeded.  At the docket pin,
`math/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md:13` says
“no frozen copy carried,” whereas the statement at `:22-24` says
“source-carried, cited.”  The steward report's L580 strongest-attack section
quotes the repaired no-copy note and its verdict says “Both repaired notes
are accurate,” but it never reconciles this statement phrase.  Repair shape:
the claim owner either changes “source-carried” to a citation-only
description or actually carries a frozen source and hash consistently.  This
seat does not choose between those repairs.

## L580 (e) Dependencies

The live parent ledger gives `proved`, tier 1, and no stale mark for L379,
L577, and L29.  They supply THEOREM U, its anchor-stream reading, and
distinctness.  Evertse 1984 is an external theorem and the claim is explicitly
conditional on its qualitative finiteness statement; this countersign did not
re-litigate its published proof.  L376/L381 are positioning references and
L579 is a comparison target, not a premise.  There is no batch-internal
dependency.

## L580 Walk

**1. KEEPER RE-RUN.** Fresh, search-hygiene-preserving rerun:

```sh
bash .fractal/main.collatz.verify_g1_countersign/harness/keeper_rerun.sh L580
```

The wrapper extracts the docket lot and the historical L580 lot path only;
it narrows the keeper README's old whole-tree archive because this commission
forbids unscoped archives.  The main program uses
\(d,g\le3\), endpoint mantissa at most 63, source cap 1,000,000, bridge
width at most 3, and six saturation hops.  It printed chain counts
139/187/284, 610 projective tuples, all twelve saturation rows, six exact
mutation inputs, and ended
`PASS L580 reductions and primary-theorem hypothesis shape; FINDING promised frozen-source hash absent`,
matching the record.  Fresh and committed JSON were byte-identical, both
SHA-256
`6a1aeeed6c76a8aa1a3b8a8df60e3fa65e50d1d68902d114b271a373f9a2f712`.
Artifacts:
`harness/runs/L580_keeper_stdout.txt`,
`harness/runs/L580_keeper_results.json`, and
`harness/runs/L580_keeper_cmp.txt`.  The zero-depth tuple
\(1+2-2-1=0\) makes the dropped-positive-depth leg fail.

**2. BYTE-STABILITY.** Statement, proof, and the seven-file top-level
evidence manifest are byte-identical between the steward freeze and docket
pin.  Statement SHA-256 is
`5a60c0086af317bf0c488926ee20b1d439aad1fe4717d350a230b43b1a63c65f`;
proof SHA-256 is
`e9d1819d956ca7b241a22045ca7d2bcebb8e7d804361d76c9bc18cca7d33b49d`.
The docket later contains
`math/g1_tower/L580_bounded_bank_sunit_exclusion/leads/ess_uniform_count/evidence/output/results.json`,
added by `3f5194a9064f44c4a65ad8d68514df95d2a2c33d`; it is outside the
statement, proof, and top-level evidence surfaces, outside the booking
commit, and carries no evidentiary weight.

**3. CEREMONY HONESTY — defect.** The scoped booking hunk is exactly the tier
cell and Current-standing record, and its `refutation-failed` citation equals
the steward report's verdict word.  But
`math/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md:207-209`
leaves verification unchecked and `:224-225` still demands
re-verification, so the booking is incomplete under the charter.  In
addition, the card/report source-carriage inconsistency is at `:13` versus
`:22-24` and in the steward report's L580 strongest-attack/verdict
paragraphs.  Repair shape: card-owner roadmap/Next correction plus one
consistent source-carriage formulation.

**4. ISOLATION RECORD.** The steward report's Independence section is
complete and internally consistent on all four required facts, empty
subscriptions, and sealed inbox.  The defect above is in its L580 substantive
source-accounting conclusion, not in the isolation record.

## L580 Verdict

**`countersign-defect`.** Exact booking locations:
`math/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md:207-209` and
`:224-225`.  Additional fidelity inconsistency:
`math/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md:13` versus
`:22-24`, together with the steward report's unreconciled assertion that
both repaired notes are accurate.  The steward's mathematical verdict word
is nevertheless spelled `refutation-failed` and is what the booking cites.

## Batch notes

The verification order has no cycle because none of L578, L579, or L580
consumes another lot in this countersign batch.  The live ledger rows L29,
L63, L134, L379, L521, L577, L578, L579, L580, and L683 all read
`proved`, tier 1, with no stale mark at filing time.  That live standing is
reported, not altered.

The machine-readable booking walk is
`harness/runs/booking_fidelity_results.json`; its exact rerun is:

```sh
python3 .fractal/main.collatz.verify_g1_countersign/harness/booking_fidelity.py \
  --output .fractal/main.collatz.verify_g1_countersign/harness/runs/booking_fidelity_results.json \
  > .fractal/main.collatz.verify_g1_countersign/harness/runs/booking_fidelity_stdout.txt
test "$?" -eq 2
```

Diagnostic exit 2 is expected because the current input contains defects.
A consistently booked set of cards—verification boxes checked, stale
re-verification Next items removed, and L580's source-carriage statements
made consistent—would make the program return 0 and the final test fail.
