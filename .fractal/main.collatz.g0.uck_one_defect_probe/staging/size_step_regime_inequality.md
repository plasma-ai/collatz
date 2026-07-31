# Draft: the size step's regime inequality (m-free)

Tier 0, author-recorded. Drafted by CONVERGE at 33.1 as route-page material
for `one_defect_uck_rung`; extended by RESOLVE at 33.1 (the addendum at the
end: the negative-conductor m-bound closing the m-story, the rotation
transport made explicit, and the frontier citation now verified). The route
page is ground, so placement is the parent's. This copy supersedes
`tmp/converge/promote/size_step_regime_inequality.md` (identical up to the
addendum and this header).

## What this supplies

The route's posed sub-problem names the battery as five target shapes and asks
for "regime-cover conditions as inequalities in the cell data, L328-closable
for large cells, finite exact scans at failures". The `K <= 60` census
tabulates which step decides which configuration but states no inequality for
any step. This supplies step 1's, in the cell data and the two circuit
conductors, **uniform in `m`** — and records exactly which part of the
architecture's expectation it does not meet.

## Setup

One-defect family as on the route page: `m >= 2` circuits, `m-1` identical
`C = (k, h)`, one defective `C' = (k', h') = (k+kappa, h+eta)`,
`(k', h') != (k, h)`, cell `K = (m-1)k + k'`, `A = K + (m-1)h + h'`,
`Delta = 2^A - 3^K > 0`. Blocks of the displayed rotation are `(l_c, g_c)`
with `t_b = l_1 + ... + l_b`, `H_b = g_1 + ... + g_b`, `e_b = t_b + H_{b-1}`.
Each block carries its own **circuit conductor** `D_c = 2^{l_c+g_c} - 3^{l_c}`;
for the repeated circuit this is the route's `D(C) = 2^{k+h} - 3^k`.

Fix the rotation carrying a maximum-excess block last, `H = g_m = max(h, h')`
— the same rotation the infinite-tail lemma uses.

## The exact sufficient condition

From the route's positive block identity
`P = rho + Delta = SUM_b 2^{e_b}(2^{g_b}-1) 3^{K-t_b}`, whose last term is
`2^{A-H}(2^H - 1) = 2^A - 2^{A-H}`:

    rho = P - Delta = 3^K - 2^{A-H} + Head,
    Head = SUM_{b<m} 2^{e_b}(2^{g_b}-1) 3^{K-t_b}.

Bound `2^{g_b} - 1 < 2^{g_b}` and drop `-2^{A-H} < 0`:

    rho < 3^K + V,      V := SUM_{b<m} 2^{e_b+g_b} 3^{K-t_b}.

**Statement (S1).** If `3^K + V <= 2 Delta` then `0 < rho < 2 Delta`, hence
`rho/Delta` lies strictly in `(0,1)` or `(1,2)` and `Delta` does not divide
`rho` — the size step's conclusion.

The size step as run also requires `rho != Delta`. That clause needs an
argument rather than a check: `rho = Delta` says the fixed point is `n = 1`,
i.e. the word traverses the trivial cycle, which forces the word to be a
power of the single letter `(2)` and is excluded by primitivity for `K >= 2`.

## The m-free form

`V` telescopes. With `r_c := 3^{l_c}/2^{l_c+g_c} = 3^{l_c}/(3^{l_c} + D_c)`,

    v_b := 2^{e_b+g_b} 3^{K-t_b} = 2^A * PROD_{c>b} r_c,

because `PROD_{c>b} r_c = 3^{K-t_b} / 2^{A-e_b-g_b}`. Every block but one is
`C`, so when `D(C) > 0` — equivalently `r_C < 1` — the geometric sum
converges and its bound loses every trace of `m`:

- `h' >= h` (the defect block is last):
      `V < 2^A * r_{C'} / (1 - r_C)`
- `h' < h` (a normal block is last; the defect sits at position `m-1`,
  or `1` when `m = 2`):
      `V < 2^A * ( r_C + r_{C'} * r_C / (1 - r_C) )`

Cleared of denominators using `1 - r_C = D(C)/2^{k+h}`, with `D := D(C) > 0`
and `N := 2^{k+h}`:

