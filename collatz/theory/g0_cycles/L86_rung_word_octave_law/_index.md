---
name: theory/g0_cycles/L86_rung_word_octave_law
desc: |
  L86 (rung-word octave law): at every ladder rung (n, k), k >= 2,
  the odd elements of the characteristic Sturmian word's rational
  T-cycle form the uniform log2 grid {m/k} perturbed pointwise by
  at most delta(k); x_min and x_max are pinned to x*/(2 ln 2) and
  x*/ln 2 with explicit certified error factors, the octave ratio
  tends to 2, and the all-odd-elements floor test against
  x* = 2 ln 2 B follows with two-sided thresholds. Says nothing
  about other parity words or integer cycles. Proved.
tags: []
sources: []
id: L86
statement: |
  Let (n, k) be a ladder rung with k >= 2 (L46 parametrization:
  n = n_min(k), margin delta = n - k log2 3 in (0, 1), delta_nat =
  delta ln 2, D = 2^n - 3^k, x* = k/(3 delta_nat), tau = 2^delta - 1
  = D/3^k exactly), and x_0, ..., x_{k-1} the odd elements of the
  rung word's rational cycle under the shortcut map T (the
  characteristic Sturmian parity word of slope n/k, realized per
  L6), ordered from the word's base rotation, with extremes x_min,
  x_max. (i) Exact log grid: u_i - u_0 = m_i/k - (i/k) delta + E_i
  with m_i = i n mod k a bijection of {0, ..., k-1} (gcd(n, k) = 1
  at every rung) and 0 = E_0 <= ... <= E_k = delta; every log
  position sits within delta of the uniform grid {m/k}. (ii)
  x_min in [x_0 2^-delta, x_0]; x_max in [x_0 2^{(k-1)/k - delta},
  x_0 2^{(k-1)/k + delta}]; octave ratio x_max/x_min in
  [2^{1 - 1/k - delta}, 2^{1 - 1/k + 2 delta}]. (iii) If tau < 2
  (automatic), x_0 in [x*/(2 ln 2) 2^-delta (1 - tau/2),
  x*/(2 ln 2) 2^delta / (1 - ln 2/(2k))]. (iv) Four octave bounds
  against the flat ideal: x_min >= x*/(2 ln 2) 2^{-2 delta}
  (1 - tau/2), x_min <= x*/(2 ln 2) 2^delta / (1 - ln 2/(2k)),
  x_max <= x*/ln 2 2^{2 delta - 1/k} / (1 - ln 2/(2k)), x_max >=
  x*/ln 2 2^{-2 delta - 1/k} (1 - tau/2). (v) Along the ladder,
  x_min/x* -> 1/(2 ln 2), x_max/x* -> 1/ln 2, x_max/x_min -> 2.
  (vi) Floor corollary: for B > 0, if x* >= 2 ln 2 B 2^{2 delta} /
  (1 - tau/2) then every odd element exceeds B; if x* < 2 ln 2 B
  2^-delta (1 - ln 2/(2k)) then some odd element (x_0) is below B;
  both thresholds converge to 2 ln 2 B. Non-claim: no grid-ordering
  statement (k delta > 1 occurs, first at k = 29). Scope: the rung
  word's rational cycle only -- nothing about other parity words at
  (n, k) or integer cycles. [map: shortcut T; rational ladder-rung
  cycle model, scope in-statement]
status: proved
tier: 1
depends_on: [L6]
created: 2026-07-23T17:40:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L86_rung_word_octave_law

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L86_rung_word_octave_law/_proof|_proof]]: Proof of L86: the exact log-grid identity for the odd elements of
the rung-word rational cycle (prefix sums are floors, the
full-sweep bijection, the monotone correction with closure value
delta), the circularity-free per-term bound via the closure sum,
the element-sum and grid-sum enclosures, and their assembly into
the octave and absolute-location bounds with the floor corollary.

[[theory/g0_cycles/L86_rung_word_octave_law/evidence/_index|evidence/]]: Machine evidence for L86: the certified ladder from the log2(3)
enclosure, the rung word and exact odd-orbit scan (parity,
closure, m_i bijection, unimodular certificate), the exact
element identity at selected rungs, inequalities (ii)-(iv) as
strict rational comparisons on the safe side of certified
enclosures at every ladder rung k <= 10^5 (--quick: k <= 2000),
the k = 29 non-claim guard, and the x_min = x_0 observation.
Exit 0 = green; ~0.15 s quick, ~5.5 s full.

***

