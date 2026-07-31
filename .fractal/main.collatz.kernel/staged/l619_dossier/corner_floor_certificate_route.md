# L619 corner-floor certificate: the kernel route, decided (RESOLVE 70.6, Tier 0)

Addendum to ATTACK's `l619_preflight.md` (sequencing dossier for 70.7) and
CONVERGE's §4a confirmation. Author-recorded; no proof attempted in Lean;
rung: **computational evidence** for the route facts below, plus prose
judgment on the route choice.

## Standing

The preflight names one obligation as the lift's only genuinely hard missing
certificate:

    floor( 3^K / (2^A - 3^K) ) = t_0 = 11235001691093021257301,   and
    Delta = 2^A - 3^K > 0,
    K = 205632218873398596256,  A = 325919355854421968365.

`2^A` and `3^K` are not constructible (~3.3e20 bits). CONVERGE's §4a
confirmed the pinned value at 120 dps (float evidence) and suggested "a
rational sandwich from a continued-fraction convergent of log2(3)". This
addendum sharpens that in both directions: the CF/power-comparison version
of the suggestion is provably infeasible, and a series-sandwich version is
demonstrated end-to-end in exact rational arithmetic.

## The exact reduction (no approximation, all steps reversible)

With `d := A·ln2 − K·ln3` (natural-log scale):

    Delta > 0                 ⟺  d > 0                        (CERT-POS)
    t_0 < T                   ⟺  t_0·2^A < (t_0+1)·3^K
                              ⟺  d < ln(1 + 1/t_0)            (CERT-HI)
    T < t_0 + 1               ⟺  (t_0+2)·3^K < (t_0+1)·2^A
                              ⟺  ln(1 + 1/(t_0+1)) < d        (CERT-LO)

and `u − u²/2 < ln(1+u) < u` for `0 < u < 1` reduces both sides to exact
rational comparisons once `ln2` and `ln3` carry exact rational brackets.
Note this certifies `t_0 < T` STRICTLY — exactly the strictness the row's
cap argument (`T > t_0`) consumes.

## FEASIBLE: the series-sandwich certificate (demonstrated)

`ln 2 = 2·atanh(1/3)`, `ln 3 = 2·atanh(1/2)`; partial sums are rational and
the Lagrange tail is explicit:
`0 < R_N < 2x^{2N+1}/((2N+1)(1−x²))`. With 80 terms (ln2) + 130 terms (ln3)
the brackets are ~1e-79/1e-81 wide; the combined `d`-bracket is ~1e-59 wide
against certificate margins of ~1e-46 (LO) and ~1e-45 (HI) — **thirteen
orders of headroom**. All three CERTs hold by exact `fractions.Fraction`
comparisons; no float enters any certified inequality.

    Demo + printed verdicts:  tmp/resolve/scratch/l619_cert_route_demo.py
                              (sha256 8da0248e9edef4897783adb09677ffa28491cb
                               8c7ad9c81271d66d06a70e2950)
    Log:                      tmp/resolve/scratch/l619_cert_route_demo.log
    Re-run:                   python3 tmp/resolve/scratch/l619_cert_route_demo.py

Kernel shape this dictates (both variants are ordinary Mathlib work, no new
mathematics): rational partial sums evaluated by `norm_num` (numerators of a
couple hundred digits — well inside kernel range), plus ONE series-remainder
lemma, either

- (a) an `artanh`/`log` partial-sum bound (if Mathlib's
  `Real.artanh`/`Real.log` surface offers one usable directly), or
- (b) the `Real.exp` route needing no series lemma at all beyond Mathlib's
  existing `Real.exp_bound`: certify `ln 2 ∈ (a, b)` via
  `exp(a) < 2 < exp(b)` with Taylor partial sums at rational arguments, same
  for `ln 3`. Everything else is `norm_num`.

Expected size: one support module (~150–300 lines) discharging the four
rational-bracket lemmas + the three CERT inequalities. This de-risks the
preflight's highest-priced obligation substantially; the `$290–450` band was
priced with this certificate as the dominant risk.

## INFEASIBLE: the power-comparison route (exactly, not heuristically)

The needed accuracy on `log2 3` for the tight side is ~1e-66. From the
certified rational bracket itself, the shared-CF-prefix of the two bracket
endpoints yields 81 certified continued-fraction terms of `log2 3` (first
twelve: `[1;1,1,2,2,3,1,5,2,23,2,2,…]`, matching the classical expansion).
The **first convergent within 1e-66 has**

    q = 579599851728429398674948200821366  (~5.8e32)

so certifying `p/q < log2 3` by the integer comparison `2^p vs 3^q` means
constructing integers of ~1e32 bits (~1e29 kB). No machine does this. Any
power-comparison certificate at this precision is dead on arrival; the
series sandwich is the route.

## What remains open (unchanged by this addendum)

This decides HOW to certify the corner floor; it does not touch the
preflight's other obligations (the general tail lemma, the prefix/budget
machinery, module graph, and the fence). The corner-floor certificate
itself remains **unproved in Lean** — this addendum reduces its risk from
"open research question" to "sized engineering task with a demonstrated
numeric core".
