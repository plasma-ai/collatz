---
name: wall/foundations/L44_obstruction_stratification/evidence
desc: |
  Machine evidence for L44: the affine and orbit identities as
  exact rationals, the sign dichotomy and germ closure exhaustively
  over golden-mean words, the block-stratum count, the exact
  Beatty-floor Sturmian generator with the all-window discrepancy
  sweep and the v=1 frequency bracket at log2(4/3), the alphabet
  boxes, the crash witness (100)^inf, cylinder tightness mod
  2^(E+1), and the congruence-lifted shadow integer inside the
  exact linear envelopes.
tags: []
sources: []
created: 2026-07-23T20:34:23Z
updated: 2026-07-23T20:34:23Z
---

# wall/foundations/L44_obstruction_stratification/evidence

[[wall/foundations/L44_obstruction_stratification/_index|..]]

[[wall/foundations/L44_obstruction_stratification/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.2 s, full ~1 s): the affine-pass and orbit
identities exact over golden-mean words, the sign dichotomy and germ closure
exhaustively to length 18, the binom(2m, m) block stratum with its exponential
bound to m = 300, the exact Beatty-floor Sturmian prefix with the all-window
|D| < 1 sweep and the v = 1 frequency bracket at log2(4/3), the alphabet-box
boundaries, the crash witness (100)^inf, cylinder tightness mod 2^(E+1), and
the congruence-lifted shadow integer verified inside the exact envelopes.

***

`main.py` (exact integer and Fraction arithmetic, deterministic,
exit 0 = green; `--quick` ~0.2 s, full ~1 s) checks, in order: the
affine-pass data (A_w recursion against the per-term formula) and
the orbit identity x_p = M_p (x_0 + S_p/3) at every step over all
golden-mean words to length 10 with two initial points (quick 8);
the sign dichotomy of (i) exhaustively over all cyclically
admissible golden-mean words with k >= 1 to length 18 (quick 12) —
odd denominator, fixed-point equation, itinerary = w^inf over two
periods by 2-adic parities, and sign iff expanding iff 6^k > 2^p;
germ closure (ii) exhaustively over all expanding golden-mean words
to length 18 (quick 12), each closing within 5 letters to a
negative periodic point whose itinerary begins with w; the block
stratum (iii) — binom(2m, m) distinct negative points at m <= 4 by
enumeration and the exponential bound binom(2m, m)(2m+1) >= 4^m to
m = 300; the Sturmian prefix (iv) to L = 800 (quick 300) by exact
Beatty-floor power comparisons — golden-mean, gaps in {2, 3}, no
factor 10101, and EVERY window |D| < 1 in exact integer form; the
marginal v = 1 share within 1/64 of log2(4/3) by a two-sided
integer power certificate; the alphabet-box boundaries of (v)(C) at
W = 1, 2 with the interior t <= 2 box; the crash witness (100)^inf
(window D <= 1 - alpha, prefix multiplier < 6^{-20} by m = 230,
v = 2 identically, realized by n_0 = 1); cylinder tightness (iii)
exhaustively at depth 10 (quick 8) — exactly one residue class mod
2^{E+1} realizes each word; and the shadow integer, lifted fresh
by congruences (41 digits at depth 220; quick 120) and verified by
direct simulation inside the exact W = 1 envelopes
(n + k_p/3)/6 <= x_p <= 6 (n + k_p/3) at every step. The
regime-trichotomy statements over infinite itineraries are
warranted by the proof; the checks pin every finite ingredient and
every exact constant they stand on.
