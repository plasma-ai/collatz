---
name: mint_stage/margin_window_bound
desc: |
  RESOLVE 21.1 mint-grade candidate: Theorem R1 (unconditional window envelope), Corollary R1-width (BRICK 1 discharged), Proposition R2 (exact event-center identity), R3 (universal gap-word cap refuted). Statements, proofs, verification record. Body verbatim from tmp/resolve/promote/; frontmatter added at staging.
created: 2026-07-29T23:51:10Z
updated: 2026-07-29T23:51:10Z
---

21.1 — RESOLVE new work
Model: Claude Fable 5 (`claude-fable-5`), RESOLVE seat.

# mint_stage/margin_window_bound

Outcome rungs, per `.codex/math_prompt.md`: **Candidate proof** for Theorem R1,
Corollary R1-width, Proposition R2, and the R3 construction; **Computational
evidence** for the exact-arithmetic verification runs and the R3 exhibits.
Tier 0 throughout; this leaf holds no mint ids. Verification driver:
`tmp/resolve/resolve_checks.py` (exact integer/Fraction arithmetic throughout);
re-run command, from `tmp/resolve/`:

    ../attack_venv/bin/python resolve_checks.py --output out/resolve_checks.json

Notation as in `tmp/attack/MARGIN_LEMMAS.md` (all of it re-verified this step —
see `RESOLUTION.md`): `f(v) = (2v-1)/3`, steering gap `A(v)` (the six-entry
mod-9 table), base itinerary `x_{i+1} = (2^(a_i+1) x_i - 1)/3` with
`a_i = A(x_i)` and gap sum `S_i`, companion `y_i` likewise with gaps `ã_i` and
sum `Sã_i`, `y_0 = 4^l x_0`, `e_i = bitlen(y_i) - bitlen(x_i)`,
`d_i = y_i - 2^(e_i) x_i`, window `W_i = |d_i|/2^(e_i)`, ratio
`rho_i = W_i/x_i`, margin `M(x) = |x - 3*2^(bitlen(x)-2)|`,
`mu(x) = x/2^(bitlen(x)-1)`. "Branches agree at epoch i" means `x_i` and `y_i`
have the same deep/shallow type. Ledger identity (3) (Lemma B1b, re-verified):
on same-branch epochs `e_{i+1} = e_i + ã_i - a_i` and
`d_{i+1} = (2^(ã_i+1) d_i + 2^(e_{i+1}) - 1)/3`, with `d_0 = 0`, `e_0 = 2l`.

## Theorem R1 (unconditional window envelope)

Let `x_0` be any unit, `l >= 0`, `y_0 = 4^l x_0`, and suppose the branches
agree at epochs `0..j-1`. If `4^l x_0 > (3/2)^j - 1`, then

    |d_j| / y_j  <=  R_j  :=  4^l ((3/2)^j - 1) / (4^l x_0 - ((3/2)^j - 1)),

and, when `R_j < 1`,

    rho_j = W_j / x_j  <=  R_j / (1 - R_j).

No hypothesis is made on either gap word, on the sign of any `e_i`, or on any
statistical model. The bound is sharp: on the 3-adically pinned family of R3
below it is attained to relative accuracy `2.6e-6`.

**Proof.**

*Step 1 (drift telescope).* Induction on identity (3) gives, on the agreed
prefix,

    3^j d_j = sum_{i<j} 3^i (2^(e_{i+1}) - 1) * 2^((Sã_j - Sã_{i+1}) + (j-i-1)).   (T)

Base `j = 0`: empty sum, `d_0 = 0`. Step: multiply (T) at `j` by
`2^(ã_j + 1)` (which shifts every exponent `Sã_j - Sã_{i+1}` to
`Sã_{j+1} - Sã_{i+1}` and `j-i-1` to `j-i`) and add the new term
`3^j (2^(e_{j+1}) - 1)` from the recurrence; this is (T) at `j+1`.

*Step 2 (weight bound).* Divide each term of (T) by `2^(Sã_j + j)`; its
magnitude is `3^i |2^(e_{i+1}) - 1| * 2^(-Sã_{i+1}) / 2^(i+1)`. Since every
gap is nonnegative, `Sa_{i+1} >= 0`, and `e_{i+1} = e_0 + Sã_{i+1} - Sa_{i+1}`:

- if `e_{i+1} >= 1`: `|2^(e_{i+1}) - 1| * 2^(-Sã_{i+1}) < 2^(e_{i+1} - Sã_{i+1})
  = 2^(e_0 - Sa_{i+1}) <= 2^(e_0) = 4^l`;
- if `e_{i+1} <= 0`: `|2^(e_{i+1}) - 1| * 2^(-Sã_{i+1}) < 1 <= 4^l`.

Hence `|3^j d_j| <= 2^(Sã_j + j) * 4^l * sum_{i<j} (3/2)^i / 2
= 2^(Sã_j + j) * 4^l * ((3/2)^j - 1)`.

