---
name: spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/periodic_gap_family_reach
desc: |
  The doubled-pair Mahler family's exact reach in the gap coordinate.
  For every BOUNDED gap sequence g the word W_{D,g} keeps all four
  standing hypotheses — aperiodic, H1 in the TENDING form, DIV*, and
  strictly sub-critical (delta -> +infinity on cofinal one-windows) —
  and the filed Mahler instrument applies to it EXACTLY when g is
  eventually periodic. This extends L696's digit-forcing conclusion from
  constant gaps to all eventually-periodic gap sequences and settles
  L699's "nonconstant gaps are not covered" scope note in exact form.
  Candidate proofs, author-recorded tier 0, own chain; THEOREM Y2 is
  conditional on L699 at its filed tier.
tags: []
sources: []
status: open
created: 2026-08-01T02:23:50Z
updated: 2026-08-01T02:23:50Z
---

# spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/periodic_gap_family_reach

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/periodic_gap_family_reach/evidence/_index|evidence/]]: Exact stdlib-only drivers for the periodic-gap family reach lead.
periodic_gap_hypotheses.py is THEOREM Y1's battery: 691 exit-determining
checks — the pd inventory against the predicted positional rule
D2^m <= 2 g_(2m+1), the closed clearance form Q = 4D2^m - 2(g_2m+g_2m+1)
at 8-11 even anchors per family, DIV*'s per-block minimum divergence,
both deficit parities rising and turning positive, and the run start as
the worst window, on constant-gap controls, alternating gaps (2,5) and
(7,1), periods (1,2,4) and (7,2,6,1,4), and bounded aperiodic
square-spike gaps; the geometric-gap mutation control rebuilds the word
with gaps of the runs' own order and names the failing predicate (L698
sub-criticality: delta -> -infinity). All-integer arithmetic —
floor(log2 X) is X.bit_length()-1 and every Lambda_t = 3^{O_t}+C_t is an
integer. independent_check.py is a shared-nothing exact-rational
verification: the block telescope against L601's raw nu computed by two
independent code paths on six (D,g) families including a non-periodic
control, the specialisation to L696's own H_g coefficient-for-coefficient
with the explicit P reproduced at a=b=g, grammar existence with exact P
and c for alternating gaps and general periods (residual stability at two
truncation depths certifying polynomiality), the square-spike escape at
twelve bases with its named failing predicate, a finite-mutation control
separating eventual from from-start periodicity, and a tower-word section
(live construction rebuilt; telescope exact at four truncations; the
block-start defect table with its r_i > R+1 threshold) supporting the
door page's collapse-frontier prose. 206 checks, 0 failures. Both drivers
state that their scope is finite exact-arithmetic support only; the
quantified statements rest on the lead page's proofs.

***

**Standing throughout: author-recorded tier 0, own chain, candidate proofs
awaiting adversarial audit. No verification tier is asserted or implied and
nothing here promotes any row.**

The family. For an integer `D ≥ 1` and a sequence of integers `g_i ≥ 1`,

    W_{D,g} = Π_{m≥0} 1^{D 2^m} 0^{g_2m} 1^{D 2^m} 0^{g_2m+1}.

Runs `d_i = D 2^{⌊i/2⌋}`; `S_i = Σ_{h≤i} d_h`, so `S_{2m} = D(3·2^m − 2)` and
`S_{2m+1} = D(4·2^m − 2)`; `G_i = Σ_{h<i} g_h`; run `i` starts at
`t_i = S_{i−1} + G_i`. Constant `g_i ≡ g` is L696's filed family.

## THEOREM Y1 — the standing hypotheses survive every bounded gap sequence

Let `ḡ = sup_i g_i < ∞`. Then `W_{D,g}` is aperiodic, satisfies positional
H1 in L577's eventually-always TENDING form, satisfies L601's DIV*, and is
strictly sub-critical: the bridge deficit `δ(t,d) = ⌊log₂Λ_t⌋ − t − d` of
L698's convention tends to `+∞` on every cofinal all-one window, so
`limsup(−δ) = −∞`.

*Proof.* **(a) Aperiodicity.** The runs are unbounded, and `g_i ≥ 1` gives
infinitely many zeros; an eventually periodic word with infinitely many
zeros has bounded runs.

**(b) H1.** By L577(A)–(B) pd is an anchor-only record and, restricted to
anchors, the pd predicate is positional: run `i` is pd iff `B_i ≥ B_j` for
every later run `j`, where `B_i = 3 d_i − 2 t_i`. Substituting the run and
start formulas,

    B_2m   = −D 2^m  + 4D − 2 G_2m,
    B_2m+1 = −3 D 2^m + 4D − 2 G_2m+1.

