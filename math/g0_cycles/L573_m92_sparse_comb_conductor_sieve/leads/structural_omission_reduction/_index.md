---
name: g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction
desc: |
  Lead (fence-grade): the structural omission lemma the walled
  fixed-conductor lead posed as its reopening condition 1 is closed
  in both frames. Word frame: refuted by witness -- a 2^28-word
  family passing every certified word-grade predicate surjects onto
  Z/p with exactly 16 demanded-residue completions. Point frame: on
  candidate-realizable corner-window orbits the demand p | b_A is
  EQUIVALENT to exact closure (defect congruence S == 3^K nu mod p,
  floor nu >= -1, L240(3)'s |nu| <= 1), so the posed lemma is the
  corner kill itself, not a weaker integrality layer. The conductor
  sits 28.31 bits below the door bar's depth-20 population; the
  missing bits are the 2nd/3rd p-adic digits of closure -- pair
  conditions, not class predicates. No further prime divisor of
  Delta below 1e11 (sieve extended 500x).
tags: []
sources: []
status: open
created: 2026-07-30T15:16:56Z
updated: 2026-07-30T15:28:03Z
---

# g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/_index|..]]

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/_index|evidence/]]: One aggregated entry point (main.py) running five legs -- the
defect-frame algebra and twin controls (14), the candidate-legal
2^28-word family construction with every word-grade certificate
(22), its no-import normalized-q verifier (16), the planted-control
mutation audit (6), and the demand-exactness / margin-deficit /
sieve-control checks (20) -- plus the extended conductor sieve
(C source, in-run controls, recorded logs). All python legs are
stdlib-only exact integers; printed verdict lines decide, never
exit codes alone.

***

