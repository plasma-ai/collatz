---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/receiver_dichotomy
title: The recorded Hecke receiver is degenerate under every convention
desc: |
  Candidate obstruction theorems: the recorded receiver collapses when 3 is in S, erases the unipotent coordinate for every S containing 2, and in the one reading with content escapes to the cusp with the orbit's own integrality vector as certificate — total escape of mass.
tags: []
sources: []
created: 2026-07-31T08:20:00Z
updated: 2026-10-07T21:29:15Z
---

# The recorded Hecke receiver is degenerate under every convention

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/_index|..]]

***

**Ladder label:** Candidate proof (tier 0, author-recorded). The
independent verifier's report of 2026-08-01 found Theorems A–C,
Corollary D, the pointwise thick phase, and the `Z[1/2]`-module
consequences refutation-failed, and the frozen package around them
refuted-as-stated; `evidence/verify/README.md` records the verdicts.
This text inherits neither verdict, and no tier move is asserted.
L683's tier beside its id was corrected to the ledger's `0` on
2026-10-07.

**Scope.** The lead's recorded design offers two place sets
(`S = {∞,2,3}`, and `S = {∞,2}` with the 3-part acting as a Hecke
correspondence) and two coset conventions (a *left* quotient `Γ\G` for
the point-path; a *right*-coset object — the moving lattice
`g_k·R_S²` — namely `g_k·Z[1/6]²` for `S_3` and
`g_k·Z[1/2]²` for `S_2`): four conventions in
all. This note settles all four; the mechanism it isolates narrows the
reopening condition on the lead face.

## Setup

`S` a finite set of places of `Q` with `{∞,2} ⊆ S`; `R_S = Z[1/p : p ∈ S, p<∞]`;
`G_S = ∏_{v∈S} PGL_2(Q_v)`; `Γ_S = Δ PGL_2(R_S)` diagonally embedded.
`T(x) = x/2` (even), `(3x+1)/2` (odd); `x_k = T^k(n)`, `w_k = x_k mod 2`,
`a_k = #{j<k : w_j=1}`; `ρ_0=0`, `ρ_{k+1} = 3ρ_k+2^k` (odd) / `ρ_k` (even), so
that `2^k x_k = 3^{a_k} n + ρ_k` (L146 P3 / L31(i), cited) and

    g_k = [[3^{a_k}/2^k, ρ_k/2^k], [0, 1]].

**S-heights.** For `q ∈ Q^×`, `H_S(q) = ∏_{v∈S}|q|_v`; for `0 ≠ v ∈ Q²`,
`H_S(v) = ∏_{v∈S} max(|v_1|_v, |v_2|_v)`.

*Lemma 0.* For `0 ≠ q ∈ R_S`, `H_S(q) ≥ 1`, with equality iff `q ∈ R_S^×`;
and `H_S(v) ≥ 1` for `0 ≠ v ∈ R_S²`, attained at `(1,0)`.
*Proof.* `∏_{all v}|q|_v = 1` and `|q|_p ≤ 1` for `p ∉ S`, so
`∏_{v∈S}|q|_v = (∏_{p∉S}|q|_p)^{-1} ≥ 1`. For a vector, take a nonzero
coordinate. ∎

**The two cusp functions.** For `g ∈ GL_2(Q)`,

    m_S^L(g) = min{ H_S(v g) : 0 ≠ v ∈ R_S^{1×2} } / H_S(det g)^{1/2}
    m_S^R(g) = min{ H_S(g v) : 0 ≠ v ∈ R_S^{2×1} } / H_S(det g)^{1/2}

`m_S^L` is a function of the **left** coset `Γ_S Δ(g)` and `m_S^R` of the
**right** coset `Δ(g) Γ_S`; both are invariant under projective scaling.
*Proof.* Replacing `g` by `γg` (resp. `gγ`) with `γ ∈ GL_2(R_S)` permutes the
vector set and multiplies `H_S(det)` by `H_S(det γ) = 1` (Lemma 0, `det γ`
a unit). Scaling `g` by `λ` multiplies numerator and denominator both by
`H_S(λ)`. ∎ Both equal `1` at the identity coset.

*Interface, cited not re-derived:* on `Γ_S\G_S` (resp. `G_S/Γ_S`) the function
`m_S` is proper — it is bounded away from `0` on compact sets and tends to `0`
exactly along the cusp. This is the S-arithmetic Mahler compactness criterion.
Every **quantitative** statement below is unconditional; only the words "the
path escapes every compact set" use this interface.

## Theorem A (unipotent erasure) — the +1's coordinate cannot survive a left quotient

