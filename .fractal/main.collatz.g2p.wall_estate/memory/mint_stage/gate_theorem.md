---
name: mint_stage/gate_theorem
desc: |
  RESOLVE 21.3 mint-grade candidate: the gate theorem (G1-G4) — exact deviation identity below any margin event; below the margin's own 2-adic gate the deviation IS the margin's signed Syracuse orbit; every m < 0 event fires strictly post-gate, within d steps (the boundary layer). Body verbatim from tmp/resolve/promote/ (title heading replaced by page name); frontmatter added at staging. Audited SURVIVED by 21.3 REVIEW.
created: 2026-07-30T04:31:25Z
updated: 2026-07-30T04:31:25Z
---

21.3

# mint_stage/gate_theorem


**Tier 0 throughout** (author-recorded; this pass earns no tier; this leaf
holds no mint ids — mint-grade content radios to the parent with this
artifact staged). Rung: **`Candidate proof`** (exact arithmetic throughout;
all-assert driver green on every real event in the swept domains; the
argument is uniform in `t`, `h`, `j`).

- **Proposed tracked home:** a new claim directory beside L247's ladder,
  `math/wall/wallb/d2_d3/L247_shallow_chain_kill/` (statement + `_proof.md`),
  sibling to the staged drift-threshold and spine/window lemmas — or folded
  into the spine/window claim at REVIEW's discretion (it consumes S/W's
  objects and the carry identity only).
- **Runnable check:** `governance_check.py` (beside this file;
  self-contained, exact integer arithmetic, all-assert). Audit-scale:
  `python3 governance_check.py --bits 14 --m-max 5001 --k-steps 300
  --output out/governance.json` (~30 s). Larger run of record:
  `--bits 16 --m-max 20001 --k-steps 400` (both EXIT=0 this session;
  logs `tmp/resolve/out/governance*.log`).

## Setting

Conventions of the staged spine/window lemma (read live): steered backstep
`3 x_{i+1} = 2^(a_i+1) x_i − 1`; margin `m(x) = x − 3·2^(bitlen(x)−2)`,
deep iff `m ≤ 0`; a margin event at epoch `j` is the first deep/shallow
disagreement of head `h` vs its `4^l` companion, with event state
`x_j = 3·2^t + m` (`t = beta_j − 2`, `m` odd, unit mod 3).

Event-side objects (chain read DOWNWARD from the event; `z_k = x_{j−k}` is
the forward Syracuse orbit of `z_0 = x_j`, staged lemma S):

    v_k = a_{j−1−k} + 1,   Q_k = Σ_{i<k} v_i     (so Q_j = A_j = t + d,
                                                   d the offset A_j − beta_j + 2),
    C_k = Σ_{p<k} 3^(k−1−p) 2^(Q_p)              (event-side carry; zeta_j = C_j/3^j),
    N_k = 3^k m + C_k                            (the scaled deviation).

Margin-orbit objects, intrinsic to `m` (no chain, no `t`, no head):

    m_0 = m,  w_k = v2(3 m_k + 1),  m_{k+1} = (3 m_k + 1)/2^(w_k),
    Qm_k = Σ_{i<k} w_i;   the GATE  k* = min{k : w_k ≥ t − Qm_k}.

## Statement

**(G1 — deviation identity; no hypothesis.)** For every `k ≤ j`:
`3^k x_j = 2^(Q_k) x_{j−k} − C_k`, equivalently
`x_{j−k} = 3^(k+1) 2^(t−Q_k) + N_k/2^(Q_k)` and `N_k = 3^k (m + zeta_k)`.

**(G2 — governance.)** For `k < k*` the forward orbit's true valuation at
step `k` is `w_k`, and `N_k = m_k · 2^(Q_k)`: below the gate, the chain's
descent word and its deviation are the margin's own signed Syracuse orbit.
Moreover `x_{j−k} ≡ m_k (mod 9)` for `1 ≤ k ≤ min(k*, j−1)` (with
`t − Qm_k ≥ 0`), so the steering LEGALITY of every pre-gate row is decided
by `m` alone: `steer(m_k mod 9) = v_{k−1} − 1`.

**(G3 — pre-gate emptiness, m < 0.)** Negative orbits stay negative, so
`N_k < 0` while governed, i.e. `zeta_k = |m| − |m_k|·2^(Q_k)/3^k < |m|`.
An event at `m < 0` needs `zeta_j > |m|` (event condition `eta_j > |m|`
plus `eta_j < zeta_j`), i.e. `N_j > 0`. Hence **`k* < j`: every
negative-margin event fires strictly after its margin's own 2-adic gate —
at every margin, in every window, at every scale.**

