---
name: research/models_computation/source_sensitive_nonvanishing/source_identities
title: "Source identities and the uniform height target"
desc: "The signed staircase retains its original root, both nonunit endpoints and full primitive content; the switch-uniform inequality remains open."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-10-29T05:20:33Z
---

# Source identities and the uniform height target

***

Put p=243, q=128, R=115, lambda=p/q and ell=log2(lambda).
The same ordinary integer has the coordinates

```text
128t'=243t-d, d in {8,9};
x=36t-5, zeta=x+1=36t-4;
y=115t-9, epsilon=9-d, s=d-8=1-epsilon;
128y'=243y+115epsilon;
128zeta'=243zeta+172-36s.
```

The physical shortcut words for epsilon=0,1 are 1110110 and 1101110.
All endpoint identities below refer to one positive source and its
complete unique decreasing inverse history, not separately chosen
least representatives.

## Exact clock target

For `128t'=243t-d`, `d in {8,9}`, every positive integer has a unique
finite inverse history. Its root is s, depth B and switch count r,
with r=0 at depths zero and one. Set
R_*(t)=bitlen(t^100)-200B(t)+105r(t).

A sufficient absolute source-height target is:

    log2 s >= (2-ell) B - 1.05 r - C,

with one absolute C. A weaker sufficient fixed-root-credit target is

    (200-100ell) B - 105r <= g(H(s)) + 100log2 s - 12,       (RC)

where g is a proved, explicit, finite function, independent of B and r.
Here H is bit length. RC is open for every proposed such explicit g on all histories.
In particular, a bound `length(s) <= K(H(s)+1)^2` remains open.

The consumer is exact: iteration gives

    t_B >= lambda^B(s-9/115) >= (106/115)lambda^B s,
    R_*(t_B) > 100log2 s -(200-100ell)B +105r -12.

Thus RC gives `R_*(t_B)>-g(H(s))`. The root is invariant on forward
edges, so adding its fixed credit preserves [[theory/models_computation/L9907_integer_switch_clock/_index|L9907's integer drop]] of at
least two. This is a bound along one source; it need not bound raw R_*
over changing sources. The number 12 is justified by
`100log2(115/106)<12`. Defining g from the unknown minimum of that same
orbit would prove nothing.

**Standing:** consumer proved; T1 and RC open.

## Signed growing-term expansion

For a nonempty actual history `D_0,...,D_(B-1)` from its same root s,
let

    a=115s-D_0, b=115t_B-D_(B-1),
    Delta={i:1<=i<B, D_i!=D_(i-1)}.

Direct telescoping gives

    p^B a - q^B b = sum_(i in Delta) (D_i-D_(i-1))q^i p^(B-i). (SU)

Both endpoints are positive, and all intermediate t_i are positive ordinary
integers. The switch monomials have distinct increasing 2-valuations and
decreasing 3-valuations. The whole tuple is nondegenerate: the sum of the
absolute switch terms is less than `(128/115)p^B`, whereas each endpoint
term is at least `106p^B`. A switch-only subsum cannot vanish, by its unique
least 2-valuation. The complement argument handles a subsum containing both
endpoints. For a switched complete-root history let f and l be the first and last
run lengths. [[theory/models_computation/L10906_boundary_run_content/_index|The exact content theorem]] gives

```text
g=q^f p^l, a=q^f U, b=p^l V,
M=max(p^(B-l)U,q^(B-f)V), P=U_* V_*.
```

U is odd with v3(U)<=4, V is3-free, and its entire2-part is retained.
For e>0 the fully priced inequality M<=C2^(kappa r)P^(1+e) implies

```text
(1+2e)log2 a >= (7-e ell)B+7ef+(7+ell)el-kappa r-log2 C-(1+e).
```

This exact denominator is1+2e. For kappa>=1.05(1+2e), the sufficient
all-switch threshold for T1 is kappa<=6.05+ell-e(1.9-ell).
The frozen [[theory/models_computation/L10913_switch_uniform_source_height/_index|USU-half]]
sets e=1/2,kappa=6 and asks for effective absolute C. It would give
the common floor R_*>=-800-50ceil(log2 C), since lambda^5>8 proves
ell>3/5. The every-e version with kappa=599/100 is also open;
no rare-switch heuristic refutes it. At r=0, q^B|a pays the constant run.

The logarithmic-bin alternative
[[theory/models_computation/L10908_compressed_native_source_height/_index|CSU-log]]
asks M<=C16^nH^2P^(3/2) with all coefficient prices retained.
Its conditional floor is R_*>=-5300-50ceil(log2 C).
The [complete height analysis](height_compression.md) gives the exact
binning, necessary large-parameter threshold, local counterexamples,
finite tests and missing uniform native input. Neither candidate is
proved or refuted on its actual native domain. A fixed-dimensional
S-unit theorem supplies no term-uniform constant by itself.

The general one-filter identity is equally exact. If r_j=F(S)epsilon_j
and N_j=F(S)y_j, then qN_(j+1)-pN_j=115r_j. A stretch of J zero
residuals gives q^J|N_0 and p^J|N_J, but N_0 may itself be zero.
L10895--L10896 use minimum degree, a paid exact-root removal and real
separation to obtain nonzero evaluation. Nonzero symbolic source
coefficient alone is refuted by the retained positive zero fixtures.

For completeness, one fitted stretch also gives a useful local statement
for an arbitrary integral filter F of degree h and norm H. If its
residuals vanish at n,...,n+J-1, the full endpoint bounds give
|N_n|<=H lambda^h(y_n+1). If this is smaller than q^J, then N_n=0,
and the real-tail expression forces

```text
beta lambda^(n+J)|F(lambda)|<=H.
```

For F(lambda)!=0, rational evaluation gives |F(lambda)|>=q^(-h).
Thus beta>1 and n>=(7h+log2 H)/ell make N_n nonzero and imply

```text
J <= (ell/7)(n+h)+(log2 H+log2(beta+1))/7.
```

When F=(qX-p)G, the quotient is integral, and
||F||_infinity>=(p-q)||G||_infinity. The binary values G(S)epsilon
are bounded by h||G||_infinity; if that full price is below q^J,
divisibility forces their vanishing through the extra fitted endpoint.
This proves a one-filter statement, not universal affordable filter
generation. The evidence replays all 511 nonzero minimum filters of
length-nine binary words at their own complete finite ordinary sources.