For every `S ⊇ {∞,2}` and every `k`,

    Γ_S Δ(g_k) = Γ_S Δ(diag(3^{a_k}/2^k, 1)) = Γ_S Δ(diag(3^{a_k}, 1)).

*Proof.* `g_k = u_k · diag(3^{a_k}/2^k, 1)` with `u_k = [[1, ρ_k/2^k],[0,1]]`.
Since `ρ_k ∈ Z` and `2 ∈ S`, `ρ_k/2^k ∈ Z[1/2] ⊆ R_S`; `det u_k = 1` and
`u_k^{-1} = [[1, -ρ_k/2^k],[0,1]]` has `R_S` entries. So `u_k ∈ GL_2(R_S)`,
`Δ(u_k) ∈ Γ_S`, and `Γ_SΔ(u_k) = Γ_S`. The second equality removes the
`2`-power by `diag(2^k,1) ∈ GL_2(R_S)`. ∎

**Consequence.** The left path is a *deterministic function of the odd-step
count `a_k` alone*: `ρ_k` — the coordinate the recorded design named as the
`+1`'s own surviving channel — is erased for **every** admissible place set,
not only for `S = {∞,2,3}`. And `2 ∈ S` is forced by the receiver's own
design (the shortcut's halving and the design's finite-place integrality
claim both live at `2`). Thus `a_k=a_j` is sufficient for equality of the
left cosets. It is necessary only when `3∉S`: if `3∈S`, Theorem B(i) below
shows that every left coset is the identity. For the exact seed `n=3`, the
times `k=0,1` already witness the failure of the unrestricted converse:
`a_0=0`, `a_1=1`, while `g_0=I` and
`g_1=[[3/2,1/2],[0,1]]` both lie in `GL_2(Z[1/6])` and hence determine the
same left coset.

## Theorem B (the four conventions)

Let `S_3 = {∞,2,3}` (`R = Z[1/6]`) and `S_2 = {∞,2}` (`R = Z[1/2]`).

**(i) `3 ∈ S`, either side.** Every entry of `g_k` and of
`g_k^{-1} = [[2^k/3^{a_k}, -ρ_k/3^{a_k}],[0,1]]` lies in `Z[1/6]` and
`det g_k = 3^{a_k}/2^k` is a unit, so `g_k ∈ GL_2(Z[1/6])`; both cosets are
the identity coset and `m_{S_3}^L = m_{S_3}^R ≡ 1`. Also
`H_{S_3}(det g_k) = 1`: the determinant is an `S_3`-unit. *The path is
constant.*

**(ii) `3 ∉ S`, left.** By Theorem A the path is `Γ_{S_2}Δ(diag(3^{a_k},1))`,
and

    min{H_{S_2}(v·diag(3^{a_k},1))} = 1  (attained at v = (0,1); ≥1 by Lemma 0),
    H_{S_2}(det g_k) = |3^{a_k}/2^k|_∞ · |3^{a_k}/2^k|_2 = 3^{a_k},

so **`m_{S_2}^L(g_k) = 3^{-a_k/2}` exactly.** *The path is nonconstant but
carries only `a_k`, and it leaves every thick part at exponential rate.*

**(iii) `3 ∉ S`, right (the lattice reading — the only one with content).**
`L_k := g_k R_{S_2}^2 = {(x,y) ∈ Z[1/2]² : 2^k x − ρ_k y ∈ 3^{a_k}Z[1/2]}`.
`H_{S_2}` is invariant under scaling by powers of `2` and equals the
archimedean sup norm on `2`-primitive integer vectors, so

    m_{S_2}^R(g_k) = λ_1(k) / 3^{a_k/2},
    λ_1(k) = min{ max(|x|,|y|) : 0≠(x,y) ∈ Z², x ≡ x_k y (mod 3^{a_k}) },

using `ρ_k ≡ 2^k x_k (mod 3^{a_k})`, i.e. `ρ_k/2^k ≡ x_k`. *Here the retained
datum is `ρ_k mod 3^{a_k}` — equivalently the residue `x_k mod 3^{a_k}` — so
this reading does keep the `+1`'s channel.*

**A dictionary, worth stating on its own.** `λ_1(k)` is the classical
small-height quantity for the residue `x_k` modulo `3^{a_k}`: the cusp
coordinate of the Hecke path at time `k` **is** the Diophantine quality of the
orbit value `x_k` modulo `3^{a_k}`. A homogeneous-dynamics question about the
receiver is therefore, exactly and with no loss, a question about rational
approximation of `x_k/3^{a_k}`.