**(G4 — the boundary layer.)** At the gate `Q_{k*+1} ≥ t`; each later step
adds ≥ 1; and `Q_j = t + d` exactly. Hence for every `m < 0` event with
odd head (an even head `2^(e0)·h'` adds `e0`):

    k* + 1  ≤  j  ≤  k* + 1 + d.

**Consequence for the door:** an in-window `l=1` event with `m ≤ −5`
(`d ≤ 2`) must fire within THREE steps of its margin's gate. The whole
remaining P− obligation lives in an explicit ≤3-step layer at
`Q ∈ [t, t+2]`, on a spine whose pre-gate rows are `m`-intrinsic (G2) and
whose head is the door's algebraic locus `h = (3^(j+1)+r)/2^dd, dd ≤ 2`
read state-side.

## Proof

G1: induction on the backstep identity read event-side
(`C_{k+1} = 3C_k + 2^(Q_k)`); this is the standing carry identity applied
to the sub-chain from `x_{j−k}` to the event. G2:
`3 x_{j−k} + 1 = 3^(k+2) 2^(t−Q_k) + (3 m_k + 1)` under G1's form; while
`w_k < t − Q_k` the second summand carries the valuation and the division
recursion for `N` mirrors the orbit's; mod 9, `9 | 3^(k+1) 2^(t−Q_k)` for
`k ≥ 1`, `t − Q_k ≥ 0`. G3: `3z + 1 < 0` for `z ≤ −1`, so `m_k < 0` for
all `k`; `N` governed is `m_k 2^(Q_k) < 0`; the event inequalities are the
inherited A2 chain (event ⟹ `|eta_j| ≥ |m|` with opposite signs) and N1's
corollary `eta_j < zeta_j`; `N_j = 3^j(m + zeta_j) > 0` forces the first
sign flip of `N`, which governance forbids. G4: at the gate both summands
of G2's form have `v2 ≥ t − Q_{k*}`, so the step consumes the tail:
`Q_{k*+1} ≥ t`; `Q_j = A_j = t + d` is the offset's definition. ∎

## Verification record (this session, RESOLVE 21.3)

    python3 governance_check.py --bits 14 --m-max 5001 --k-steps 300 …
    GOVERNANCE CHECK PASSED bits=14: 309 events (303 with m<0, every one
      post-gate with k*+1 <= j <= k*+1+d asserted); m>0: 6 (all post-gate)
      pure-orbit box: 3,334 margins x 300 steps, identity + sign asserted
    python3 governance_check.py --bits 16 --m-max 20001 --k-steps 400 …
    GOVERNANCE CHECK PASSED bits=16: 466 events (456 with m<0, same
      asserts); m>0: 10 (all post-gate); box: 13,334 margins x 400 steps

Asserted at every first mismatch (both `l`, both runs): the z-orbit
retrace; G1 at every `k ≤ j`; G2's valuation and deviation equalities to
the gate plus mod-9 intrinsicality with the steering law at every governed
row; G3's signs (`N_k < 0` governed, `N_j > 0` at the event, `k* < j`);
G4's `Q_{k*+1} ≥ t` and `j ≤ k*+1+d+e0`. Even heads carry the exact `e0`
adjustment at the final step only.

## Wall-custody pricing

L260/L261 (tier 2): G2 confines the pre-gate word to the margin's orbit
word — the CF-ladder terrain prices only the post-gate layer now; no
archimedean input is consumed. L321 (tier 1): the sign is consumed at G3
through the orbit-sign preservation AND the `+1` carry recursion
(`C_{k+1} = 3C_k + 2^(Q_k)` enters `N` with `+`); the twin variant of G3
is NOT derived here — no twin transport is claimed, and the inherited
twin data (the `d = 3` family `(9^(k+2)−1)/8`) already shows the offset
floor is sign-specific. L328: not consumed. L34 ghost: no steered-backstep
states, no spine, no gate — scoped out; no divergence-only conclusion is
drawn anywhere (this is a chain-existence fence inside L247's F-a clause).
L584 dock: no mechanical/near-Sturmian word input anywhere — the governed
word is the margin's own orbit word, an exact object, not a values-form.

## What is explicitly NOT claimed

- No door closure: P− is confined to the boundary layer, not emptied of it;
  P+ is untouched by G3 (positive orbits keep `N_k > 0`, the event sign, so
  governance does not obstruct P+; measured: all 16 positive-margin events
  in the two runs are nonetheless post-gate — data, not theorem).
- No twin statement (see pricing).
- No tier above 0; no mint id (parent's to allocate).
- The finite runs are consistency checks of a uniform argument, not the
  argument; `Candidate proof` pending fresh-context adversarial audit.
