# L619 kernel-lift preflight (70.6 secondary leg)

## Outcome

**Preflight result — sequencing dossier, not a proof attempt.**  The filed L619
statement has a viable self-contained Lean rendering, but it is not currently
liftable merely by importing its filed dependencies: of `L2`, `L230`, `L370`,
and `L371`, only `L2` has a kernel claim.  The only genuinely hard missing
mathematical certificate for an L619-local proof is the exact corner-floor
fact

\[
\left\lfloor\frac{3^K}{2^A-3^K}\right\rfloor
=11235001691093021257301.
\]

The L371(i) identity and the use of the L230 closing price can be rendered
locally without lifting either whole upstream claim.  The prefix algebra,
adjacent-swap minimum, cap, and mod-4 residue are ordinary symbolic proofs.
The recommended 70.7 shape is therefore a claim-local exact floor certificate
in parallel with the prefix/tail algebra, followed by one rigid L619 triple;
do **not** first lift all of L230/L370/L371.

This dossier reads the live `| L619 |` row of `math/lemmas.md`; that row says
tier 0 and is authoritative even though a radio described later audit activity.

## Exact target and notation normalization

The prose overloads `T` for both the shortcut map and the rational corner
threshold.  A Lean statement should use:

- `collatzT : Nat -> Nat` for the existing shortcut map;
- `cornerThreshold : Rat` for `3^K / (2^A - 3^K)`;
- the exact naturals
  `K = 205632218873398596256`,
  `A = 325919355854421968365`,
  `t0 = 11235001691093021257301`,
  `Xstar = 17233559145553948757361`, and
  `D = 5998557454460927500060`.

For a positive natural `x`, put `x_i = (collatzT^[i]) x`,
`f_i = oddSteps x i`, and define the rational budget directly by the filed
sum

```text
sum i in range k, if x_i is even then 2^i / 3^f_i else 0.
```

Define the integer numerator by the filed state recurrence, with the time
index explicit:

```text
(f,b) at time 0 = (0,0)
odd  step at time i: (f,b) |-> (f+1, 3*b)
even step at time i: (f,b) |-> (f,   b+2^i).
```

The statement surface must pin that the first component equals `oddSteps x k`
and the rational budget equals `b / 3^f`; otherwise the integer class
predicate is disconnected from the orbit wording.

Suggested predicates are:

```text
ClosesAtCorner x := (collatzT^[A]) x = x /\ oddSteps x A = K
InCornerWindow x := cornerThreshold < x /\ x <= Xstar
SamePrefix x y k := forall i < k, parity (x_i) = parity (y_i)
BudgetKilled x k := (budgetNum x k) * t0 > (D+1) * 3^(oddSteps x k)
```

The main theorem should have named parts for (a) the exact `Y_i`/budget
identity, (b) the corner cap for every `2 <= k <= 122`, (c) the shared-prefix
class exclusion (closure only, not minimality), and (d) the general mod-4
minimum residue.  The class theorem should explicitly quantify `y` and use
`SamePrefix x y k`; merely proving the cap for one orbit does not faithfully
render “the whole shared-prefix class.”

The prose's strict cap actually implies that an equality-class contains no
closing member, but the implemented sieve predicate is deliberately only
`>`, not `>=`.  Fidelity should preserve this distinction: define and prove
the advertised `>` pruning rule and record that equality is not *pruned by
that rule*; do not formalize the prose fence as an assertion that equality
could close.

## Kernel inventory

### Resident

- `Collatz.Core` supplies `collatzT`, its parity branches, iterates, and
  `oddSteps` on naturals.
- The landed L2 triple supplies the integer shortcut map `collatzTZ`,
  `oddStepsZ`, `cycleRhoZ`, `orbit_formula`,
  `cycle_equation_of_periodic`, and `min_odd_of_periodic`.  L2 is useful for
  correspondence and the cycle/minimum wrapper, though the L619 budget
  identity can be proved directly on naturals.
- L260's plain-namespace schedule vocabulary supplies `wordK`, `wordC`,
  `wordC_eq_sum`, and `RealizesWord`.  Since
  `rho_k = 3^f(1+B_k)-2^k`, this can shorten the integer-state bridge.  It
  does not by itself prove the even-step tail minimum.
- L92 contains a renormalized identity for the odd-block Syracuse map.  It is
  not the filed shortcut-prefix budget and would add conversion work rather
  than remove the tail-minimum obligation; it should not be the primary
  carrier.

