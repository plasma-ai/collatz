---
name: research/g0_cycles/cyclic_lag_minors/contextual_heights/context_compression
desc: "Exact cyclic core parsings, sharper paid run inequalities and the still-open height-versus-compression tradeoff."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/contextual_heights/context_compression

***

[[theory/g0_cycles/L2982_three_run_contracting_core_exclusion/_index|L2982 supplies the closed macro recurrence and conditional three-run theorem]].

The fixed-context real-shadow bridge is a useful source test of the new
inequality. Directly, its actual rows have three one-runs of lengths

    (7,2,136700),

followed by strings of individual exponents at least two. All core fixed
points are at most one, so here Fbar=2. A separate literal affine replay
checks both seams and the full multiplier 3^136725/2^216704. Its smallest
run start is 1279.3118298968... and the closed macro upper bound is
4145.8901261908.... The ordinary necessary inequality

    delta^7*2^(136709+3) <= 6^7

fails exactly. This excludes ordinarity of that complete source without
using its conductor or importing (H). It does not contradict its rational
existence, which is precisely what survives the ordinary lower-bound
failure. The example that defeated a fixed root-window ceiling therefore
does not defeat the new closed multi-context inequality.

## Actual contracting-context compression

**Standing: exact finite parsing results and charged general bounds are
proved; uniform selection remains open.**

The fixed dictionary still leaves many runs. Its minimum numbers on the
declared source periods are:

| Actual source | Minimum unabsorbed runs |
| --- | ---: |
| Original 306-state source | 40 |
| Modified 306-state source | 40 |
| Third 306-state source | 39 |
| Long source 1 | 2200 |
| Long source 3 | 2225 |
| Constant real-shadow bridge | 3 |
| Positive terminal-tail bridge | 887 |

These are cyclic dynamic-programming minima, not a greedy parse. Every
core has at most seven odd steps, so every cyclic parse has a boundary
within six phases before any fixed phase. Examining those seven cuts and
both consistent end states is complete for the declared period.

Here F0=43289/1909 and Fbar=F0+1, as in L2982.
The larger dictionary admits every **actual**
contracting context of at most h odd steps whose exact fixed point obeys
S/(2^a-3^k)<=F0, keeping the same forcing ceiling. The results are

| Source | h=7 | h=16 | h=32 |
| --- | ---: | ---: | ---: |
| Original 306 | 17 | 11 | 10 |
| Modified 306 | 18 | 11 | 10 |
| Third 306 | 17 | 9 | 6 |
| Long 1 | 972 | 536 | 389 |
| Long 3 | 1023 | 580 | 416 |

The gain is real but its costs cannot be omitted. For every h in this
table the maximum eligible core slope is 243/256, attained at totals
8/5. The exact lower numerator 3^k-2^k proves the universal slope bound
by testing each k<=h and the first eligible power 2^a. With this slope alpha, the exact comparisons
(3/2)*alpha^8<1 and alpha^23<(33-F0)/34 give the charged inequalities

    M <= 8L+23r-1,
    K <= (8h+1)L+23h*r-h,
    n_* <= 2^h*m.                                   (P13)

In particular the seven-step dictionary's finite period constants cannot be reused after
enlarging the dictionary. The coefficient on L in the K bound is 57,
129 and 257, respectively. The minimum-to-boundary factor changes from
2^7 to 2^16 or 2^32. None of these five sources reaches r<=3 under this
test, and no uniform tradeoff between h, F0, r and the source height has
been proved.

`evidence/util/parse_controls.py` and `evidence/util/context_compression.py`
read all the declared words from the retained source asset. `evidence/util/check_parsing_and_bridge.py` compares their cyclic minimization
with an independent exhaustive tiling calculation on 198 small words,
including periodic and all-one cases, for 792 comparisons. It separately
replays the actual three-run bridge equation. The all-one special case
is counted as one circular run; its multiplier excludes it from positive
unit closed sources.

The actual core contraction also sharpens the macro inequality, so the loss can be reduced. Since F_i+1<z_i, the closed macro recurrence gives

    z_(i+1) < (3/2)^L_i * z_i.

Put w_i=log2(z_i/2)>0 and c0=log2 3. Then L_i<=w_i and
w_(i+1)<c0*w_i. Therefore, starting at the smallest run phase,

    L <= D_r*log2(z_*/2),
    D_r=sum_(0<=j<r)c0^j,
    delta^D_r * 2^L < (r*Fbar/2)^D_r.                (P14)

All the run indices remain in D_r. The rational comparison 3^5<2^8
gives c0<8/5 and, for r<=3, D_r<129/25. A convenient exact consequence is

    delta^129 * 2^(25L) < (3*Fbar/2)^129.             (P15)

`evidence/util/sharp_run_height.py` first-tests (P15) on the freshly generated finite
remainder of `evidence/util/adaptive_macro.py`. It leaves 2778 total pairs, none with
K>971, and a run-start upper bound at most 72617, at (A,K)=(1539,971).
The already complete ordinary check through 76006 covers this smaller
remainder. The unsharpened proof remains valid independently. This
optional refinement is not a standalone evidence entry point: the evidence
main regenerates the adaptive remainder before consuming it.

The improvement changes the exponential factor from 2^r to approximately
(log2 3)^r. It does not make the observed r=6--416 bounded, and it does
not erase the h-dependent costs in (P13). The remaining selection problem
is quantitative even with the sharper inequality.
