---
name: spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/mahler_genre_no_escape_strip
desc: |
  The Mahler genre has no threshold (candidate proof, tier 0, own
  chain): for every integer Mahler grammar H = P + c H(x^s) with s >= 2
  whose solution is not a rational function, the 2-adic one-point pinch
  at q = (2/3)^D closes -- the achievable ratio (vanishing order x s) /
  (cleared 3-denominator degree) rises to the ceiling 2 as the
  auxiliary degree grows, and 2 > log_2 3 unconditionally. So the
  theta genre's ESCAPE STRIP (h/c <= theta* = 0.2375013...) has NO
  analogue here: no schedule inside the genre escapes for margin
  reasons. Consequence for the door: the obstruction to widening the
  digit-forcing family is not the two-completion count at all -- it is
  the COLLAPSE step, whether a schedule's zero-exponent grammar is a
  Mahler grammar, which is schedule-decidable. Reframes the plan's
  named crux as dissolved.
tags: []
sources: []
status: open
created: 2026-07-31T21:55:48Z
updated: 2026-07-31T21:55:48Z
---

# spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/mahler_genre_no_escape_strip

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/mahler_genre_no_escape_strip/evidence/_index|evidence/]]: The NT lead's own runnable check (stdlib-only, disjoint from the
sibling family's battery): certificates; the closing-L grid under the
exact 485/306 bracketing; the Pade engine end-to-end on four general
grammars (s = 3, s = 4, negative c included) with constructed pairs,
ord >= L+M+1, cleared integrality, and exact valuations; the H_g
zero-run evidence at finite scope; and a rebuilt mutation control
naming the non-rationality hypothesis as load-bearing.

***

**Status: open lead (tier 0 throughout; candidate proof awaiting independent
adversarial audit).** Not a claim of record; no novelty or priority assertion.

## The statement

> **THEOREM NT (candidate).** Let `s >= 2` and `c != 0` be integers, let
> `P in Z[x]` be nonzero with `P(0) = 0`, and let `H` be the formal solution of
>
>     H(x) = P(x) + c·H(x^s),   i.e.   H = sum_{m>=0} c^m P(x^{s^m}) ,
>
> and suppose `H` is not a rational function. Then for every `D >= 1` and
> `q = (2/3)^D`, the 2-adic value `H(q)` is irrational.

## Proof

Write `p = deg P`. For `L >= 0` put `M = L + floor(p/s)`, so `Ms <= Ls + p`.
The conditions "`deg B <= L`, `deg A <= M`, and `BH - A` vanishes in degrees
`0..L+M`" form `L+M+1` linear equations in `L+M+2` unknowns over `Q`, so a
nonzero solution exists; clearing denominators makes `B, A in Z[x]`. Put
`R = BH - A`. Then `R != 0`, since `R = 0` would make `H = A/B` a rational
function; and `B != 0`, since `B = 0` would leave `R = -A` of order at most
`M < L+M+1` — yet the system forces `R` to vanish through degree `L+M`, so
`A = 0` and the solution would be trivial. Let `omega = ord R >= L+M+1` and
let `r` be `R`'s leading coefficient.

Suppose `H(q) = a/b` in `Q_2` with `a, b` integers, `b != 0`. Iterating the
functional equation, `H(q) = U_n + c^n H(q_n)` with `q_n = q^{s^n}` and
`U_n = sum_{j<n} c^j P(q^{s^j})`, whose largest `q`-exponent is `p·s^{n-1}`.
Rearranging,

    c^n R(q_n) = B(q_n)H(q) - {B(q_n)U_n + c^n A(q_n)} .

The `q`-exponents present are `<= L·s^n` in `B(q_n)`, `<= M·s^n` in `A(q_n)`,
and `<= L·s^n + p·s^{n-1}` in `B(q_n)U_n`; with `M` chosen as above the
maximum is `E_n = s^{n-1}(Ls + p)`. So

    N_n := 3^{D E_n}{a B(q_n) - b B(q_n)U_n - b c^n A(q_n)}
         = b·3^{D E_n}·c^n·R(q_n)

is an integer, nonzero because `R(q_n) != 0` (the least-valuation term of
`R(q_n)` is the leading one once `D s^n` exceeds `v_2(r)`, which holds for all
large `n`) and `b != 0`. Since `3^{D E_n}` is odd,

    v_2(N_n) = v_2(b) + n·v_2(c) + v_2(r) + omega·D·s^n
        for every n with D·s^n > v_2(r)

(`R`'s coefficients are integers, so for `j > omega` the term valuation
`v_2(r_j) + j·D·s^n` exceeds `v_2(r) + omega·D·s^n` as soon as
`D·s^n > v_2(r)`; the contradiction below uses only large `n`).

At the real place `0 < q_n < 1`, so `|B(q_n)|` and `|A(q_n)|` are bounded by
their coefficient sums and the finite positive partial sums `U_n` are bounded
by the convergent real series `sum_m |c|^m |P|(q^{s^m})`; hence
`|N_n| <= C(a,b,D)·|c|^n·3^{D E_n}`. Only finite rationals and the integers
`a, b` are bounded at the real place; no 2-adic series value is identified with
a real sum. Then `v_2(N) <= log_2|N|` gives

    s^{n-1}·D·[omega·s - (Ls+p)log_2 3] <= const + n(log_2|c| - v_2(c)) .

