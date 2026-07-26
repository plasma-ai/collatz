---
name: wall/sign_datum/L147_sign_consumption_witnesses/evidence
desc: |
  Machine evidence for L147 (exact arithmetic, exit 0 = green;
  --quick ~0.2 s, full ~2 s): the plus-side window on exhaustive
  chain boxes including even roots and sigma_0 = 0; the minus-side
  family witness for all odd q <= 201 plus the refinement
  witnesses; odd-root distinct-violation searches (clean on the
  open fiber, (3, 1) found at q = 7); cycle scans with the exact
  side-law identity on every cycle found; the q = 7 fence; the
  swap-flip certifications; and the exact footprint-pad checks.
tags: []
sources: []
created: 2026-07-23T20:30:27Z
updated: 2026-07-24T01:48:01Z
---

# wall/sign_datum/L147_sign_consumption_witnesses/evidence

[[wall/sign_datum/L147_sign_consumption_witnesses/_index|..]]

[[wall/sign_datum/L147_sign_consumption_witnesses/evidence/main.py|main.py]]:
Exact integer/Fraction checks: the c = +1 window 2^E v_0 > q^r over exhaustive
backward-chain boxes at (3, +1) and (5, +1) plus spot q in {7, 9, 17}, the c =
-1 family witnesses violating the window at every swept q, the odd-root
violation search (clean fibers vs the (3, 1) hit at q = 7), bounded cycle
scans recovering the known minima with the exact side law x_0 (2^E - q^r) = c
rho, the q = 7 fence, the swap flips, and the padded-product facts of part
(e). ~0.2 s quick, ~2 s full.

[[wall/sign_datum/L147_sign_consumption_witnesses/evidence/verify/_index|verify/]]:
Independent second verification route for L147: the campaign's rotation sweep
(cycle inventories rebuilt from orbit scans, the side law with rho > 0 and
E >= r certified at every rotation of every found cycle), the by-tops window
sweep past the main suite's boxes (all root partial extractions), and the
own-design root-extraction invariance of (2^E v_0, rho) with rho a word-only
oracle. Shares no code with main.py; same law (deterministic, exact arithmetic,
exit 0).

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.2 s, full ~2 s) checks: the plus-side window
2^E v_0 > q^r on exhaustive backward-chain boxes INCLUDING even roots
and sigma_0 = 0 (q = 3, 5 with v_0 <= 21/41, r <= 4/5, sigma <= 5/6
quick/full; spot boxes at q = 7, 9, 17); the minus-side family
witness (oddpart(q-1), 1) and the any-root distinct witness (q-1, 1)
for all odd q <= 51/201, plus the explicit instances (2,1) at q = 3,
(4,1) at q = 5, (3,1) at q = 7; the odd-root distinct-value violation
search on M_{q,-1} -- zero violations at q in {3, 5, 9, 17} on the
box v_0 <= 101/501, r <= 5/7, sigma <= 7/9, and the q = 7 violation
(3, 1) found by the same search; cycle minima scans (drop-below-seed
rule, step cap, undecided seeds counted and reported) recovering
minima {1}, {1, 5, 17}, {1, 13, 17}, {1} on the four instance maps
with the exact identity x_0 (2^E - q^r) = c rho, rho > 0, and side =
c verified on every cycle found; the q = 7 fence (r = 1 emptiness
exact over E <= 64; no M_{7,-1}-cycle detected with minimum <=
500/5000); the swap-flip certifications for W (q in {3, 5, 7, 9, 17})
and S_cyc (q in {3, 5}); and the exact pad legs -- the per-factor
inequality on a Fraction grid of [0, 1/3], the cleared-form tightness
at x = 1/3, the real-floor probe w = 3 - 10^-4, and the whole-chain
bound P^-1 <= (1 + (3/2)/(qw))^r above floors w = 1, 2.