**Statement (S2), the m-free regime inequality.** If `D(C) > 0` and either

    (A)  h' >= h  and
         3^K * 2^{k'+h'} * D  +  2^A * 3^{k'} * N
             <=  2 * Delta * 2^{k'+h'} * D

    (B)  h' <  h  and
         3^K * N * 2^{k'+h'} * D
           +  2^A * ( 3^k * 2^{k'+h'} * D  +  3^{k'} * 3^k * N )
             <=  2 * Delta * N * 2^{k'+h'} * D

holds, then the size step's conclusion holds: `Delta` does not divide
`rho(w')`. No `m` occurs in either inequality; the dependence is on the cell
`(K, A, Delta)` and the two circuits `(k,h)`, `(k',h')` only.

Structurally: `D(C) > 0` is what makes the head sum geometric, and the
defect block's own conductor sign controls `r_{C'}` — `r_{C'} > 1` exactly
when `D(C') < 0`, which is the obstruction to (A) and (B) biting.

## Machine state (tier 0, exact integers)

Soundness is the load-bearing property, and it is checked, never argued: a
certification of a configuration whose carry lies outside `(0, 2 Delta)` is a
hard failure. Fit range `K = 2..26`, then the definitions frozen and applied
to a **held-out** range `K = 27..40`:

| range | tuples | size step fires | S1 certifies | S1 unsound | S2 certifies (`D(C)>0`) | S2 unsound |
|---|---:|---:|---:|---:|---:|---:|
| `K=2..26` (fit) | 906,067 | 893,616 | 892,666 (99.894%) | 0 | 838,415 (99.741%) | 0 |
| `K=27..40` (held out) | 4,799,143 | 4,725,432 | 4,723,957 (99.969%) | 0 | 4,460,389 (99.911%) | 0 |

S2's share of the size step's firings is flat in `m` — 99.51% at `m=2`,
99.8–99.9% across `m = 3..25`, 100% at `m = 26` — which is what an `m`-free
bound must look like and is the reason to believe the `m` really did cancel
rather than hide.

## What this does not do

- It does not close the route's all-`K` theorem. It certifies the step that
  decides ~98.7% of the census, not the residue-location steps (3-adic pin,
  2-adic pin, CRT join, head/pair fold), and it says nothing at `D(C) <= 0`.
- **`delta` is not the regime coordinate.** The natural reading of the
  architecture's "L328-closable for large cells" — that `delta = A - K log2 3`
  separates the size regime from the p-adic regime — is false. Measured
  exactly at `K <= 30`, configurations surviving the size step occur at
  `floor(delta)` from 0 out to 102, with no threshold. L328 bounds `delta`
  below and so bounds the `3^K/Delta` term, but the term that actually
  decides the split is the conductor ratio `r_{C'}/(1-r_C)`, which L328 does
  not see. Any large-cell closure built on this step must control the
  conductors, not only the cell.
- The exclusion of `rho = Delta` leans on primitivity, which is checked
  literally in the evidence probe but is stated here as an argument.

## Addendum: the complementary stratum closes the m-story

Tier 0, author-recorded (the RESOLVE extension named in the header);
verified by walk and by exact machine check
(`m_bound_negative_conductor.py` beside this file; output
`m_bound_k2_40.json`).

**Statement (S3), the negative-conductor m-bound.** Fix circuits
`C = (k,h)`, `C' = (k',h')` with `k, k', h, h' >= 1`. If `D(C) < 0`, then
`Delta > 0` forces `D(C') > 0` and

    m - 1 <= M(k,h,k',h')
           := max{ j >= 0 : 3^{jk+k'} < 2^{j(k+h)+k'+h'} },

and `M` is finite. (`D(C) = 0` is impossible, so `D(C) > 0` / `D(C) < 0`
partitions the family.)

*Proof.* `Delta > 0` is exactly the `j = m-1` membership in `M`'s defining
set. With `q := 3^k/2^{k+h} > 1` (that is `D(C) < 0`), membership reads
`q^j < 2^{k'+h'}/3^{k'}`: the left side is increasing and unbounded in `j`,
so the set is finite and `M` attained; at `j = m-1 >= 1` membership forces
the right side `> 1`, i.e. `D(C') > 0`. QED (elementary).

**Consequence for the architecture.** S2 requires `D(C) > 0` and this draft
recorded "it says nothing at `D(C) <= 0`" as a gap. S3 closes that gap from
the other side: at `D(C) < 0` no m-free statement is needed — each circuit
pair admits only finitely many `m`, explicitly bounded in the circuit data.
So the route's "uniform in m" content lives entirely in the `D(C) > 0`
stratum, where S2 is the m-free tool, and the open remainder after S1–S3 is
purely residue-location (battery steps 2–5) at cells failing S1/S2.

**Machine state.** `--K-min 2 --K-max 40`:
`PARTITION tuples=5705210 DC_positive=5379526 DC_negative=325684`;
`LEMMA m_bound_violations=0 DCprime_positivity_violations=0 tight_at_M=39048
max_m_in_DC_negative_stratum=20`; `RESULT SOUND`. The tuple total equals the
S1/S2 script's fit + held-out total exactly (same census rule, independent
loop). The bound is attained on 39,048 tuples, so it is exact where it
bites.

**Rotation transport, made explicit** (a presentational repair to this
draft, per the convergence record's D2): S1/S2/S3 certificates are issued at
one named rotation (max-excess-last; defect placement as in the script
header) and extend to all `b0` by the cyclic divisibility lemma
(`2^{A_v} rho(uv) == 3^{K_v} rho(vu) (mod Delta)`, `gcd(6, Delta) = 1`). Any
skeleton statement built from the cover table must be read per cyclic word,
not per rotation.

**Frontier note, now verified from source** (closing the convergence
record's open item 1): C. Hercher, "There are no Collatz m-cycles with
m <= 91", J. Integer Seq. 26 (2023), Art. 23.3.5 (arXiv:2201.00406),
Definition 5 (m-cycle = nontrivial cycle with exactly m local minima of the
shortcut map) and Theorem 23, read at statement level from the arXiv text
this iteration; the paper credits Simons–de Weger 2005 with `m >= 68` and
their 2010 update with `m >= 76`. Via the unconditional forcing `m <= K`
and the hit-to-cycle bridge (each block is one increasing run plus one
decreasing run; hits give exact-valuation positive odd orbits; triviality
excluded by the defect condition), any `K <= 91` one-defect scan at
`Delta > 0` is fully inside published ground — the `K <= 60` exclusion is a
corollary of Theorem 23 and is not mintable as new mathematics. The route's
novelty threshold is exact: uniform in `m` with `K` unbounded.