The right side is `O(n)` (and `log_2|c| >= v_2(c)`, so it is nonnegative). The
left side is unbounded as soon as `omega·s > (Ls+p)log_2 3`. Since
`omega >= 2L+1`,

    omega·s / (Ls+p)  ->  2   as L -> infinity ,

and `2 > log_2 3`, so some finite `L` satisfies the inequality. Contradiction.
[]

## Why this is the door's frontier fact

**The theta genre has a threshold; this genre does not.** The banked ramp lead
([[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]])
records `theta* = 0.2375013...` and a named **ESCAPE STRIP**
`1 <= h, h/c <= theta*` where its instrument does not reach — the exact shape
of a two-completion count that can fail. THEOREM NT says the Mahler genre has
no analogue: the ratio ceiling is `2`, uniformly above `log_2 3`, so **no
schedule inside the genre escapes for margin reasons.**

**The named crux dissolves.** The iteration's plan priced "the weighted versus
naive two-point count" as the technical crux, and named an exact
schedule-decidable two-point threshold — a Mahler analogue of `theta*` — as
the fallback product. Neither exists: the exact Collatz coefficient
combination is **one** Mahler value, and one point has no threshold. What the
plan expected to be a boundary is not a boundary.

**Where the real obstruction moves.** After NT, widening the digit-forcing
family is not a margin question at all; it is the **collapse** question:

> Does a given parity schedule's zero-exponent grammar close under a finite
> integer Mahler grammar `H = P + c·H(x^s)`?

That is checkable on a schedule without computing the packet — the criterion
form the door's bar demands of an obstruction verdict. Recorded status:

- **Closes:** the doubled-pair ladder at every constant gap
  (`W_{D,g}`, THEOREM W on the
  [[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class/_index|doubling_ladder_mahler_class]]
  lead) — exponent pairs `3·2^m, 4·2^m` at one modulus `q = (2/3)^D`.
- **Does not obviously close:** the tower word `w*` (geometric-cascade
  blocks) — its exponent schedule is the door's named target and is untouched
  here. This is the precise next question, and it is now a question about
  grammar rather than about margin.
- **Breaks the grammar:** non-constant gaps. The general-gap seed identity
  `nu(w) = -1 - sum_i (2^{g_i}-1)2^{z_i}3^{-S_i}` holds for arbitrary `g_i`, but
  the collapse needs the `(2^{g_i}-1)` factors schedule-uniform; growing gaps
  destroy that uniformity — the same place the theta genre needed its
  two-value extension.

## Scope and fences

Consumes nothing beyond L601's seed series (tier 0, at that standing) and
L577's positional criteria (tier 1) for the family statements it cites; NT
itself consumes no corpus row and no published theorem. No class-wide `x̂`
estimate (LEMMA R fence), no size retreat (ghost fence — valuations and
heights only), no measure-to-pointwise step (census fence). NT is an
**instrument-reach** statement: it bounds what this genre of instrument can
close, and it does not by itself force a single digit on any word outside the
families that collapse.

## Machine evidence

`evidence/main.py` is this lead's own runnable check, disjoint from the
sibling family's battery: it verifies the `2 > log_2 3` and `485/306`
bracketing certificates; the closing-`L` grid over `s in {2,3,4}` and
`deg P in {2,3,4,6}` (some `L <= 2` closes every cell, with limit ratio `2`);
the Padé engine end-to-end on four general grammars (`s = 3`, `s = 4`,
negative `c` included) with constructed pairs of order `>= L+M+1`, cleared
integrality at `E_n = s^{n-1}(Ls+p)`, and exact valuations; the
non-rationality hypothesis for the family's own `H_g` — its coefficient
support has record zero-runs `0,1,3,7,15,31,63,...` growing without bound
while infinitely many coefficients are nonzero, so no finite-order linear
recurrence can hold (for the recurrence reading: if `B(0) = 0` write
`B = x^k·B~` with `B~(0) != 0`; then `x^k | A` since `BH = A` has order
`>= k`, and the forward recurrence with `B~(0) != 0` shows a zero-run of
length `deg B~` past `deg A - k` forces all later coefficients to vanish —
so unbounded zero-runs with infinitely many nonzero coefficients rule out
every rational form); and a rebuilt mutation control (`P = x - c·x^s`
telescopes to the RATIONAL `H = x`, naming the non-rationality hypothesis as
load-bearing).

## Posed sub-problem

Fresh-context, non-author verification, with priority on (i) the Padé
existence-and-nonvanishing step at general `L` (the Siegel-lemma count and the
`B != 0` case), (ii) the `n·v_2(c)` versus `n·log_2|c|` bookkeeping, and
(iii) whether `q = 2^alpha/3^beta` with `alpha != beta` needs the extra
hypothesis `4^alpha > 3^beta` (the proof as written uses `alpha = beta = D`,
where the condition is automatic).

## Literature standing

Novelty unresolved and **no claim made**. p-adic Mahler-value transcendence is
an established subject — Nishioka, *Mahler Functions and Transcendence*, LNM
1631, is the reference frame recorded on the sibling lead — and a statement of
this flavour may well be in print in greater generality. The proof is written
self-contained so that its validity does not rest on that question. No primary
source is consumed.