### Missing

At the time this preflight was authored there was no `Collatz.L230`,
`Collatz.L370`, `Collatz.L371`, or `Collatz.L619` source/declaration in
`lean/` or claim row in `lean/Manifest.json`, so no imported theorem
carried the closing-price provenance, certified corner floor, or L371(i)
identity.  This still holds for L230/L370/L371.  It no longer holds for
L619: the stage-1/stage-2 lift landed `namespace Collatz.L619` with
`statement`/`claim` and an `L619` claim row, so the rerun commands below
now print L619 hits by design — read `../l619_core/` for that surface.
`l619_inventory.log` records the exact search and the resident declaration
sites; rerun its checks with:

```sh
rg -n '^\| L(2|230|370|371|619) \|' math/lemmas.md
rg -n 'Collatz\.L(230|370|371|619)' lean/Manifest.json lean/Collatz
```

This is an obstruction only to a dependency-by-import lift, not a wall to
L619: `Xstar` is a literal in the L619 statement, and L371(i)'s needed
identity follows immediately from the local definition of
`cornerThreshold`.  Re-proving those local facts produces no hidden axiom or
statement weakening.

## Hard certificate: exact corner floor

Avoid constructing `2^A` or `3^K` as normalized numerals.  With
`Delta = 2^A - 3^K > 0`, the floor assertion is equivalently the two
division-free inequalities

\[
t_0 2^A \le (t_0+1)3^K,
\qquad
(t_0+2)3^K < (t_0+1)2^A.
\]

A naive `norm_num` proof would try to materialize numbers with about
`10^20` digits and is not viable.  The existing L370 evidence already gives
the correct certificate design without forming either power:

1. bound `ln 2` and `ln 3` at 520 binary fractional bits using
   `ln 2 = 2 atanh(1/3)` and
   `ln 3 = ln 2 + 2 atanh(1/5)`;
2. bound `Lambda = A ln 2 - K ln 3 > 0` by finite rational atanh series with
   explicit geometric remainders;
3. bound `exp Lambda - 1` by five Taylor terms plus an explicit sixth-order
   remainder (here `0 < Lambda < 1/2`);
4. invert outward at 400 bits and show both endpoints have integer part
   `t0`.

The source algorithm is
`math/g0_cycles/L370_duty_atlas_descent/evidence/util/descent_kernel.py`,
functions `atanh_bounds`, `log_bounds`, and `t_sandwich`.  A Lean module
should prove the generic series/remainder lemmas and carry fixed dyadic
endpoint numerals as certificates; it must not call Python, trust committed
output, use `native_decide`, or introduce a custom axiom.  This is the
highest-risk proof obligation and should be attacked first.

The easier constant facts are independent: `D = Xstar-t0`, `t0 < 2^74`,
the parities of `K,A`, and `Delta mod 3 = 2`, `Delta mod 8 = 7` can be proved
with literal arithmetic plus modular-power lemmas.  The last two establish
that the threshold is not an integer once positivity is known.

## Prefix and tail proof shape

1. **Sign-site / telescope.**  Define
   `Y i = 2^i * (x_i+1) / 3^f_i` in `Rat`.  On an odd step the exact
   positive-lane identity `x_(i+1)+1 = 3*(x_i+1)/2` leaves `Y` unchanged;
   on an even step it adds `2^i/3^f_i`.  Induction gives
   `Y k = x+1+B_k`.  This is exactly where the `+1` enters; no twin-map
   transport is valid.
2. **Closure.**  At `k=A`, closure and `f_A=K` give
   `B_A=(x+1)(2^A-3^K)/3^K=(x+1)/cornerThreshold` by field algebra.
   This locally replaces the only L371(i) fact consumed by the proof page.
3. **Adjacent swap.**  Define the budget of a Boolean tail at starting
   `(k,f)`.  Prove the exact local comparison
   `even,odd -> odd,even`: the affected even contribution is multiplied by
   `2/3`, while the suffix starts at the same time and odd count.  Bubble
   all odd letters left using inversion count as the terminating measure.
   Evaluate the sorted tail geometrically to obtain
   `(2^A-2^(k+K-f))/3^K`.  Counts from the actual suffix supply all
   nonnegativity side conditions; never silently subtract naturals.
4. **Cap.**  Subtract the tail minimum from the closure budget.  Use the
   strict floor, `x <= Xstar`, and a rational version of
   `2^122*(2/3)^K < 2^-74 < 1/t0`.  Grouping the power in blocks of three
   proves the decay symbolically and avoids expanding `3^K`.