## Theorem C (integrality forces the cusp) — the design's mechanism inverted

For every `n`, every `k`, with `S_2 = {∞,2}`:

    g_k · (n, 1)^T = (x_k, 1),     H_{S_2}(x_k, 1) = x_k,
    hence   m_{S_2}^R(g_k) ≤ x_k · 3^{-a_k/2}.

*Proof.* `g_k(n,1)^T` has first coordinate `3^{a_k}n/2^k + ρ_k/2^k = x_k` by
the affine identity and second coordinate `1`; `(n,1) ∈ R_{S_2}²`. Since `1` is
odd, `max(|x_k|_2,|1|_2) = 1`, so `H_{S_2}(x_k,1) = max(x_k,1) = x_k`. Divide by
`H_{S_2}(det g_k)^{1/2} = 3^{a_k/2}`. ∎

**The inversion.** The vector `(x_k, 1)` is the recorded design's own
boarding pass — its integrality sentence reads: the orbit's integrality
means the vector `(x_k, 1)` in the moving lattice has local norms `≤ 1` at
BOTH finite places; integrality is finite-place smallness, a statement the
space sees natively. That is correct — and it is exactly what kills the
route. **A small vector in a lattice of large covolume is the definition of
a cusp excursion.** Integrality does not keep the path in the thick part;
integrality *exhibits the short vector that puts it in the cusp*, at depth
`≥ 3^{a_k/2}/x_k`. The design's companion sentence — that the enemy path
does NOT escape in the lattice frame, divergence being rotated into the
S-unit scaling with the path staying in or returning to the thick part — is
false in the only convention that has content, with the design's own
integrality vector as the certificate.

## Corollary D (total escape of mass; depends on L683, tier 0)

Let `s_k = ρ_k/3^{a_k}` (the divergence shadow). Then `x_k = 3^{a_k}(n+s_k)/2^k`
and, by Theorem C and `a_k ≤ k`,

    m_{S_2}^R(g_k) ≤ (n + s_k) · 3^{a_k/2}/2^k
                   = (n + s_k) · 2^{-k(1 - (a_k/k)·log₂3/2)}
                   ≤ (n + s_k) · 2^{-0.20752 k}.

`s_k` is nondecreasing with increment exactly `(n + s_k)/(3x_k)` at each odd
step (an exact identity: the increment is `2^k/3^{a_k+1}`), so
`s_k ≤ (n/3)·A·exp(A/3)` where `A = Σ_{odd steps} 1/x_k` — a discrete Gronwall
bound. **On a divergent orbit `A < ∞` by
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (`proved | 0`, read
live), so `s_k` is bounded**, and therefore

    m_{S_2}^R(g_k) → 0  and  m_{S_2}^L(g_k) = 3^{-a_k/2} → 0,

both at least exponentially in `k`. Hence for every `ε>0` the set
`{k : m ≥ ε}` is finite, so `(1/N)#{k<N : m(g_k) ≥ ε} → 0`, and — by the cited
Mahler interface — every weak-* limit of the Cesàro empirical measures
`μ_N = (1/N)Σ_{k<N} δ_{(σ^k w, path_k)}` gives mass `0` to `Σ × K` for every
compact `K ⊆ X`: **the limit is the zero measure. All mass escapes.**

There is therefore no probability limit measure to hand to a classification
theorem, in either `3 ∉ S` reading. Combined with Theorem B(i), **the recorded
receiver family fails G1's conclusion under all four conventions**, for two
different reasons: collapse when `3 ∈ S`, total escape of mass when `3 ∉ S`.

## Pointwise finite thick phase; no uniform `O(log n)` theorem

From Theorem C's bound, `m_{S_2}^R(g_k) ≥ 1/2` forces
`(n+s_k)·2^{-k(1 - log₂3/2)} ≥ 1/2`.  For a fixed divergent orbit put
`A(n)=Σ_{x_k odd}1/x_k`, finite by L683.  The discrete Gronwall estimate
above gives `s_k ≤ (n/3)A(n)e^{A(n)/3}`, hence

    k ≤ [log₂ n + log₂(1+(A(n)/3)e^{A(n)/3}) + 1]
        / (1 − log₂3/2).

This proves finiteness for each fixed divergent orbit, but L683 supplies no
uniform bound on `A(n)`. Therefore it does **not** imply a uniform `O(log n)`
thick-phase estimate as `n` varies. The exact driver
`evidence/thick_phase_length.py` merely demonstrates the last thick time on
seven finite orbits reaching `1`; it is neither evidence about divergent
orbits nor a test of a uniform asymptotic bound. Its sentinel is
`THICK_PHASE_DEMONSTRATION_ONLY`.

