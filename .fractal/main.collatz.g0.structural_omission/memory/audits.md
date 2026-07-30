---
name: audits
desc: |
  REVIEW audit ledger -- one entry per iteration: model stamp, timestamp,
  iteration label, the central claim audited, the verdict
  (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with its concrete reason, and
  the post-filing fingerprint addendum.
created: 2026-07-30T15:27:08Z
updated: 2026-07-30T15:27:08Z
---

# audits

## 50.1

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.
**Timestamp:** 2026-07-30T15:27:08Z
**Central claim audited:** the iteration's obstruction verdict — N1 ("on
candidate-realizable corner-window orbits with in-window fixed point, the
fixed-conductor demand p | b_A is EQUIVALENT to exact closure", via C1's
defect congruence S ≡ 3^K·nu (mod p), the floor nu >= -1, and L240(3)'s
|nu| <= 1) together with C3's word-frame refutation (a 2^28-word
candidate-legal family surjecting onto Z/p with 16 demanded-residue hits,
witness mask 0x5280d7).

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Concrete basis: (i) C1's induction (2^i x_i = 3^{f_i} x + S_i, branch
recursion S -> 3S + 2^i / S) and the defect floor (Delta/2^A = 1/(T+1)
exactly; X*+1 < 2 t_0) re-derived by hand in this seat — hold; (ii) the
L240 ledger row read live: tier 1, part (3) verbatim as N1 consumes it
(n in W*, V in V* with q' ones + 92 cyclic one-runs + in-W* fixed point,
agreement >= p' ⟹ C^{p'}(n) = n - j, |j| <= 1, j = 0 iff exact cycle
element), map convention C = T, C2/C7/C8/21' stack carried in the staged
standing block; sign bridge j = (Delta n - c(V))/2^{p'} = -nu checks
against C1; (iii) fresh computation, my own code from the STAGED PAGE's
stated closed form only (`tmp/review/fresh_check.py`, printed 17/17):
witness residue S(0x5280d7) ≡ 0 (mod p) reproduced, base residue 5643540,
s-recurrence values (30, 116, 251, ..., s91 = 144062514742485083173),
pop(20) = 5720670179806640 with the p·2^28 < pop < p·2^29 bracket and the
exact split pop20 = p·332245213 + 5161419 (confirming RESOLVE's 28.31-bit
correction), p prime, p | Delta by modexp, v_p = 1 via Delta mod p^2,
(7,11) twin attains the demand at nu = 0, and my planted control (mask
missing block 42) flips to nonzero. All three records stamped 50.1 with
model stamps matching the step pins; no record failures.

**Fingerprint addendum (post-filing, computed after all writes):**
token `f6540db1c5f874774c0f6d640737dbc2a7820c77`, from the worktree
root via the exact command:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.structural_omission/.fractal/main.collatz.g0.structural_omission/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.structural_omission/.fractal/main.collatz.g0.structural_omission/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(`NODE_DIR` as set by the harness:
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.structural_omission/.fractal/main.collatz.g0.structural_omission`.)
