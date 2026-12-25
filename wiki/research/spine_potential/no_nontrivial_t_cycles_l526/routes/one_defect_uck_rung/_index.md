---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung
desc: |
  Author-recorded candidate proof excluding one-defect circuit words.
  The Wronskian transfer, exact 2-adic depth, and L328 width control
  exclude m >= 92; Hercher's published theorem excludes actual cycle
  hits for m <= 91. Full proof, source qualifications, residue/CRT
  predicates, and rerunnable parameter-bounded coverage. Tier 0.
tags: []
sources: []
created: 2026-07-29T21:11:00Z
updated: 2026-12-24T11:34:59Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/_index|evidence/]]: Rerunnable exact checks for the one-defect route: block and transfer
identities, tail and cyclic transport, S1-S3, the original battery,
uniform-closure constants, residue/CRT predicates, and canonical
parameter-bounded coverage. The top-level entry point aggregates all
probes and fails when any probe fails.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|uniform_closure]]: Author-recorded candidate closure of the one-defect family: the Wronskian
and exact initial 2-adic depth, combined with L328 width control,
exclude every m >= 92. Hercher's published m <= 91 theorem completes
the target, with its source standing explicitly retained.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/wronskian_transfer|wronskian_transfer]]: Wronskian transfer for one-defect words: identities, nonvanishing,
conductor strata, exact residue/CRT predicates, and canonical bounded
coverage. The linked uniform closure excludes W-divisibility at
m >= 92; Hercher excludes actual cycle hits at smaller m. Tier 0.

***

**Standing: complete author-recorded candidate proof (tier 0); independent scrutiny
outstanding.** The target is the one-defect family, a consequence of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the open
no-nontrivial-cycles target L526]]. It closes neither L526 nor the corner.

The precise family exclusion and its proof composition are recorded in
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717 at author-recorded tier 0]].
The derivations and exact evidence remain here.

## Argument of record

The [transfer sketch](wronskian_transfer.md) gives the quantified family,
nonvanishing Wronskian, per-cyclic-word transport, conductor strata, exact
residue/CRT predicates, and a parameter-bounded table. The
[uniform closure](uniform_closure.md) supplies the complete composition:

- Two positive circuit conductors give `Delta > abs(W)` for every m.
- In the two mixed-sign strata, `Delta | W` supplies an integer
  `V = D(C)(rho/Delta+1)` of exact 2-adic depth k'. Its magnitude and the
  transfer bound on `j=W/Delta`, combined with L328 width control, give
  contradictions for every m >= 92, uniformly in the circuit pair.
- For 2 <= m <= 91 an actual integral hit is a nontrivial positive cycle
  with at most m local minima, excluded by Hercher's published Theorem 23.
  The source is used at its claims-checked library standing, with the
  qualifications recorded on the closure page.

A W-divisibility test alone is necessary and has not been identified with
an actual cycle. The remaining exact condition is
`D(C) | r_C + 3^{(m-1)k}(W/Delta)`. Hercher is applied to actual hits.
L328 is consumed as width control, not as an assumed estimate on the
conductor ratio; the new argument also consumes the initial 2-adic depth.
L587 has tier 0 and is unused here. All newly proved links remain tier 0.

**Next family.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/_index|two-defect
circuit words, with two circuits distinct from the repeated one, are the
next family increment]] (complete author-recorded candidate, tier 0):
`w = C' C^s C'' C^t` with
`C' != C`, `C'' != C` and `s + t >= 1`. Lemmas 1 to 4 of the transfer sketch
and the block identity transfer to them; Lemma 5, Lemma 6's size window,
Theorems A and B and the closures do not. The foothold there is the
composite-block transfer `D(C) rho(w) = r_C Delta + 3^{tk} W(C, C' C^s C'')`,
and the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/uniform_closure|candidate
uniform closure]] supplies a separation-uniform exclusion using both
signed depths and a finite width certificate after bounding `K`.
Its whole-conclusion independent review remains owed.

## The block identity

For positive exponent letters, let the letters greater than 1 occur at
positions `t_1 < ... < t_m`, with excesses `g_b >= 1`. Put
`e_b = t_b + sum_{c<b} g_c`, K the length, A the exponent sum, and
`Delta = 2^A-3^K`. With S = rho,

    rho(w) + Delta = SUM_{b=1..m} 2^{e_b}(2^{g_b}-1)3^{K-t_b}.

To prove it, set `F_i=3^{K-i}2^{E_i}`, with E_i the sum of the first i
letters. Summing `F_{i+1}-F_i` gives
`Delta = SUM_{i<K}3^{K-1-i}2^{E_i}(2^{w_i}-3)`. Add the defining carry
sum. Terms with w_i=1 vanish; the other terms are exactly the displayed
block terms. Their 2-adic valuations are strictly increasing, so
`v_2(rho+Delta)=t_1`. At the rotation C' followed by repeated C, this is k'.
This algebraic statement does not require ordinary integrality of rho/Delta.

For a repeated comb with no defect the fixed point is `r_C/D(C)`, where
`r_C=3^k-2^k`; equivalently `n+1=2^k(2^h-1)/D(C)`. Such repeated words are
not the primitive one-defect family. No new comb exclusion is claimed.

## Six-monomial display

