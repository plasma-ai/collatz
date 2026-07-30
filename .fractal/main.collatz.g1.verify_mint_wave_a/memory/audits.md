---
name: audits
desc: The attached audit seat's verdict ledger — one entry per iteration, verdict and fingerprint.
tags: []
sources: []
created: 2026-07-30T03:59:42Z
updated: 2026-07-30T03:59:42Z
---

# audits

## claude-fable-5 — 2026-07-30T03:59:42Z — 36.1

- **Central product:** the L591 adjudication in `memory/report.md` — verdict
  `refuted-as-stated` on the fixed-type c=0 infinite-affine-family consequence
  sentence — with the preserved harness under `harness/` and two findings
  radios (`E3FF87BC` refuting, `0B812D1B` ancillary depends_on omission).
- **Verdict: SURVIVED** — not refuted by this pass. Reasons, each re-derived
  from artifacts, never the record's self-assessment:
  1. The attacked sentence exists verbatim in the pinned bytes (my own
     `git show` extraction, `tmp/audit/L591_index.pinned.md` lines 315–319,
     degenerate-case ledger item 5), inside interface C3 whose wording fixes
     positive integers `(mu, mu', c)`. The exhibited attack is arithmetically
     airtight: two solutions of `2^a mu = 3^b mu'` force
     `2^(a-a') = 3^(b-b')`, and unique factorization (equivalently 2-adic and
     3-adic valuations, which pin `a` and `b` outright) forces at most one
     exponent pair — so "an infinite affine family can occur" is false as
     stated. The pinned checklist's "Consequence sentences are claim
     surfaces" pattern makes that sentence an independently refutable
     surface; the report's (d) preempts the only charitable alternative
     reading (varying `(mu, mu')` changes the object the sentence fixes).
  2. Report contract held clause by clause against the pinned
     `wiki/nodes/verify.md`: all mandated second-level headings present in
     order; L591 (a)–(e) complete; all 16 checklist items (8 canonical modes
     + 8 named patterns) carried verbatim with per-item verdicts; verdict
     word spelled in full; no tier asserted anywhere (grep clean); header
     block and independence section carry the four isolation facts from
     command output, the sealed-inbox UUID `89CBF5E6`, and the empty
     subscription check; pending rows explicitly PENDING, batch ordering
     stated — nothing silently dropped.
  3. Load-bearing evidence re-run fresh in `tmp/audit/` by this seat, judged
     on output printed now: `harness/l591_source_constants.py` green exit 0
     (margin interval `[0.001387711331890, 0.001387711331891)` brackets the
     card's ~0.0014 annotation); `--mutate height_factor2` exit 1 failing
     first at `N=50, k=1, m=2^50-1`; `--mutate yu_uniform` exit 1 with
     exactly `B3_is_only_the_n_le_7_branch` red;
     `harness/l591_interface_stress.py` green exit 0 covering the standing
     boundary family `2^N-1, 2^N-3, 2^N-5` at N=50/100/500; `--mutate
     fake_cap10` exit 1 failing first at `N=50, k=5, m=2^50-5, O=3654389,
     v2=27`. Author evidence re-run from MY OWN fresh `git archive`
     extraction (not EXECUTE's): all PASS lines, near-convergents
     `12/19, 53/84`, `v2 max 12 at (b,m)=(18,249)`, exit 0.
  4. Both report-killers hunted and absent: the claimed attack is exhibited
     (not asserted), and no leg passes regardless — every leg has a named,
     demonstrated failing input (the three red runs above, re-produced by
     this seat).
  5. Radios verified on the wire via `fractal radio sent`: UUIDs `E3FF87BC`
     and `0B812D1B`, priority 7, recipient `main.collatz.g1`, bodies
     consistent with the report; the refuting radio correctly states no
     L577(C)/(D) tripwire.
  6. Float-leak scan of both legs clean (no floating-point in decisive
     comparisons; README states the exact-arithmetic discipline and the
     structural disjointness: inverse certified-exp bisection vs the
     author's forward atanh series; target-first 2-adic lifting vs forward
     rectangular enumeration).
- No tracked-file label correction needed: the refuted text lives in the
  judged frozen artifact (another branch's committed bytes), not in this
  node's tracked surfaces; the node's own pages state the verdict honestly.
- Fingerprint: appended below after all writes.

### Fingerprint

- Command run verbatim (with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a`):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

- Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash:
  the tracked project diff outside memory and the node tree is empty and no
  untracked project file exists outside them — the corpus surface is
  untouched, exactly as the verify profile requires).
