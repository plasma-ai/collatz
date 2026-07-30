---
name: mint_stage/spine_window_lemma
desc: |
  RESOLVE 21.2 mint-grade candidate: the event spine (deterministic descent per (t, m)), the exact window law (in-window iff j + S_j <= beta_j + 2l - 2), the l=1 kill for m = -1, and the explicit in-window family (3^(t+3)+5)/16 with the closed firing lemma. Statement, proof sketch, verification record, pricing. Body verbatim from tmp/resolve/promote/; frontmatter added at staging.
created: 2026-07-30T01:57:04Z
updated: 2026-07-30T02:02:54Z
---

21.2

# mint_stage/spine_window_lemma

**Tier 0 throughout** (author-recorded; this pass earns no tier; this leaf
holds no mint ids — mint-grade content radios to the parent with this
artifact staged). Composes on the drift-threshold lemma staged at
`tmp/converge/promote/drift_threshold_lemma.md` (T1-T6, whose runnable check
re-ran green from this seat); everything below is new beyond it.

- **Proposed tracked home:** a new claim directory beside L247's ladder,
  `math/wall/wallb/d2_d3/L247_shallow_chain_kill/` (statement + `_proof.md`),
  sibling to the staged drift-threshold lemma (one claim per lemma, or one
  claim carrying both at REVIEW's discretion — the spine lemma consumes
  T1-T3's objects).
- **Runnable checks:** `tmp/resolve/spine_inventory.py` (the box sweep +
  structure + family + window law; self-contained, all-assert, exits 0
  after printing coverage) and `tmp/resolve/family_firing.py` (the firing
  lemma's structural asserts). Audit-scale re-runs:
  `python3 spine_inventory.py --t-max 120 --m-neg-max 11 --t-pos-max 60
  --m-pos-max 7 --depth-extra 60 --structure-t-max 120 --family-t-max 120
  --output out/spine_audit.json` (~15 s) and
  `python3 family_firing.py --t-max 400` (~20 s). Production runs of
  record: `out/spine_inventory.log` / `.json`, `out/family_firing.log`.

## Statement

Fix the steered backstep `3 x_{i+1} = 2^(a_i+1) x_i - 1`, `a_i` the least
`a >= 0` with `(x_i << a) mod 9 in {2, 8}`; `beta = bitlen`, cut
`B = 3*2^(beta-2)`, margin `m(x) = x - B`, deep iff `m <= 0`; bump level
`l in {1, 2}`; the compared window of a head `h` at level `l` is the
`4^l h` companion's stage length (deficit `bitlen - 1`, each odd backstep
burns `1 + deep`, jam row included). A *margin event at epoch j* is the
first `deep(x_j) != deep(y_j)`.

**(S — spine).** If a margin event at epoch `j` has `m_j = m` and
`t = beta_j - 2`, then `x_j = 3*2^t + m`, and the states between head and
event are forced: `x_{j-k} = z_k`, the forward orbit
`z_{k+1} = (3 z_k + 1)/2^(v2(3 z_k + 1))` of `z_0 = x_j`, with realized gaps
`g_k = v2(3 z_k + 1) - 1`. The backward orbit of a head retraces the chain
iff `steer(z_{k+1}) = g_k` at every step below it; the head may also be an
even variant `2^r z_j` exactly when `r + steer(2^r z_j) = g_{j-1}` (legal
one depth past the odd chain's death, never deeper). For `m = -1`:

1. `z_k = 3^(k+1) 2^(t-k) - 1 == 8 (mod 9)` with gap 0, legal, for
   `k <= t-1`;
2. the gate `z_t = (3^(t+1)-1)/2^V`, `V = v2(3^(t+1)-1)`, is legal iff
   `V = 1` iff `t` is even;
3. `zeta_j < 1` for `j <= t+1` (drift-threshold T3's envelope; the segment
   contributes no gap weight), so every `m = -1` event has `t` even and
   `j >= t+2`;
4. `g_t = v2(t+2)` (LTE on `(3^(t+2)-1)/2`), so `g_t = 1` iff
   `t == 0 (mod 4)`.

**(W — window law).** An event at epoch `j` lies inside the
level-`l` compared window iff

    j + S_j <= beta_j + 2l - 2,

where `S_j` is the head's gap-word sum through epoch `j`. (The deficit burn
`j + #deep` and the bit-length drift `beta_j = bitlen(head) + S_j - #deep`
cancel the deep counts exactly.)

**(F — consequences).**

1. *(l=1 kill, m = -1)* No `m = -1` margin event lies inside the l = 1
   window: `j + S_j >= (t+2) + V + g_t >= beta_j + 2 > beta_j`. This holds
   for every head variant (the even-variant shift `r <= g_{j-1}` cannot
   remove the gate or `g_t` contributions).
2. *(the family)* The in-window `m = -1` events at l = 2 are exactly, for
   every `t == 0 (mod 4)`,

       head_t = (3^(t+3) + 5)/16,

   with the event at epoch `t+2`, state `3*2^t - 1`, window `t+3` (the
   last compared row). Integrality of `head_t` iff `t == 0 (mod 4)`;
   `head_t == 2 (mod 9)`, `z_{t+1} == 1 (mod 9)` make every retrace step
   legal by fixed residues. Members `t = 4, 8, 12` are the three events of
   record (137, 11072, 896807); the family continues through every
   `t == 0 (mod 4)` tested (`t <= 400` directly, `t <= 600` via the sweep),
   crossing the `2^60` floor at `t = 40` and at every member beyond.

## Proof sketch (full steps in RESOLUTION.md; every step machine-asserted)

S: backward states are odd units, so the segment/gate/legality claims are
the mod-9/mod-16 computations stated; the even-variant law is
`h 2^(steer(h)+1) = 2^(g_{j-1}+1) z_j` solved for `h`. W: row `j` exists iff
`sum_{i<j}(1+deep_i) < bitlen(4^l h) - 1`; substitute
`bitlen(h) = beta_j - S_j + #deep`. F1: sum the forced gap contributions.
F2: upper bound = the equality case of W at `l = 2`; lower (existence)
verified per member (the `eta_{t+2} > 1` firing is `Computational
evidence`, 100/100 members; all else is exact residue arithmetic).

## Verification record

    python3 spine_inventory.py  (production args in RESOLUTION.md)
    S1 spine structure asserted for t = 2..400
    S2 6,933 distinct events; window law asserted on every one
    S3 events of record recovered IN-WINDOW at (t,j) = (4,6),(8,10),(12,14)
    S4 150 in-window events == the family exactly; 0 in-window l=1;
       0 in-window both-l heads; 141 in-window events at heads >= 2^60
    S6 family verified for all 100 members t <= 400 (largest 635 bits)
    S5 twin: all compared spine rows move under 3n-1
    exit 0

## Rungs (ladder labels)

- S, W, F1: `Candidate proof` (awaiting adversarial audit; exact integer
  arithmetic throughout, no analytic input).
- F2, in full — construction, completeness-in-box, AND the firing: 
  `Candidate proof`. The firing is proved by the companion's closed form
  `y_j = 2^(c_j) 3^(t+3-j) + r_j` with `r_j` the steered backward orbit of
  5 (t-independent steering while the 3-part is `>= 9`), the contraction
  `q_{j+1} < q_j/3` from `q_3 = 11/64`, and `m(y_{t+2}) = r_{t+2} > 0`
  against the base's `m = -1`; the base word is `(0,1,1,0^(t-1))` by fixed
  residues, and `x_2`'s retrace legality (`v2(t+2) = 1`) IS the
  `t == 0 mod 4` condition. Full derivation in `RESOLUTION.md` ("The firing
  lemma, closed"); structural machine check `family_firing.py` (all 100
  members `t <= 400`, exit 0, `out/family_firing.log`; re-run:
  `python3 family_firing.py --t-max 400`).

## Wall-custody pricing

L260/L261 (tier 2): the window law removes the archimedean route entirely —
in-window-ness is a word condition, not a CF-ladder decision; the CF terrain
prices what remains of Case B (gap-rich words), which the in-window data now
confines to |m| >= 5 at l = 1. L328 (tier 1): not consumed — same absence as
the drift-threshold lemma, and now load-bearing: the family shows no
irrationality-measure strengthening could have proved the refuted avoidance
statement. L321 (tier 1): sign consumption exhibited by run — the twin spine
differs in every compared row (S5); the family constant `+5` is a composed
`+1`-carry. L34 ghost: no steered-backstep states, no spine — the executed
interface test of the attack (HELD) carries; these claims consume the same
interface plus mod-16 gate valuations.

## What is explicitly NOT claimed

- No door closure: blocking (both-l in-window at one head) is neither proved
  impossible nor exhibited. The remaining obligation is stated exactly in
  the door-edit addendum staged beside this file.
- No tier above 0; no mint id (parent's to allocate).
- The whole lemma is `Candidate proof` — nothing here has survived
  adversarial audit yet; the machine checks are all-assert but finite
  (`t <= 400` / box `t <= 600`), while the residue arguments are uniform
  in `t`.
