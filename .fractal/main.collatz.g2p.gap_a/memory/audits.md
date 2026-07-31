---
name: audits
desc: REVIEW audit ledger — one entry per iteration; central claim, verdict, fingerprint.
tags: []
sources: []
created: 2026-07-31T14:50:37Z
updated: 2026-07-31T14:50:37Z
---

# audits

## 103.1

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Fri Jul 31 14:50:37 UTC 2026.

**Central claim audited:** the staged GAP A route filing's pillar — Theorem A
(exact-regime rigidity: `EXACT_N ⟺ v₂(u_N) = 1 + d_{N+1}`; forced successor;
tail-realization equivalence with the E1* effective onset `N > log₃ m₀` and
the pullback-sign discharge) together with the corrected equivalent
formulation (GAP A on the corner ⟺ no corner-confined divergent positive
integer), Theorem B (all-period periodic exact-skeleton kill,
NT-forces-supercritical + negative fixed point), and the corner valuation laws
(ADM/LET/DROP/ODD/RUN/V3) — all at candidate-proof rung, tier 0.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) hand-walked ADM's four admission
congruences (`3⁻¹ ≡ 3 mod 4`, letter-1 class `x ≡ 1 mod 8`, letter-2 class
`x ≡ 11 mod 16`, next anchors `(3x+1)/4`, `(9x+5)/8`), LET, both DROP
branches (`w′ = 3w/4`; `w′ = 6(3s+2)` with `3s+2 = (3x−1)/16`, closed form
`v₂(x′−1) = v₂(3x−1) − 3`), ODD's `(V−2)/2` exit count with intermediate
admissibility, RUN; (ii) re-derived E1* from the realization identity
(`R_N = (2^{H_N}/3^{D_N})m_N`, per-hop factor `≤ 4/3` at gap one against
`2^{H_N} ≥ 4^N`, onset `N > log₃ m₀`); (iii) re-derived the H2₂-automatic
lemma at both anchor depths against the live pd definition; (iv) re-derived
Theorem B's period-boundary exponent (closing hop `1 + p₀`), the valuation
drain `v₂(y_{kL} − y*) = v₂(y₀ − y*) − kE` against `y* ∈ Z₂` (odd
denominator), and the NT tame-clock argument for subcritical patterns;
(v) confirmed RESOLVE's pin-modulus correction `2^{n+Δ_n+1}` is the exponent
consistent with the verified counting law `2^{K−1}(3/8)^n` (the refuted prose
exponent gives `2^K(3/16)^n`); (vi) fresh re-run of the staged
`corner_law.py` (byte-verified copy, digest `e6ff72dd…`) with
`--census-bits 24`: printed `CORNER LAW PASS: 2048 residues for the mod-16
admission law; 2047+1024 valuation transfers; 682 even-valuation deaths at
the predicted exit time; 8388608 odd x censused, max confinement 15 excluding
x=1; 3/3 mutations red`, exit 0, JSON key-sorted-identical to the staged
artifact; (vii) staged `main.py` byte-identical to ATTACK's audited driver
(digest `3fa0e753…`).

Records: all three valid (SUMMARY.md / CONVERGENCE.md / RESOLUTION.md each
stamped 103.1; CONVERGE model stamp `claude-opus-5` matches its step pin;
RESOLVE stamp `claude-fable-5` matches its pin). No record failure this
iteration. GAP A remains OPEN — the filing is ground gained, not bar-passing.

Addendum (COMMIT seat, same iteration): **no fingerprint token was recorded**
— the REVIEW session ended while the final test.sh battery ran in the
background, before the token could be computed over the settled surface. The
node was not finishing this iteration (GAP A open), so no finish gate reads
this entry; per the gate law a missing token blocks a finish, never a commit.
Gate state at COMMIT, each re-run individually after REVIEW's fixes: ledger
--check, reflint, display-gate, wiki lint math/wiki/helm (0 issues), both
evidence drivers (printed PASS, exit 0), lint.sh — all green. The next
iteration's REVIEW fingerprints its own settled surface as normal.

## 103.2

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Fri Jul 31 17:05:50 UTC 2026.

