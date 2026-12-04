---
name: theory/models_computation/L9908_periodic_prefix_valuation/_proof
title: "Proof: Periodic prefix valuations give a total bounded check"
desc: "Exact periodic defects measure the longest compatible prefix of bounded period in three native block maps."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Proof: Periodic prefix valuations give a total bounded check

***

Use the three domains in the statement. For each map, its two allowed
source residues modulo q are distinct, and every retained edge increases u.
The residues are 88,19 for the first map, 1,7 for the second, and 0,1664
for the third. An arbitrary finite word has exactly one source cylinder
modulo q^ell, since p is odd. A sufficiently large positive lift belongs to
the stated domain and all of its successive states remain there.

For a word W put A_W=p^ell-q^ell>0. Its formal periodic fixed point is
-C_W/A_W. Expanding the composition expresses this as a convex combination
of the one-letter fixed points. The three ranges are respectively
[8/115,9/115], [-1,1], and [-128/139,0]. These lie strictly below the
least allowed u. Thus E_W(u)>0. They also give

```text
0<E_W(u)<p^K(u+1),                 1<=ell<=K.
```

A_W is odd. The periodic fixed point is therefore a 2-adic integer.
An ordinary u agrees with its periodic word for j blocks exactly when
u=-C_W/A_W modulo q^j, by the unique source-cylinder rule. Hence the
length of agreement is floor(v2(E_W(u))/a), where q=2^a. Taking the
maximum over templates proves the exact interpretation of F_K.
This uses a 2-adic fixed point only to identify a finite ordinary source
cylinder; it does not assert a positive ordinary periodic orbit.

The positive integer E_W(u) has v2(E_W(u))<=log_2(E_W(u)). Since
p<2^b and u+1<2^bitlen(u+1), this yields the asserted strict upper bound.
For the first map one may sharpen it to 7F_K(u)<8K+bitlen(u).

Rotating a maximizing template after an actual edge preserves its period
and matches at least F_K(u)-1 further letters. If F_K(u)=0 the asserted
one-sided inequality follows from nonnegativity instead.

For an online computation, maintain the usual prefix function pi. A prefix
of length j has least period j-pi[j-1], without requiring the period to
divide j. Every period of a longer word restricts to each shorter prefix.
Once a prefix has no period at most K, no extension can regain one.
At the first such failure return j-1; at a native block exit return j.
If the algorithm has not stopped, the current prefix agrees with some
periodic template of period at most K. The upper bound already proved
limits its length by floor((bK+bitlen(u+1)-1)/a). Thus the algorithm is
total, with the stated number of block steps and prefix-function operations.
No bound on the unrestricted future is used.

The first map represents native boundaries n=36u-5 with blocks 1101110
and 1110110. The second has n=u-6 and blocks 110 and 101; u>=8 excludes
the halted n=1 source. The third has n=u-17 and blocks 11110111000 and
11110110100. In each case the affine source residues are the full literal
parity guards. Positivity and increasing block endpoints exclude an
intermediate visit to the halted cycle, and the evidence also replays every
individual shortcut step.


## Verification record

Author-recorded argument with exact finite checks under the
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|shared evidence contract]]. No independent
examination, formal verification, or all-input clock floor is asserted.