**Standing: everything below is tier 0.** No tier is asserted for any statement
authored here. Consumed at their ledger tiers: L1/L2/L375 (tier 2);
L371/L369/L229/L230/L370/L372/L45/L5/L118/L167 and **L240** (tier 1);
L573/L574/L575/L618/L619 (proved|0, this chain's own tier-0 ground) and
L221 (proved|0). The corner window
rides its stated stack verbatim — conditional on C2 (verified floor
X0 = 2^71 - 1, computational provenance), C7 (the SdW printed ceiling band),
C8 (the 21'-certified ladder stall K >= q' — L119) and Theorem 21' (L183); no
input from SdW Lemma 7 — and every statement below inherits it.

## What this lead would deliver, and what it does instead

The walled `fixed_conductor_class_demands` lead names, as its reopening
condition 1, a claim-sized first target: a STRUCTURAL OMISSION lemma — a proof,
not an enumeration, that the candidate-realizable reach of some shallow all-odd
class misses the demanded residue. **That lemma is not proved here, and this
lead's content is why it should not be attempted in the posed form.** Two
independent walls close it, one in each of the two frames the phrase
"candidate-realizable" can carry:

- **the word frame is refuted by witness** (§3, computational evidence): the
  conjunction of every certified word-grade predicate does NOT omit the demanded
  residue — an explicit `2^28`-word family satisfying all of them surjects onto
  `Z/p`;
- **the point frame is an equivalent formulation of the kill, not a reduction**
  (§2, candidate): on actual corner-window realizers the demand `p | b_A` is
  *equivalent* to exact closure. Nothing weaker than the m = 92 corner kill can
  prove it, because it IS the corner kill.

## 1. Frame and constants

The shortcut map `T(x) = x/2` (x even), `(3x+1)/2` (x odd). Corner cell
`K = 205632218873398596256`, `A = 325919355854421968365`,
`Delta = 2^A - 3^K > 0`, `T = 3^K/Delta`, `t_0 = floor(T) =
11235001691093021257301` (L370(3)/L619), `X* = 17233559145553948757361`
(L230), `D = X* - t_0 = 5998557454460927500060`,
`X_0* = 1/(3 Lambda) - 1` with certified integer part
`3745000563697673752432` (L229/L240), `W* = (X_0*, X*]`, and
`p = 17218217` the corner determinant prime, `v_p(Delta) = 1` (L573 and the
walled lead). `Delta` itself is never formed: it has about `3.3e20` bits, and
`p | Delta` is decided by the two modexps `2^A = 3^K = 5853653 (mod p)`.

For a length-A parity word `eps` with exactly K ones and
`f_i = #{j < i : eps_j = 1}`, the two carry sums are
`S = sum_{eps_i=1} 2^i 3^{K-1-f_i}` and `b_A = sum_{eps_i=0} 2^i 3^{K-f_i}`.
For an integer `x` whose first A shortcut parities are `eps`, put
`x_A = T^A(x)` and the **defect** `nu = x_A - x`.

## 2. The demand is exactly closure (candidate)

### 2.1 The defect reduction (candidate)

`S = Delta x + 2^A nu` and `b_A = S + Delta = Delta(x+1) + 2^A nu`
identically, with no closure hypothesis, so for every prime `p | Delta`

    S = 3^K nu   (mod p),

and since `p` is coprime to 3, **the fixed-conductor demand is a congruence on
the defect**: `p | b_A <=> p | S <=> p | nu`. In the corner window
`nu >= -1`, from `b_A > 0` (the cell has `A > K`, hence at least one even step)
and the exact integer inequality `X* + 1 < 2 t_0`; so
`p | b_A <=> nu in {0} u p Z_{>0}`.

The `+1` is load-bearing at exactly one place — the window ratio
`(X*+1)/t_0 = 1.5339... < 2` is what buys the floor `nu >= -1`, and both the
`b_A` telescope and that ratio are written in `x+1`. The cleanest proof of the
telescope is in the `+1` coordinate: with `u = x+1`, an even step gives
`2u_{i+1} = u_i + 1` and an odd step `2u_{i+1} = 3u_i` — the two branches swap
roles, so the same induction that produces `S` in the `x` coordinate produces
`b_A` in the `u` coordinate, giving `b_A = 2^A(x_A+1) - 3^K(x+1)` and hence
`b_A - S = Delta`. The floor also needs `T > t_0` STRICTLY, which is proved on
the L619 row (`gcd(Delta,3) = 1` since A is odd, and `Delta > 1` since
`Delta = 7 mod 8`, so `Delta` does not divide `3^K`).

Twin control, with teeth: at `(K,A) = (7,11)`, `2^11 - 3^7 = -139` and the
genuine `3n-1` cycle through `x = -17` has word `11110111000` and
`S = 2363 = 17 * 139`, so the demand is ATTAINED at `nu = 0` — a necessary
condition must pass a real cycle, and this one does.

### 2.2 N1 — the exactness theorem (candidate)

**Theorem.** Under the corner window stack, let `x` be an odd integer in `W*`
whose first A shortcut steps contain exactly K odd steps, let `V = w(x)` be its
length-A parity word, and assume `V` has 92 cyclic one-runs and its rational
fixed point `x_+(V) = S(V)/Delta` also lies in `W*`. Then

    p | b_A(V)   <=>   T^A(x) = x,

and in that case `x = x_+(V)` is an exact corner cycle element.

*Proof.* (<=) Closure gives L619's identity `b_A = (x+1) Delta`, and
`p | Delta`. (=>) By §2.1, `p | b_A` iff `p | nu`. The hypotheses are exactly
those of **L240(3)** (tier 1, `g2_divergence/cyc/L240_one_bit_window_form`,
part (3), the near-return trichotomy at this same corner cell): `x` in `W*`,
`V` in `V*`, and agreement at least `p'` — which holds trivially, since `x`
realizes its own word for A letters. L240(3) therefore gives `|nu| <= 1`. As
`p = 17218217 > 1`, the only multiple of `p` in `{-1,0,1}` is `0`, so
`nu = 0`; then `S = Delta x`, so `x = S/Delta = x_+(V)`. QED

The two numeric inputs are checked as exact integer comparisons in
`evidence/exactness_and_margin.py` (aggregated by `evidence/main.py`): `X* + 1 < 2 t_0` (the floor) and
`X* - X_0* < 2(t_0+1)` (L240's corner width form, reproduced inside its
printed truncation bracket, `1.200583 <= 1.2005836 < 1.200584`; the direction is
right-facing because `1/(T+1) < 1/(t_0+1)` from `T > t_0`).

**Corollary N1a — equivalent formulation, not a reduction.** On this frame the
structural omission statement "no candidate-realizable word attains the demanded
residue" is logically *equivalent* to "the corner cell carries no cycle". Its
target is therefore not more tractable than the original problem; it is the
original problem at this cell, and it must be reported as an equivalent
formulation rather than a reduction.

**Corollary N1b — the p-overshoot branch is closed, at tier 1.** §2.1 leaves two
branches, `nu = 0` (closure) and `nu in p Z_{>0}` (a positive `p`-overshoot
pseudo-return). The second is vacuous on this frame: `|nu| <= 1 < p`. So the
only surviving obligation is `nu = 0`, the kill.

**What N1 adds, scoped honestly.** The collapse conclusion is not new: it is
reachable from the narrow-window sharpening of §2.3 alone, which is elementary.
N1's contribution is standing and reach — the conclusion rides **published
tier-1 ground** (L240(3)) plus §2.1, instead of a tier-0 lemma authored
alongside it, and L240's `W*` strictly contains `(T, X*]`, so words whose fixed
point lies in `(X_0*, T]` are covered too. The ladder label in N1a is the other
addition: "equivalent formulation" rather than "reduction" is a grading that
must be stated, not left to prose.

**Corollary N1c — the walling brick, upgraded from economics to structure.** The
walled lead prices every ENUMERATIVE fixed-conductor certificate out by counting
dominance — a cost verdict, and itself candidate-grade lead content, never a
theorem. N1 adds a structural ceiling: once intersected with
candidate-realizability, the demand is *equivalent* to closure, so no
fixed-conductor instrument at any depth, with any completion accounting, can be
strictly weaker than the kill. The route's entire residual power is word-level
counting, which is exactly what the lead's brick prices out. The lead's reading
— "the x-freeness is a soundness PASS for the instrument and a power ceiling for
the route" — is now a theorem on the point side, not only a price.

### 2.3 The narrow-window sharpening (candidate; a by-product worth its own row)

L240's threshold at the corner is `p' + 1` ("one letter past one full period");
L221/L239's is `p' + 7`. Replacing L240's window floor `X_0* ~ 3.745e21` by the
L371/L370/L619 corner floor `T ~ 1.1235e22` moves the width factor from
`(X* - X_0*)/(t_0+1) = 1.2005836` — which crosses 1, leaving L240's `j = +-1`
branch open — to `D/(t_0+1) = 0.533917 < 1`, so `nu = 0` is forced at `t = 0`:

**Statement (zero-slack corner threshold).** If an odd integer `x` in `(T, X*]`
realizes for exactly one period a cell word whose rational fixed point also
lies in `(T, X*]`, then `T^A(x) = x`. Equivalently, L240(2)'s localization holds
at threshold `p'` rather than `p' + 1`, because a cycle's own word automatically
has its fixed point in `(T, X*]` (the fixed point IS the cycle element), so the
restricted admissible class loses no cycle.

Both inequalities are exact integer comparisons. The floor `T` is licensed by
L371(iii)/(iv) (tier 1): no cycle element lies in `[F, T + H*]` at the corner.
**Novelty, honestly graded:** the mechanism is L221's rigidity (proved|0) and
the arithmetic is L240's (tier 1); the increment is only the floor substitution,
and it is elementary. It is recorded because the `p' + 0` threshold is not on
L240's page, its one (dormant) door, or `math/g2_divergence/cyc/_index.md` —
the recorded state of the art is `p' + 7` improved to `p' + 1`.

## 3. The word frame is refuted by witness (computational evidence)

Let `P` be the conjunction of the certified word-grade predicates: corner weight
and boundary shape with word-rung 92; shallow all-odd ancestry at the door-bar
depth; the L575(ii) strip; L574's filed patterns avoided; every L575(iii)
deviation-gap inequality; strict min-rotation; rational fixed point in
`(T + 2^58, X*)`; and all L619 prefix budgets for `2 <= k <= 122`.

**Result.** `P(w) => S(w) != 0 (mod p)` is FALSE. An explicit `2^28`-word
family satisfies `P` throughout, its residues surject onto `Z/p`
(`17218217/17218217` classes attained), and exactly 16 members attain the
demanded residue; one witness is mask `0x5280d7`, shifting blocks
`20,21,22,24,26,27,35,37,40,42`.

The family: 91 nonfinal deviation levels `s_1 = 30`,
`s_{m+1} = floor(84 s_m/53) + 70 - m`, with `a_30 = 5`, `a_{s_m} = 2` for
`2 <= m <= 91`, `a_K = L - 93 = 120287136981023372016`, all other letters 1,
and the `2^28` shifts `s_m -> s_m + eta_{m-20}` for `20 <= m <= 47`. Its carry
has the closed form

    S/3^K = 1 + (2^4-1) q^30 + sum_{m=2}^{91} 2^{m+2} q^{s_m+eta_m} - 2^94 q^K,
    q = 2/3,

which is derived, not fitted: with `i_j = sum_{l<j} a_l` the sec-1 definition
gives `S = sum_j 2^{i_j} 3^{K-j}`, hence
`S/3^K = (1/2) sum_j q^j 2^{E_{j-1}}` in the accumulated letter excess `E`;
summing the constant-`E` runs and telescoping yields the displayed form, with
`(3/2)q = 1` for the head, `(3/2) q^{s_m+1} = q^{s_m}` for each seam, and
`J = 94 = 4 + 90` for the tail. Shifting block `m` therefore contributes
`w_m = 3^K 2^{m+2} q^{s_m}(q-1) (mod p)`.

Filter certificates are verified in the scaled forms they actually ride, so no
astronomical exponent is ever formed: `2^84 < 3^53` and `2^73 < X*` reduce every
L575 gap inequality to `53(s_{m+1}+1+m) < 84 s_m + 53*73` (least margin 106,
checked at the *shifted maximum*, hence for all `2^28` vectors), and
`3^53 > 2^84` reduces strict min-rotation to `31 s_m - 53 d > 0` with
`d = m+3` (least margin 718). Door-bar ancestry is exact:
`floor((X*+1)/2^20) - floor((t_0+1)/2^20) = 5720670179806640 > 5e15`, which is
the count of window integers `= -1 (mod 2^20)`, i.e. the depth-20 all-odd class.
`(s_1, s_2) = (30, 116)` sits inside the PROVED strip (`s_1 <= 72`,
`s_2 <= 186`) and also inside the deep-sweep strip `43/141` — the latter
consumed ONLY at the computational-evidence provenance of the deep all-odd
sweep, and stated as such wherever used.

**Convention seam, stated rather than assumed.** §3 certifies word-rung 92 in
L370/L573's sense (cyclic maximal blocks of letters `>= 2`), while N1 carries
L240's hypothesis of 92 cyclic ONE-runs in the parity word. These are distinct
definitions and are not equated in general — L370 fences the word-census and
m-cycle layers as distinct throughout. They do coincide on this family: its
letters `>= 2` are mutually isolated (least separation 86) and number
`1 + 90 + 1 = 92`, and each letter `>= 2` terminates exactly one maximal
1-run, so the parity word has exactly 92 cyclic one-runs as well. For the kill
direction N1 needs no bridge: L240(2)'s own localization already places a corner
cycle's word in `V*`.

**Scope, exactly.** The witness is NOT claimed to satisfy `Delta | S`, to have
an integer fixed point, or to be realized for A steps by a window integer;
`v_p(Delta) = 1`, so `p | S` supplies no lift toward full `Delta`-integrality.
And by N1 the witness's status is sharply framed: any in-window integer
realizing one of those 16 words for one full period *would be* an exact corner
cycle — which is why refuting the word-frame implication does not weaken the
kill, and why no word-grade predicate can be expected to separate the residue.

**Lawfulness.** This enumeration refutes a proposed omission implication; it is
not offered as an enumerative fixed-conductor certificate and does not reopen
the walled route.

## 4. N2 — the counting-margin deficit (exact arithmetic, tier 0)

A depth-`k` shared-prefix class holds at most `D/2^k + 1` corner-window
integers, and each realizes at most one length-A completion, so the
window-population bound is the only certified bound on a class's
candidate-realizable completion count. A residue-counting kill against a
conductor `d` needs that bound below `d`. At the `corner_window` door bar's
depth (`h <= 20`, population `> 5e15` — the bar's quantity is population, never
depth) the exact count is

    pop(20) = 5720670179806640,    pop(20)/p = 332245213,

so `p * 2^28 < pop(20) < p * 2^29`: **the fixed conductor `p` is 28.31 bits too
small to give any counting margin at the bar's depth.** Equivalently, on
equidistribution the demanded residue is expected among the depth-20 realizable
completions about `3.3e8` times — which is the quantitative form of why the
posed omission lemma should not be expected to hold in the word frame, and §3
exhibits it holding false there.

**Corollary N2a.** Any counting-shaped omission argument at the bar's depth must
either (i) enlarge the conductor by a factor above `332245213` — the walled
lead's reopening condition 2 — or (ii) replace the window-population bound by a
bound on *cell-consistent* realizable completions (exactly K odd steps among A).
Residue information cannot supply (ii): a bound below 1 there is the kill, and
L118 (tier 1) is the reason prefix predicates cannot see the tail that decides
cell-consistency. **[Prose judgment on the "any argument" scope: the arithmetic
is exact, the methodological quantifier is a judgment, not a theorem.]**

**Corollary N2b.** Reopening condition 2 needs exactly ONE more prime factor of
`Delta`, with no size condition: every prime not already excluded by the
conductor sieve exceeds `332245213` by construction, hence closes the depth-20
margin by itself.

**N2c — where the missing bits live, and why they are not reachable.** The
28.31-bit deficit has an exact `p`-power accounting. Since `v_p(Delta) = 1`,
write `Delta = p Delta'` with `Delta' mod p = 9735595` invertible
(`Delta mod p^2 = 167629587334115`). Closure `b_A = Delta(x+1)` read modulo
`p^k` gives: the word-level congruence `p | b_A` (this is the demand), and then
`x + 1` pinned modulo `p^{k-1}`. So the expected depth-20 survivor counts are
`pop(20)/p = 3.32e8` at `k = 1`, `pop(20)/p^2 = 19.3` at `k = 2`, and
`pop(20)/p^3 = 1.1e-6` at `k = 3`. The missing 28.31 bits are therefore *exactly*
the second and third `p`-adic digits of the integrality condition —
`24.04 + 4.27`. **Neither is reachable, and the reason is not residue-theoretic:**
the `k >= 2` conditions pin `x` against its own word, so they are pair
conditions rather than word (class) predicates — the walled lead already fences
this, "a demand mod p^2 reintroduces x mod p, it stops being a class predicate"
— and evaluating them for an individual candidate requires `b_A`, i.e. the whole
length-`A` word, `A = 325919355854421968365` shortcut steps. No candidate's full
word is computable; the sieve's handles stop at prefix depth `k <= 122`, and
L118 (tier 1) is the theorem that prefix data cannot see the tail. This is the
structural reason the fixed-conductor route had to be posed as a *reach* theorem
over completions in the first place, and the reason the counting cannot be
evaded by evaluating more of the word. **[Accounting, not an instrument: the
survivor counts are equidistribution heuristics — expectations, never bounds —
and are labelled as such.]**

## 5. N3 — the conductor sieve, extended (computational evidence)

The walled lead records `p` as the only prime factor of `Delta` below `2e8` and
states explicitly that "the statement is 'no prime below the limit', never 'no
other prime' — the limit is a cheap, unbounded parameter". Extended here by
`500x`, in `[1e9, 1e11]` (with `[2e8, 1e9]` also swept), by segmented sieve plus
two modexps per prime, `__int128` modular multiplication, in nine parallel
workers.

    RESULT: no prime divisor of Delta in [2e8, 1e11].
    Primes tested: 4,106,975,876.  Divisors found: 0.

so **`p = 17218217` is the only prime factor of `Delta` below `1e11`** — the
recorded limit moves from `2e8` by a factor of 500. As on the walled lead, the
statement is "no prime below the limit", never "no other prime".

**Completeness of the enumeration** (the exhaustive-search duty): the ten runs
tested `4,106,975,876` primes, and
`pi(1e11) - pi(2e8) = 4118054813 - 11078937 = 4106975876` — an exact match, so
no segment was skipped and no prime in range was missed. [The two
prime-counting values are cited published constants, not recomputed here; they
are an external check on the enumeration, not part of any claim.]

Controls (both required, both pass on every invocation): the known divisor
`p = 17218217` IS reported when the scanned range covers it (`HIT prime divisor
of Delta: 17218217`), and the planted neighbour `17218219` is not. This is also
a third independent re-derivation of `p | Delta`. Source
`evidence/conductor_sieve/conductor_sieve_ext.c`; recorded run (zero
evidentiary weight; re-run to regenerate):
`evidence/conductor_sieve/worker_*.log` (nine ranges, about 16 minutes wall
clock on nine parallel workers) and the enumeration count
`evidence/conductor_sieve/completeness.txt`.

By N2b this is a two-sided fact: it removes `[2e8, 1e11]` from reopening
condition 2's search, and it confirms that any prime the search does eventually
find is automatically large enough to close the depth-20 margin.

## 6. Kill tests (what would refute this lead)

1. **N1 falls** if L240(3) does not apply as read — check the map convention
   (L240 speaks the shortcut map C = T), the `V*` membership conditions (92
   cyclic one-runs plus in-`W*` fixed point), and the drift sign convention
   (`j = n - T^A(n) = -nu`; only `j = 0` vs `j != 0` carries content).
2. **N1a/N1b fall** if some candidate frame is intended in which the word's
   fixed point may lie outside `W*`. Then `|nu| <= 1` is unavailable and the
   overshoot branch reopens — L221's own toy cell `(A,k) = (65,41)` is the
   recorded witness that the in-window hypothesis is load-bearing.
3. **§3 falls** if any filter certificate is misstated; the scaled reductions
   (`2^84 < 3^53`, `2^73 < X*`) are the load-bearing inequalities, and the gap
   check must be run at the shifted maximum to cover all `2^28` vectors.
4. **N2 falls** if the door bar's quantity is depth rather than population, or
   if a bound on cell-consistent realizable completions is exhibited that is not
   the kill.
5. **N3 falls** on any recorded HIT in the worker logs, or if either sieve
   control fails.

## 7. Sign story

The `+1` enters through the `(x+1)`-carry telescope (L619's mechanism, seeded by
`v_2(x+1) = s_1`, L45's drop identity in L575's word form) and is priced at
exactly one place: the window ratio `(X*+1)/t_0 = 1.5339... < 2` is what forces
the defect floor `nu >= -1`. An instrument that lost the `+1` would lose that
floor, and with it §2.1's elimination of the negative multiples of `p`.
Covariance: the demand reads `d | c b_A` and evaporates at the transport target
`c* = Delta`, where every word gains an integer fixed point — already recorded on
the walled lead; this lead inherits that pass.

## 8. What remains, and where it is not

`g1`'s residue half is closed as a separable sub-problem: §2 shows the
fixed-conductor demand carries no point-frame content beyond closure, and §3
shows the word frame does not omit the residue under any certified predicate.
The surviving shapes are the walled lead's reopening conditions 2 (a larger
conductor — one more prime, per N2b, none below `1e11` per N3) and 3 (anything
modulo `Delta` itself, the full integrality condition, which is `g1`'s real
target). The composition finding for the front's map — that the residue half is
not separable — is radioed up, not filed into the map from here.