**Central claim audited:** the depth-2 return system pillar — Theorem C
(exact return coordinates `3X_k−1 = 2^{2r_k+4}u_k`, run length exactly `r_k`,
return recurrence `1 + 3^{r_k+2}u_k = 2^{2r_{k+1}+3}u_{k+1}`, affine form
`z_{k+1} = λ(r_k)z_k + 1` with the corrected-scope C3 exit table and the
converse pinned by `u_0 ≡ 2 (mod 3)`) — together with the flagged lead
riding it, Theorem F (the mod-8 return criterion: the exit alternative a
function of `(r mod 2, u mod 8)`, one admitting cell per row,
`u ≡ −3^{−(r+2)} (mod 8)`, mod-24 with F1; F1′ 3-adic auto-rigidification;
F4 the residual parity face a congruence at NO fixed modulus) — all at
candidate-proof rung, tier 0.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) hand re-derived all EIGHT cells of
F2's exit table from `3^{r+2} mod 8 ∈ {1,3}` by r-parity and the
`v₂(L) = 1/2/≥3 ⟺ depth-exit/gap-exit/admitted` trichotomy — every cell
matches the draft's table; (ii) hand re-derived F3's admitting congruence
(`3⁻¹ ≡ 3 mod 8`, so `u ≡ 7 mod 8` at even r, `≡ 5` at odd r) and F1
(`4^{r+2} ≡ 1 mod 3` forces `u ≡ 2 mod 3`, floors `z ≥ 40`, `≥ 160` at
`r ≥ 1`); (iii) re-derived C2's converse integrality (`u_0 ≡ 2 mod 3 ⟺
3 | 1 + 2^{2r+4}u_0`; `X_0 ≡ 3^{−1} ≡ 11 mod 16`) and D's telescope
(`log₂z_{i+1} − log₂z_i = α − βr_i + ε_{i+1}` exact, signs verified,
Cesàro step legal on one divergent orbit — X_k → ∞ along the return
subsequence per the filed cycle/divergent dichotomy); (iv) re-derived G1's
descent (`z > 32/5` threshold against the attained floor 160) and checked
the x=27 counterexample to the unqualified C3 continuation
(`3·27−1 = 80 = 2⁴·5`, candidate 31 ≡ 7 mod 8, depth 5); (v) fresh re-run of
the staged promote copy of `mod8_return_criterion.py` (digest verified
`1d7be97f…be2`) at census-bits 18 into my own scratch: exit 0, printed green
line verbatim as recorded, all census numbers match the records (10,922
even-q anchors; 8/8 pure cells matching the congruence-only prediction;
admitted 2730 = 0.249954 vs exact 1/4; sustaining 1820 = 0.166636 vs 1/6;
u ≡ 5 mod 6 always; mod-24 classes {23}/{5}; floors 40/160 attained; F1′
pinning 8/2/5 by r mod 3 at return images, free {2,5,8} at general anchors;
twin cycle at the twin's admitted cell (r,u) = (0,1); 3/3 teeth REFUTED at
returncode 1 with the discriminating gate).

Records: all three valid (each stamped 103.2; CONVERGE `claude-opus-5`
matches its pin; RESOLVE `claude-fable-5` matches its pin; ATTACK served by
`gpt-5.6-sol` per CONVERGE's rollout check of the seed pin). Chain verdicts:
ATTACK's C/D/E + stretch obstruction + disproved reading all HELD by
CONVERGE; CONVERGE's own F/G HELD by RESOLVE's first independent full-depth
audit; the one DOWNGRADE (the attack driver's non-discriminating mutation
exit-code gate, Verdict 6, refined by RESOLVE's clean/dirty-directory
analysis) is repaired by RESOLVE's patched driver (option A), which I file.
GAP A remains OPEN — bar clauses 1 and 4 FAIL/OPEN; the iteration is ground
gained (coordinates + necessary pricing + the weld), not bar-passing.

Gate state at REVIEW close, each run individually with printed output read
(the full test.sh battery runs merge-inherited evidence legs measured in
tens of minutes — killed after the per-gate confirmations, the 103.1
precedent): tools ledger --check, tools reflint, tools display-gate
(offending: 0 after four repairs — two mine, two inherited on L527
corridor_family_dimension), wiki lint math/wiki/helm (0 issues), memory
lint clean, lint.sh exit 0, five evidence drivers green at their filed
locations (main.py and corner_law.py green per the 103.1 record and
untouched; return_system.py, mod8_return_criterion.py, dead_route_probes.py
run fresh this seat, printed PASS lines read, exit 0).

Fingerprint token (computed after all writes, from the worktree root):
`3d0c094b7d0cb8056969bdcde7f4758bb96a6284`
Command as run (NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 103.3

Model: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own identity.
Timestamp: Fri Jul 31 19:29:42 UTC 2026.

**Central claim audited:** the iteration's load-bearing product — Theorem W′
(the exact production/precision weld `Q_K z_K = P_K z_0 + C_K`,
`C_K/P_K = S_K`, `z_K = 2^{Δ_K}(z_0 + S_K)`) with its valuation–size trade
corollary (`A_K := Q_K z_K` has `v₂(A_K) = 3K + 2R_K + 2r_K + 3 = N_{K+1}`
exactly and odd part `u_K`, so every single-horizon size-versus-valuation
engine over F's bit count + C4's pin + the D/G3/D′ ledger proves no more than
`u_K ≥ 1` plus (V2)) — the theorem-grade wall that replaces the route page's
reopening condition 1 with condition (1′) — together with Theorem H/(SER-ret)
(the seed series `Σ 2^{−ρ_j}` with both completions in closed form: real
`z_0(2^{E_*}−1)` on divergent orbits, 2-adic `−z_0`), Theorem D′ (the
L579(vi)-transport summable correction via L683 tier 1), Remark H1 (the
eventually-periodic corroboration of Theorem B — CONVERGE's self-correction
honored: corroboration, never a theorem slot), and E′ (the corner-sharp
display `log2 Z_j > N_j − d_{j+1} ≥ N_j − 2`). All tier 0, candidate rungs as
marked.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete basis, my own work this seat: (i) hand re-derived the full W′
recursion (`P_{i+1} = a_i P_i`, `Q_{i+1} = b_i Q_i`,
`C_{i+1} = a_i C_i + Q_{i+1} > 0`), the closed form (W3) by my own induction
(base `Δ_0 = 0, S_0 = 0`), `C_K/P_K = Σ Q_j/P_j` by dividing the carry
recursion, and `log₂(P_K/Q_K) = αK − βR_K = Δ_K` from the exponent
bookkeeping; (ii) hand re-derived the valuation law
`A_K = 2^{3K+2R_K+2r_K+3} u_K` (P_K odd, no cancellation) and the corollary's
two-sided reduction (`A_K ≥ 2^{v₂} ⟺ u_K ≥ 1`;
`A_K ≤ P_K z_0 2^{E_*} ⟺ (V2)`); (iii) hand re-derived D′'s summability
(`ε_i = log₂(1 + 1/(z_i−1))`, `z_i − 1 = 3(X_i−1)/2`,
`ε_i ≤ 4/(3X_i ln 2)` at `X_i ≥ 11`, L683 read live: proved tier 1) and
(V1)–(V3); (iv) hand re-derived (SER-ret) (`z_0 + S_K = A_K/P_K`, `P_K` odd,
`v₂ → ∞` forces 2-adic convergence to `−z_0`) and H1's both-completions
geometric argument including the `c = α/β` irrationality step
(`2q + p = 0` degenerate case checked) and the `Δ_P < 0` contraction branch
(integer subsequences converging must be eventually constant); (v) verified
the Insertion-3 arithmetic `(3K+2R_K) − log₂(z_K/z_0) = K(3−α) + R_K(2+β) −
E_K` and the (1′) precision guard's `u_K = 2^{Δ_K−2r_K−3}(z_0+S_K)`;
(vi) fresh re-run of the staged driver `two_completion_seed.py` (digest
`6630c532…` — CONVERGE and RESOLVE staged copies byte-identical, verified) in
my own scratch (`tmp/review/`): printed final line `TWO-COMPLETION SEED PASS:
248 realized returns … 8 periodic and 3 eventually periodic reset words obey
the sign law … 2040 nonzero DICT shifts over 2816 corner block transitions
… (min slack 3527560040/3486784401); 4/4 teeth refuted their mutated
statements`, exit 0; the printed JSON's periodic table internally consistent
(every `Δ_P > 0` word has negative 2-adic seed, every `Δ_P < 0` positive);
tooth `sign_law` run explicitly, printed `MUTATION REFUTED`, exit 1.

Records: all three valid (SUMMARY.md / CONVERGENCE.md / RESOLUTION.md each
stamped 103.3; CONVERGE model stamp `claude-opus-5` matches its step pin;
RESOLVE stamp `claude-fable-5` matches its pin). Chain verdicts: the attack's
four claims HELD by CONVERGE (V at candidate; W identities held with the wall
completed by N2; Ψ/V=2 composition exact with the constant sharpened by N1;
G3-vs-RATE settled negative); CONVERGE's own N1/N2 CONFIRMED by RESOLVE's
full-depth audit; CONVERGE's N3 self-correction (H1 redundant with Theorem B
— A3 supplies the exactness hypothesis) CONFIRMED by RESOLVE and honored in
the staged draft. No disagreement at claim level anywhere in the chain. GAP A
remains OPEN — no new subclass killed this iteration; the product is the
wall, the sharpened display, the dropped dependency, and the two settled
mandatory verdicts (Ψ-composition exact at V=2, not reopening condition 2;
G3 delivers nothing toward RATE). Plan done-condition arms 2 and 3 MET; arm 1
NOT MET and walled as posed.

Gate state at REVIEW close, each run individually with printed output read
(the full test.sh battery's evidence-leg loop runs merge-inherited legs
measured in tens of minutes — per-gate confirmations run instead, the
103.1/103.2 precedent; no finish gate this iteration): tools ledger --check,
tools reflint, tools display-gate (offending: 0), wiki lint math/wiki/helm
(no issues; two hyphen-dangle issues my filing introduced were repaired
this seat), memory lint clean, lint.sh exit 0; the new driver
`two_completion_seed.py` run fresh at its filed location (printed
`TWO-COMPLETION SEED PASS…`, exit 0); the five prior drivers untouched by
this iteration and green per the 103.1/103.2 records.

Fingerprint token (computed after all writes, from the worktree root):
`5b2d4e8f04ec940f75c14628be145da64a0b5e11`
Command as run (NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_a/.fractal/main.collatz.g2p.gap_a/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