## What this does to the reopening condition

The lead face's reopening condition asks first for an explicit non-diagonal
local tuple, for example `ĝ_k = (g_{k,∞},1,1)`. Theorems A–D narrow the
door:

1. **No left quotient by an S-arithmetic lattice with `2 ∈ S` can carry the
   `+1`** (Theorem A). The unipotent entry `ρ_k/2^k` is an `S`-integer, full
   stop. A repair must either leave the left-quotient form, or place the
   additive channel somewhere the lattice cannot reach — and the asymmetric
   tuple `(g_{k,∞},1,1)` does leave it (its class is not `Δ` of a rational
   matrix), which is why that door stays open; but it then loses the
   finite-place formula, and integrality and recurrence must be proved
   again rather than inherited.
2. **Escape of mass is not an accident of the diagonal choice.** Any receiver
   whose covolume is the `S`-height of `det g_k` and whose short vector is the
   integrality vector inherits Theorem C's bound. A repair must break the
   pairing "covolume `3^{a_k}` against integrality height `x_k`" — i.e. it must
   renormalize so that `x_k` is *not* small relative to the covolume. Since
   `x_k ≈ n·3^{a_k}/2^k`, the required renormalization is by `2^{-k}`-type
   scaling, which is precisely a *different* group element, not a different
   place set.
3. **The escape-shaped reading is the correct one.** The design's paragraph
   declaring the escape-of-mass framing wrong is inverted: escape is what
   happens. The published escape-of-mass-costs-entropy interface (EKP,
   Kadyrov–Pohl) is therefore the *relevant* tool class after all — but it
   costs entropy rather than supplying it, so it works *against* G1, not
   for it.

## Scope, honesty, and what is NOT claimed

* Nothing here bears on L527, L528, L529, or the Collatz conjecture. It kills
  the recorded reformulation receiver under all four recorded conventions.
* Theorems A, B, C are elementary and unconditional. Corollary D's
  boundedness step consumes
  **[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (`proved | 0`)**
  and nothing else; its "escapes every compact set" phrasing consumes the
  standard S-arithmetic Mahler criterion as a cited interface.
* Novelty: the general shape of Theorem A (an `S`-arithmetic lattice absorbs
  every `R_S`-integral rational matrix) is standard; the `S`-dependence and the
  Diophantine dictionary of Theorem B(iii) and the integrality-forces-escape
  inversion of Theorem C were not found in a bounded search of the corpus or of
  the literature the lead cites. No claim of literature novelty is made beyond
  "not found in a bounded search".
* Direction, in the corpus's own vocabulary: this is **route-closing**, not
  weaker-but-informative — there is no bridge obligation left to price on this
  receiver, only the narrowed reopening condition on the lead face.

## Verification

* `evidence/receiver_dichotomy_probe.py` — `CHECKS 21260 / FAILURES 0`,
  `RESULT KILL_RECORDED_RECEIVER_ALL_FOUR_CONVENTIONS`; four mutation controls
  fire (`PLUS_ONE_TO_MINUS_ONE`, `DROP_3_BREAKS_COLLAPSE`,
  `MR_GE_HALF_FALSE`, `NON_2_INTEGER_UNIPOTENT_REJECTED`). Exact `λ_1` by
  Lagrange–Gauss reduction with a certified completeness bound.
* `evidence/left_right_separation.py` — `CHECKS 6881 / FAILURES 0`; exhibits,
  for each required seed, two times with equal `a_k` whose left cosets agree
  and right cosets differ, and verifies the shadow increment identity exactly.
* Decay table (seed 837799): `m^L` from `1.5e-4` (k=20) to `9.1e-47` (k=320);
  `m^R` from `7.6e-1` (k=20) to `4.8e-45` (k=320), and from `k=60` onward
  `m^R` **equals** the Theorem C bound `x_k·3^{-a_k/2}` exactly — the
  integrality vector *is* the shortest vector once it is short. Rung for the
  table: computational evidence (finite orbits reaching 1, not divergent
  orbits).
* Gronwall bound checked against the five required seeds:
  `s_final ≤ (n·A/3)e^{A/3}` holds on all five (e.g. seed 27:
  `5.369 ≤ 5.968`; seed 837799: `162717 ≤ 180519`).
* `evidence/thick_phase_length.py` — `CHECKS 7 / FAILURES 0`,
  `RESULT THICK_PHASE_DEMONSTRATION_ONLY`; seven terminating-orbit examples.
  This is explicitly non-evidentiary for divergence and for any uniform
  `O(log n)` assertion.