**Significance.** This is the reality-check theorem for the rung
vocabulary of [[theory/g0_cycles/L46_records_are_rungs/_index|L46]]: it
takes the one canonical rational cycle that each ladder rung carries
— the cycle of the characteristic Sturmian parity word of slope
n/k — and proves its geometry is completely rigid. The k odd
elements occupy, in log2 coordinates, the uniform grid
{0, 1/k, ..., (k-1)/k} up to a pointwise perturbation of at most the
margin delta(k), which vanishes along the ladder: rung-word cycles
fill exactly one octave in the limit, with the smallest element
pinned to x*/(2 ln 2) and the largest to x*/ln 2 by explicit
two-sided error factors that are exact rationals in the rung
integers (tau = D/3^k) times elementary corrections. Part (vi) turns
this into a clean quantitative floor test — all odd elements clear a
floor B exactly when x* clears 2 ln 2 B, up to converging
thresholds — sharpening the bare x*-vs-B comparison by the factor
2 ln 2 for this word class. The proof's one non-obvious move is S5:
bounding every per-element correction 1/(3 x_l) by tau BEFORE any
element bound exists, by taking the closure sum first — this breaks
the apparent circularity between x_min and the correction terms, and
is what makes every error factor rung-data-only.

**Scope honesty.** The claim quantifies over ladder rungs directly
and analyzes ONE parity word per rung: the characteristic Sturmian
word. It says nothing about the other parity words at the same
(n, k), nothing about integer cycles, and nothing about which word
class extremizes anything. The cycles are exact rational fixture
objects realized by [[theory/g0_cycles/L6_cycle_algebra_package/_index|L6's
cycle algebra package]] (its part (iii) realization theorem is the sole
load-bearing citation; the rung
parametrization from L46 is used as vocabulary and classical
continued-fraction identities only, and the one arithmetic fact the
proof needs from that layer, gcd(n, k) = 1, is re-proved here in
S2). An explicit non-claim: no ordering statement between elements
at adjacent grid points is made — k delta > 1 does occur, first at
rung k = 29 (k delta = 1.04653689..., certified), so the element
multiset is grid-CLOSE but not provably grid-ORDERED.

**Observed, not claimed (open).** On the full 35-rung sweep
k <= 10^5, x_min = x_0 EXACTLY at every rung: the word's base
rotation is the orbit minimum, even at k = 29 where k delta > 1
makes the crude bound u_i - u_0 >= 1/k - delta inconclusive.
Empirically the perturbations E_i - (i/k) delta hug 0 rather than
the worst-case +-delta; a proof would need finer control of E_i
than part (i) provides. Proving it would upgrade (ii) to
x_min = x_0 and sharpen the (iv) bounds by one factor of 2^delta.

**How to verify.** Run `evidence/main.py` (~0.15 s --quick, ~5.5 s
full). It re-derives the ladder from a certified log2(3) enclosure,
sweeps every ladder rung with 2 <= k <= 10^5 (35 rungs; --quick:
k <= 2000, 12 rungs), and at each rung scans the exact odd orbit
(stepwise odd positivity, closure), checks the word structure (S1),
the bijection and unimodular certificate (S2), the exact element
identity (S3) at every index for k in {3, 5, 17, 29, 971} with a
stride-500 sample at k = 15601, and certifies inequalities
(ii)-(iv) as strict rational comparisons on the safe side of
certified enclosures — 2^{+-delta} and tau are exact rationals, so
only log2(3), ln 2, and 2^{-1/k} need enclosures. The k = 29
non-claim guard and the x_min = x_0 observation are checked
explicitly.

**Standing.** Proved. The registry statement and the source proof
agree; the one reconciliation to record is dependency honesty: the
proof's only load-bearing citation is the L6 realization — the
ladder-rung vocabulary is shared with L46 but no novel L46 theorem
(records = rungs, threshold propagation, the conditional
certificate) enters, so the sweep description "every ladder rung
k <= 10^5" is self-contained here. The open sharpening is the
x_min = x_0 observation above; nothing downstream in this cluster
consumes it.
Holding at tier 1: an independent fresh-context refutation review -- a
fully independent pipeline (own theta enclosure, CF ladder, closed-form
R_k realization, exact k-th-power legs to k <= 971) and a rotation probe
confirming the base-point qualifier has teeth -- failed to refute the
claim. No record of that verification (revision, scope, verdict) is
retained in this repository; the tier rests on this card's assertion
until a record is filed under `evidence/verify/` or the tier is
revised.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the rung-and-counting stratum: the octave law pinning rung-word
rational cycles to a log-grid, with the two-sided all-odd-elements
floor test it supports]].

## Roadmap

- [x] Proved at every ladder rung k >= 2; machine evidence green on all
  35 rungs k <= 10^5, strict rational comparisons on the safe side of
  certified enclosures.
- [x] Holding at tier 1: an independent fresh-context refutation
  review (a fully independent pipeline, a rotation probe confirming
  the base-point qualifier) failed to refute.
- [x] The k = 29 non-claim guarded explicitly: the element multiset is
  grid-close but not provably grid-ordered.
- [ ] The x_min = x_0 sharpening: observed exactly at every swept rung
  but not claimed; a proof needs finer control of E_i than part (i)
  provides, and would upgrade (ii) to x_min = x_0 and sharpen the (iv)
  bounds by one factor of 2^delta.

**Next:**

1. Control the perturbations E_i - (i/k) delta directly (empirically
   they hug 0 rather than the worst-case +-delta) to prove
   x_min = x_0 — the card's one named sharpening; nothing downstream
   consumes it, so it ranks as polish, not path.