`B_2m` is strictly decreasing in `m`; `B_2m+1 − B_2m = −2D2^m − 2g_2m < 0`;
and `B_2m+2 − B_2m+1 = D 2^m − 2 g_2m+1`, which is positive for all large
`m` because `g` is bounded. Every later score of an even run is strictly
smaller, so **every even-index run is pd**; and since the maximum of the
scores after run `2m+1` is always `B_2m+2`, the odd run `2m+1` is pd iff
`D 2^m ≤ 2 g_2m+1` — only finitely many odd runs are. For the pd anchor
`r =` run `2m`, with exit `e = t_2m + d_2m = 3D2^m − 2D + G_2m`, L577(B)'s
closed clearance form `Q_r = max(0, max_{later anchors ρ}[B_ρ + 2e])`
evaluates, once `D 2^m > 2 g_2m+1` (all large `m`), to

    Q_r = B_2m+2 + 2e = 4 D 2^m − 2 (g_2m + g_2m+1) → ∞.

By L577(E) — H1 in the TENDING form holds **iff** `Q_r → ∞` along pd anchors
— H1 holds.

**(c) DIV\*.** By L601, `P_N(1+S_N) = Λ_N / 2^N` with
`Λ_N = 3^{O_N} + C_N ≥ 3^{O_N}`, so
`log₂(P_N(1+S_N)) ≥ O_N(log₂3 − 1) − Z_N` with `Z_N` the zero count. The runs
grow geometrically, so at most `O(log O_N)` runs are complete by time `N` and
`Z_N ≤ ḡ · O(log O_N)`; an `N` inside a gap freezes `O_N` while `Z_N` rises by
at most `ḡ`, a bounded dip. The linear term dominates, so `P_N(1+S_N) → ∞`.

**(d) Sub-criticality.** For an all-one window at offset `l` inside run `i` of
length `d ≤ d_i − l`, using `Λ_t ≥ 3^{O_t}` in L698's exact deficit,

    δ(t,d) ≥ (S_{i−1} + l)(log₂3 − 1) − G_i − d − 1,

and with `d` at its cap `d_i − l` the right side is increasing in `l`: **the
run start is the worst window in its run**. There,

    i = 2m:    δ ≥ D2^m (2 log₂3 − 3) − 2D(log₂3 − 1) − G_2m   − 1,
    i = 2m+1:  δ ≥ D2^m (3 log₂3 − 4) − 2D(log₂3 − 1) − G_2m+1 − 1,

with exact integer certificates `2 log₂3 − 3 = log₂(9/8) > 0` (`9 > 8`) and
`3 log₂3 − 4 = log₂(27/16) > 0` (`27 > 16`). Since `G_i ≤ i ḡ = O(log d_i)`,
both bounds tend to `+∞`. ∎

**Sharpness of the hypothesis, and a warning that must travel with the
statement.** Boundedness is load-bearing: for `g_i = 2^{⌊i/2⌋+2}`, the gaps
have the same order as the runs, `G_i` is no longer `o(D 2^{i/2})`, and the
deficit runs `−1, −4, −7, −10, −12, −18, …` monotonically down — L698's
sub-criticality predicate fails outright (the evidence driver's mutation
control, which names exactly that failing predicate). Separately, the binding
constant in (d) is only `log₂(9/8)`, which **is** L698's threshold
`3² > 2³` at multiplicity `k = 2`: the doubled pair carries the smallest
positive surplus in the family. Consequently sub-criticality here is
asymptotic and never uniform — the measured deficit dips through the first
dozen-plus runs before turning positive (run 13 at `g ≡ 1, D = 1`; run 17 at
gaps `(2,5), D = 1`). Any statement that reads `δ > 0` as an invariant of the
family is false.

## THEOREM Y2 — exact reach of the filed instrument in the gap coordinate

*(Conditional on L699 at its filed tier; the raw-presentation grammar
classification it needs is proved below.)*

Let `q = (2/3)^D` and let

    H_g(x) = Σ_{i≥0} A_i x^{S_i/D + 2},   A_i = (2^{g_i} − 1) 2^{G_i},

so that `−ν(W_{D,g}) − 1 = q^{−2} H_g(q)` by exact block telescoping of
L601's seed (at constant gaps this reproduces L696's displayed
`ν = −2^{−g} − (1−2^{−g}) H_g(q)/q²` exactly). Then:

1. `H_g` admits a finite integer Mahler grammar `H = P + c H(x^s)` of L699's
   stated form **iff** `g` is eventually periodic; at the quadratic base
   `s = 2` the exact dividing line is eventual period **two**, and for an
   eventual period `p` any `t` with `p | 2t` supplies `s = 2^t`.
2. Whenever it occurs, `H_g` is nonrational and `P` is nonzero with
   `P(0) = 0`, so L699's hypotheses are met and `H_g(q)` is irrational.
3. Therefore, for every **eventually periodic** `g`, `ν(W_{D,g})` is
   irrational in `Q_2`; by L601 its binary expansion does not terminate, so
   `β(N) → ∞` — digit forcing holds on `W_{D,g}`.