*Step 3 (state floor).* The companion telescopes identically with the
inhomogeneous term `-1` in place of `2^(e_{i+1}) - 1`:
`3^j y_j = 2^(Sã_j + j) y_0 - Σ_j` with
`Σ_j = sum_{i<j} 3^i 2^((Sã_j - Sã_{i+1}) + (j-i-1)) >= 0`, and by the same
weight computation `Σ_j <= 2^(Sã_j + j) ((3/2)^j - 1)`. Hence
`3^j y_j >= 2^(Sã_j + j) (y_0 - ((3/2)^j - 1)) > 0`.

*Step 4.* Divide Step 2 by Step 3: `|d_j|/y_j <= R_j`. For the ratio form,
`2^(e_j) x_j = y_j - d_j >= y_j (1 - |d_j|/y_j)`, so
`rho_j = |d_j| / (2^(e_j) x_j) <= R_j / (1 - R_j)`. QED

## Corollary R1-width (the door consequence — BRICK 1 discharged)

Let the first branch disagreement between the itineraries of `x_0` and
`4^l x_0` occur at epoch `j` with the companion still inside its stage window
(deficit `>= 0`), so `3^j <= 4^l x_0` and `(3/2)^j <= (4^l x_0)^g` with
`g = log_3(3/2) = 0.36907...`. By Lemma B2 (contrapositive) the disagreement
forces `M(x_j) <= W_j`, i.e. `|mu(x_j) - 3/2| <= rho_j * mu(x_j)`, and by
Theorem R1

    |mu(x_j) - 3/2|  <=  2 R_j / (1 - R_j),
    R_j <= 4^l (4^l x_0)^(g-1) / (1 - (4^l x_0)^(g-1)).

Numerically, for `l in {1, 2}` and `x_0 >= 2^20`:

    |mu(x_j) - 3/2|  <  6 * x_0^(-log_3 2)     (log_3 2 = 0.63093...),

so at the working floor `x_0 >= 2^60` every possible margin event lies within
`6 * 2^(-37.85) < 2^(-35)` of the cut `3/2`. **Consequently the door needs no
gap-word cap, no run/discrepancy lemma, and no statistical input at all: the
only remaining obligation is the archimedean avoidance statement (BRICK 2) at
window width `6 x_0^(-0.6309)` in place of the conjectured `C x_0^(-1)`.**
Both widths are exponentially small in `bitlen(x_0)`; nothing in the intended
consumption of BRICK 2 (which must in any case consume the floor or the rung
inventory — the exhibits at heads 137 and 11072 settled that) distinguishes
them qualitatively.

## Proposition R2 (exact event-center identity)

For any head `x_0` with base gap word `a_0..a_{j-1}`, gap sum `S_j`, and state
`x_j` (`beta = bitlen(x_j)`), let `c_j = 2^(S_j + j) x_0 - 3^j x_j >= 0` be the
base telescoping constant (`c_{i+1} = 2^(a_i+1) c_i + 3^i`, `c_0 = 0`). Then,
exactly,

    | 2^(S_j + j) x_0  -  (c_j + 3^(j+1) 2^(beta-2)) |  =  3^j M(x_j),

so a margin event at epoch `j` (i.e. `M(x_j) <= W_j`) places the head within

    |x_0 - theta| <= 3^j W_j / 2^(S_j + j),
    theta = (c_j + 3^(j+1) 2^(beta-2)) / 2^(S_j + j),

an explicit exponentially thin neighbourhood of the shifted 3-smooth rational
`theta`. **Proof.** `M(x_j) = |x_j - 3*2^(beta-2)|`; multiply by `3^j` and
substitute `3^j x_j = 2^(S_j+j) x_0 - c_j`. QED

Verified exactly on both exhibits of record (they are both `M = 1` events, so
the identity is as sharp as it can be):

- head 137, `l = 2`, epoch 6, word `[0,1,1,0,0,0]`, `S_6 = 2`, `c_6 = 809`,
  center `35801`, `|2^8 * 137 - 35801| = 729 = 3^6`, against `3^6 W_6 = 798.77`;
- head 11072, `l = 2`, epoch 10, word `[0,1,1,0,0,0,0,0,0,0]`, `S_10 = 2`,
  `c_10 = 60329`, center `45409961`, `|2^12 * 11072 - 45409961| = 59049 =
  3^10`, against `3^10 W_10 = 60148.24`.

Together with Corollary R1-width this states the door's remaining content at
head level: **an event is exactly a head lying `x_0^(-0.63)`-relatively close
to one of the explicit centers `theta`** — an effective inhomogeneous
approximation question on the terrain L260/L261 price, with L261's certified
convergents and L328's effective irrationality measure as the named carriers.

## R3 (the universal gap-word cap is FALSE — the conjectured route to BRICK 1 is dead)

Let `E(i) = i - S_i` (the running excess of gap-0 epochs over gap-2 and twice
gap-3 epochs; the quantity the staged door draft proposed to cap by a
deterministic `D`, with measured `D <= 11` over 2,998 family stages).