5. **Class transfer.**  Induct on `SamePrefix` to show equal `(f,b)` states;
   the `>` predicate then contradicts the cap for any closing member of the
   class.
6. **Minimum residue.**  For a positive periodic minimum, an even start has
   a smaller next element.  If odd `x > 1` and `x = 1 mod 4`, then
   `collatzT^[2] x = (3*x+1)/4 < x`.  Therefore a nontrivial minimum is
   `3 mod 4`.  This clause is general, not restricted to the corner period.

## Proposed module graph

```text
Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/
  Constants.lean              -- exact literals and elementary residues
  CornerFloorCertificate.lean -- certified analytic/dyadic floor
  PrefixState.lean            -- parity prefix, (f,b), SamePrefix
  BudgetIdentity.lean         -- Y telescope and closure identity
  TailSwap.lean               -- local EO/OE comparison and sorting measure
  TailMinimum.lean            -- exact R_min evaluation
  Cap.lean                    -- corner cap and class transfer
  Statement.lean              -- named parts, exact scope
  Proof.lean                  -- Collatz.L619.claim
  Fidelity.lean               -- whole-statement + boundary/fence probes
```

Expected manifest dependency is `L2` only if the proof actually invokes a
`Collatz.L2.*` declaration; a fully local Nat proof may legitimately have an
empty kernel dependency closure even though the corpus proof page records its
historical mathematical inputs.  Do not import whole L370/L371 prose
packages merely to force dependency names.

## Scope / NOT-claimed fence for Fidelity

The triple must not imply or package any of the following:

- exclusions outside `(cornerThreshold, Xstar]` or at another cell;
- a budget theorem for `k > 122`;
- the sieve's separate word-descent branch `2^k > 3^f`;
- the open L588 extension from horizon 25 to 122;
- a claim that an arbitrary integral parity word is realized by an orbit;
- a twin `3n-1` analogue;
- a verification tier.

The class result is stronger than a minimum-only result only in the precise
sense filed: it excludes **elements** of a closing orbit because its proof
uses closure, not minimality.  The mod-4 clause alone uses minimality.

## Executed computation and limits

A custody-checking wrapper ran a byte-identical scratch copy of L619's
evidence driver locally:

```sh
bash .fractal/main.collatz.kernel/tmp/attack/verify_l619_evidence.sh \
  --root "$PWD" \
  --out "$PWD/.fractal/main.collatz.kernel/tmp/attack/l619_evidence_rerun"
```

`l619_evidence_run2/VERDICT.txt`, `l619_evidence_run2/run.log`, and
`l619_evidence_run2/output/result.json` record 16/16 PASS, including 163,840
small-orbit identity checks and an exhaustive audit of 32,764 Boolean words /
458,748 prefixes through length 14.  Those outputs correspond to an earlier
source revision (historical SHA-256 prefix `e071f539…`), not the current driver.
At the HEAD this dossier prepares for audit, the corpus source
`math/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/main.py` has
SHA-256
`117b2f5ab60a33c3ef4a69f83ce77b06480df2dffbca61a33ab107fbbc283f24`;
its later exit-determining repair means the historical outputs do not certify
it.  Re-run the current claim evidence leg for current computational evidence.
This is **computational evidence only**: it does not certify the huge corner
floor in Lean and finite tail tests do not prove the all-length swap theorem.

## Price and sequencing recommendation

From the present kernel tree:

- exact corner-floor certificate: approximately **$120–180**;
- prefix state, telescope, tail minimum, cap, and class transfer:
  approximately **$100–150**;
- rigid statement/Fidelity, two independent full-depth verification passes,
  and landing gates: approximately **$70–120**.

Total expected campaign band: **$290–450**.  The wide band is almost entirely
the analytic certificate risk.  If a narrow kernel theorem carrying only the
corner-floor sandwich is landed first, the remaining L619 lift reprices to
roughly **$170–270**.  Lifting the full L370 atlas (and its large census
statement) or the full L230 dependency chain first is strictly worse for this
target and is not recommended.

For 70.7, split by the genuine AND boundary: one floor-certificate tranche
and one prefix/tail-algebra tranche, each with a fresh verifier, then integrate
the rigid triple.  The floor tranche is the kill test; if it cannot produce a
kernel-checkable dyadic/log certificate under the standard axiom trio, record
that exact obstruction before spending on statement polish.