Write `k'=k+kappa`, `h'=h+eta`, with k,h,k',h' positive,
`(kappa,eta)!=(0,0)`, m >= 2, and 1 <= b0 <= m. Then
`K=mk+kappa`, `A=m(k+h)+kappa+eta`. The retained exact display is

    D(C) * rho(w) =
        (3^k - 2^k) * [2^{(b0-1)(k+h)} 3^{(m-b0+1)k+kappa} - 3^{mk+kappa}] +
        D(C) * (3^{k+kappa} - 2^{k+kappa}) * 2^{(b0-1)(k+h)} 3^{(m-b0)k} +
        (3^k - 2^k) * 2^{(b0-1)(k+h)+k+kappa+h+eta} * [2^{(m-b0)(k+h)} - 3^{(m-b0)k}].

It follows by concatenating C powers on either side of C' and summing the
geometric carry. At b0=1 the transfer sketch rewrites it as

    D(C) rho(C' C^{m-1}) = r_C Delta + 3^{(m-1)k} W,
    W = r_{C'}D(C) - r_C D(C').

W depends only on the two circuits. Its nonvanishing is proved by its exact
2-adic valuation, not by an unsupported claim about distinct monomial
bidegrees. The original display is retained and rerun as an identity check.

## Tail cap and cyclic-word conventions

The block boundaries and their intervening lengths recover the cyclic list
of circuit pairs. A proper word period would preserve that list and its
unique defective pair, hence fix a block boundary. A nonzero shift shorter
than the word cannot fix that boundary. Thus every word in the family is
primitive. At m=2 the two ordered circuit descriptions represent the same
cyclic word, which the cover table counts once.

Move a maximum-excess block last and let H=max(h,h'). Since m >= 2 and
all excesses are positive, `A >= K+H+1` and K >= 2. Every prefix height
in rho is at most `A-H-1`, so

    0 < rho <= 2^{A-H-2}(3^K-1).

If `2^H >= 3^K`, the right side is less than `2^{A-2}`, whereas
`Delta >= 2^A-2^H >= (7/8)2^A`. Thus `0 < rho < Delta`, excluding the tail.
The remaining core has `h,h' <= floor(log2(3^K))`.

A fixed K alone leaves the raw domain infinite: `(m,k,k',h,h',b0) =
(2,1,2,h,h,1)` yields `(1,h+1,h+1)` at K=3 for every h >= 1. A bounded-K
core under the proved cap is nevertheless legitimate. All table domains
state their parameter bounds. No finite scan proves the unbounded closure.

The rotation identity
`2^{A(v)}rho(uv) == 3^{|v|}rho(vu) (mod Delta)` and `gcd(6,Delta)=1`
transport divisibility within each cyclic word. They do not transport a
certificate between different circuit pairs or cells.

## Retained size inequalities S1-S3

These are useful alternative sufficient conditions, independent of the
new uniform composition. Write the displayed blocks as `(l_b,g_b)`,
`t_b=sum_{c<=b}l_c`, `e_b=t_b+sum_{c<b}g_c`, and choose a maximum-excess
block last. Put H=g_m and

    V_head = SUM_{b<m} 2^{e_b+g_b}3^{K-t_b}.

**S1.** The block identity gives
`rho=3^K-2^{A-H}+Head < 3^K+V_head`. Thus
`3^K+V_head <= 2 Delta` implies `0<rho<2 Delta`. A divisible carry would
then give the trivial fixed point n=1, whose exact exponent word consists
only of 2's, excluded by the defect. This certifies the cyclic word from
the named rotation.

**S2.** Suppose D=D(C)>0, and write N=2^{k+h}. Let
`q_C=3^k/N<1`, `q_C'=3^{k'}/2^{k'+h'}`. The terms of V_head satisfy
`v_b=2^A product_{c>b}q_c`. If h' >= h, put C' last and bound the finite
geometric sum by `V_head < 2^A q_C'/(1-q_C)`. If h'<h, put C' next to
last (first when m=2), giving the bound
`V_head <= 2^A(q_C+q_C q_C'/(1-q_C))`. Therefore either of these cleared
inequalities suffices for S1:

    h' >= h:
    3^K 2^{k'+h'} D + 2^A 3^{k'} N <= 2 Delta 2^{k'+h'} D;

    h' < h:
    3^K N 2^{k'+h'} D + 2^A (3^k 2^{k'+h'} D + 3^{k'} 3^k N)
        <= 2 Delta N 2^{k'+h'} D.

The deciding ratio q_C'/(1-q_C) is not controlled by a cell-gap threshold
alone. The uniform proof above uses a different consequence of the
transfer together with exact initial depth.

**S3.** If D(C)<0 and Delta>0, then D(C')>0 and, for that fixed pair,

    m-1 <= M := max{j>=0: 3^{jk+k'} < 2^{j(k+h)+k'+h'}} < infinity.

Indeed, membership is `(3^k/2^{k+h})^j < 2^{k'+h'}/3^{k'}`. The left side
increases without bound; a positive j in the set forces the right side
above 1. This is a finite m bound for each fixed pair, not finiteness of
the union over all pairs. The closure treats the latter uniformly.

## Evidence and scope

Run `python3 evidence/main.py` from this directory. It regenerates the
block and collapse identities, tail and cyclic controls, the original
small-cell battery, S1/S2 soundness checks, the direct parameter scan, the
S3 check at its documented bounds, and the new transfer/closure/CRT probe.
Each consumed computation has a failing exit condition. The original
random-word identity check uses 2,000 seeded words and classical cycle
fixtures. Bounds and exact inputs are stated with each checker; outputs
are disposable and are never used as cached certificates.

The negative-sign control remains `(K,A,Delta,rho)=(7,11,-139,2363)`, with
rational fixed point -17 for the +1 map and mirrored minimum 17 for the
-1 map. The positive-cell hypothesis is essential. Published exclusions
cover the small-m row of the proof, including every K <= 91 scan;
expanding such a census is not the uniform result established here.
