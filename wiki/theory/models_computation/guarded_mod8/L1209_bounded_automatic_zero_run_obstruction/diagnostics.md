---
name: theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/diagnostics
desc: "An exact upper-value drop despite a source minimum, and weighted-tail counterexamples."
tags: []
sources: []
created: 2026-10-24T17:40:00Z
updated: 2026-10-24T17:40:00Z
---

# theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/diagnostics

**False without an endpoint-closure hypothesis.** Let U_20(n)=1 if none
of n,Tn,...,T^20 n is 7 modulo 8, and U_20(n)=0 otherwise. This is a
bounded automatic function, determined by n modulo 2^23. On every guarded
step it is weakly decreasing: a first hit at a positive time moves one
step closer. In particular it is weak throughout any segment in Omega_H.

Take the the proof Section 4 family with k=2, s=11. All sources have U_20=1,
because their first 22 parities are W^2 and the matched suffix supplies
the next W continuation. The following actual endpoints
have the required common suffix and forced heavy output run:

    x0=120992694046536804532858114069599473657,
    x1=137973858082549594268732033012713938937,
    (U_20(x0), Z(x0))=(1,211),
    (U_20(x1), Z(x1))=(0,16611).

The target first hits 7 mod 8 at time 11. All points of the displayed
22-step segment are units outside E4. Thus the source's minimum on this
particular family is 1 with density one, yet the upper value drops at
the endpoint. The lexicographic endpoint comparison permits the lower
increase. This is a counterexample to the endpoint inference, not a
weak interpretation of the full rewriting system.

**Repair for this example:** enlarge the common suffix to the 33 parity
bits of W^3. Then both endpoints avoid 7 for the first 20 iterates and
both upper values are 1. A checked segment with sigma=W^5 has
Z(x0)=1621 and Z(x1)=262653. The repaired endpoints are

    x0=23852208275807859753151638701688257791036970712283558619281355447081930657194626755202617561081,
    x1=33122472377683925193232694833177570772366336102299884183840689348350779580184502013321091600377.

Both pairs are retained as exact inputs in
`wiki/research/models_computation/guarded_mod8_termination/evidence/assets/heavy_windows.json`.
The checker replays their full parities, upper weak inequalities,
forced windows and E4 conditions without repeating a search. Any upper value determined by finitely many
low bits admits the same repair by fixing enough common low bits.

## Weighted tails are not ordinary digit frequencies

For a uniform length-L word,

    E Z = (L^2+7L+8)/8.

The initial zero run contributes L/2+1. A run starting after position i
contributes (L-i)/4+1/2, including its probability of starting there.
Summing gives the formula. A rare logarithmic run changes fixed-window
frequencies by only O(log L/L) while contributing 2^(C log_2 L).
This invalidates an inference from ordinary digit frequencies to a
weighted-tail upper bound.

An exact example repeats an order-6 cyclic de Bruijn word to length
65,536, then replaces 32 consecutive digits by zeros. Every six-bit word
count changes by at most 26, while Z changes from 147457 to 4295114648.
These words are not claimed to weakly orient the guarded rewrite rules.
The executable evidence reconstructs this example and checks the exact
expectation for every word of length at most 10.

The source estimate in the proof is probabilistic, not a deterministic
O(ell log ell) bound on every source. It bounds the weighted tail after
forcing the output and explicitly controls joins between source pieces.