**Claim.** For every `r` there is a residue class mod `3^(r+1)` such that every
head in it opens its stage word with `r` consecutive gap-0 epochs; hence
`E(r) = r` and no universal cap `E(i) <= D` holds over unit heads — at any
bit length `>= ~1.585 r`, in particular at and above the working floor `2^60`.

**Proof sketch (candidate proof).** Gap 0 at state `v` iff `v mod 9 in {2, 8}`;
from residue 8 the three lifts mod 27 (8, 17, 26) map under `f` to successor
residues 5, 2, 8 mod 9 respectively — one lift continues the run. The map
`x mod 3^(m+1) -> f(x) mod 3^m` restricted to the three lifts of a legal class
is a bijection onto the three lifts of the image class (affine with linear
coefficient `2^(a+1)/3`, and `2^(a+1)` is a unit mod 3), so the digit-by-digit
lift never gets stuck: choose, at each depth, the lift whose successor residue
is 8 (or, at the last step, in {2, 8}). Every dyadic window `[2^(b-1), 2^b)`
with `2^(b-1) > 6 * 3^(r+1)` contains odd unit members of the class. QED
(sketch; the DP construction in `resolve_checks.py::engineer_zero_run_head` is
exactly this argument run forward, and its output is verified by running the
real stage machinery on the constructed head.)

**Exhibits (computational evidence, `out/resolve_checks.json`):**

| bitlen | pinned run r | max prefix E observed | head |
| --- | --- | --- | --- |
| 61 | 15 | **19** | 1152921504636813347... (61-bit odd unit) |
| 61 | 20 | **22** | 1152921517579527461... |
| 100 | 25 | **36** | 633825300114114702619775972399 |

All three run through the committed stage machinery (deficit invariant and
no-3-deep assertions live); the observed `E` even exceeds the pinned `r`
because the free tail continued upward. The same family kills any universal
constant `C` in `rho <= C/x_0`: measured `rho * x_0 = 76541.5` at
`(x0 = 6.34e29, l = 1, j = 29)` against the family-measured `C <= 56.11`, and
saturates Theorem R1's envelope to `0.9999974`. The cap and the constant are
**density facts about generic words, not theorems about unit heads**; R1 is
what remains true unconditionally, and it suffices for the door's reduction.

## Verification performed (all exact arithmetic, one driver)

- Stand-on checks: steering table re-derived from the legality rule alone;
  identity (3) + e-recurrence verified per-epoch on the head-137 exhibit
  (exact d-path `0, 21, 49, 43, 39, 293, 561`) and on 120 fresh high-floor
  pairs at `2^60` (2,677 epochs with an e-change, so differing steering is
  genuinely exercised); Lemma B2 negative control `(23, 97)` and adversarial
  sweep (13,332 pairs, slack > 0 always same-branch, every first divergence
  inside its window); stage facts on 480 stages across three families
  (deficit invariant, `3^(n-1) <= head`, exact telescoping bounds, (L) both
  sides).
- Theorem R1 checked exactly on **21,963 (head, l) pairs**: 120 high-floor,
  the full odd+even unit sweep to `2^14` (which recovers exactly the two
  recorded exhibits 137@6 and 11072@10 as its only first-divergence events,
  via an implementation independent of the attack's search driver), and the
  three engineered heads. Zero violations of either inequality; every observed
  event satisfies the R1-width corollary.
- Proposition R2 asserted as exact integer identities on both exhibits.

## Scoping

- No all-rung, H_Fa, L247, L248, or Collatz conclusion is claimed. R1 is an
  envelope on the ledger's window, not an avoidance statement; the door stays
  open pending BRICK 2.
- Twin: the envelope's weight bound is sign-insensitive (`|2^e - 1| <= max`),
  so an analogous bound would hold for the `(2v+1)/3` twin ledger — harmless,
  since a bound kills nothing. The sign-consuming content sits exactly where
  L321 demands it: the event centers `theta` are built from the `+1` drift
  terms (`c_j` accumulates `+3^i`; on the twin the accumulation is `-3^i` and
  every center moves), so no event conclusion transports.
- Ghost: nothing here is a divergence-only claim; L34 is outside every
  conclusion. No almost-all-to-all inference is made.
- Carriers cited, never re-proved: L247's stage invariant (deficit) for the
  window length, L260/L261 (tier 2) as the priced terrain of BRICK 2, L328
  (tier 1) as its effective input, L265's cap vocabulary only to name what R3
  refutes. Nothing extends any certified ladder.

## Proposed homes

- Theorem R1 + Corollary R1-width + Proposition R2 + R3: mint-grade candidate
  for the parent (`main.collatz.g2p`) — this leaf holds no mint ids. Statement
  exact in this file; runnable check `resolve_checks.py` beside it.
- The door page update that consumes them: the amended
  `margin_events__index.md` in this directory (supersedes the CONVERGE-staged
  draft's "two obligations" section; diff summary in `README.md`).