*Proof of (1)–(2).* The support of `H_g` is the disjoint union of the rays
`{3·2^m}` and `{2^{m+2}}` with all coefficients nonzero. Any solution of
`H = P + cH(x^s)` has `h_n = c h_{n/s}` for `s | n` and `h_n = 0` otherwise,
for every `n > deg P`; hence the nonzero tail support is closed under
multiplication by `s`. Closure forces `s ∈ {2^t, 3·2^t}`, and `3·2^t` would
put `9·2^k` in the support, which lies in neither ray — so `s = 2^t`. The
support map is then `E_i ↦ E_{i+2t}`, giving `A_{i+2t} = c A_i`; the Mersenne
factors `2^{g_i} − 1` are odd, so taking `v₂` yields
`Σ_{h=i}^{i+2t−1} g_h = v₂(c)`, and differencing at consecutive `i` gives
`g_{i+2t} = g_i` eventually. Conversely, for an eventual period `p` choose `t`
with `p | 2t`; then `A_{i+2t}/A_i = 2^{Σ g}` is one fixed power of two, and
`P = H_g − c H_g(x^{2^t})` has bounded degree, i.e. is a polynomial. At
`s = 2` with gaps `(a,b,a,b,…)` it is explicitly

    P(x) = (2^a − 1) x³ + 2^a (2^b − 1) x⁴,   c = 2^{a+b},

which at `a = b = g` reproduces L696's own equation. Nonrationality: the
support leaves arbitrarily long zero blocks before later nonzero
coefficients, which a fixed-order eventual recurrence cannot do without
killing the whole tail. `P(0) = 0` because the least exponent is `3`, and
`P ≠ 0` because `c H(x^{2^t})` cannot supply the least nonzero exponent `3`
of `H` (`3/2^t` is not an integer).

*(3)* is Y1 plus L699's instrument-reach corollary plus the displayed
telescope: `q^{−2}` is a nonzero rational, so `ν` is irrational with
`H_g(q)`, and L601 converts non-termination of the binary expansion into
`β(N) → ∞`. ∎

**Sign-site trace (L699's application fence).** The odd-branch `+1` enters
as the leading `1` of `−ν = 1 + Σ_i A_i q^{S_i/D}` — the telescope's base
term `B_0 = 1` — and lands in the inhomogeneous polynomial `P` through the
prefix coefficients `A_0, A_1`. Deleting that `+1` rebuilds the zero carry
(`C_N ≡ 0`), so the whole series and `P` rebuild to zero, the only formal
solution of `H = cH(x^s)` is `H = 0`, and L699's nonrationality and
nonzero-remainder predicates fail — exactly the rebuild L699's fence
demands of an application.

**Corollary (reach, exactly located).** On the doubled-pair family with
bounded gaps, the standing hypotheses always hold and the filed instrument
applies exactly when the gap sequence is eventually periodic — a predicate
that reads the schedule and computes no lift packet. Bounded-but-aperiodic
gap sequences satisfy every hypothesis and still escape the grammar.

**Scope fence.** This is an *instrument-reach* characterisation, not the
door's exact obstruction: an escaping gap sequence says nothing about whether
its `ν` is rational — whether bounded-aperiodic gap words have irrational
`ν` is open. The theorems above say nothing about the tower word `w*` (the
evidence directory's final section records the companion block-start defect
computation consumed by the door page's collapse-frontier prose); no
universal sub-critical statement is proved; and no novelty or priority is
asserted. Consumed rows: L577 (tier 1), L601 (tier 0), L698 (tier 0), L699
(tier 0); L699's own row directs the independent audit to prioritise its
general-`L` Padé existence/nonvanishing step, and Y2 inherits that risk in
full.

## Evidence

`evidence/periodic_gap_hypotheses.py` — THEOREM Y1's battery, exact
all-integer arithmetic (`⌊log₂X⌋ = X.bit_length()−1`; every
`Λ_t = 3^{O_t}+C_t` an integer): the pd inventory against the predicted rule
`D2^m ≤ 2g_{2m+1}`, the closed clearance form at 8–11 even anchors per
family, DIV*'s per-block minimum divergence, both deficit parities rising
and turning positive, the run start as worst window, on constant-gap
controls, alternating gaps `(2,5)`/`(7,1)`, periods `(1,2,4)`/`(7,2,6,1,4)`,
and bounded aperiodic square-spike gaps — plus the geometric-gap mutation
control that breaks sub-criticality and names the failing predicate.
691 checks, 0 failures.

`evidence/independent_check.py` — shared-nothing exact-rational
verification: the block telescope against L601's raw `ν` on six `(D,g)`
families including a non-periodic control, the specialisation to L696's own
`H_g` (coefficient-for-coefficient, and formula-`P` reproduction at
`a = b = g`), grammar existence with exact `P` and `c` for alternating gaps
and general periods, the square-spike escape at twelve bases, a
finite-mutation control, and the tower-word section supporting the door
page's collapse-frontier prose. 206 checks, 0 failures.

Run either driver with the report path as its argument:

    python evidence/periodic_gap_hypotheses.py evidence/periodic_gap_hypotheses.out.txt
    python evidence/independent_check.py evidence/independent_check.out.txt

Both are stdlib-only (integers and `fractions.Fraction`; no floats enter any
assertion). Committed outputs carry zero evidentiary weight; re-run to
verify.
