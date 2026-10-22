---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/uniform_closure
title: Uniform closure of the two-defect circuit family
desc: |
  Author-recorded candidate exclusion of every positive integral two-defect
  circuit quotient. Two signed depth bounds force K below 8192 for m at
  least 92; an exact finite width certificate closes that range, and the
  qualified published small-cycle theorem covers the rest.
tags: []
sources: []
created: 2026-10-20T00:15:07Z
updated: 2026-10-20T00:15:07Z
---

# Uniform closure of the two-defect circuit family

***

**Standing.** Complete author-recorded candidate proof, tier 0; no claim
ID, independent verification or accepted solution is asserted. The
statement concerns the circuit family below, not all nontrivial cycles.
The source qualifications in the last section are part of the conclusion.

## Statement and proof dependencies

A circuit `C=(k,h)` is the positive exponent word `(1^{k-1},h+1)`,
where `k,h>=1`. For an exponent word `z=(e_0,...,e_(K-1))`, put
`A=sum e_i`, `E_i=sum_(j<i) e_j`,
`rho(z)=sum_(i<K) 3^{K-1-i}2^{E_i}` and `D(z)=2^A-3^K`.
Take circuits `C,C',C''` with `C'!=C`, `C''!=C` and integers
`s,t>=0`, `s+t>=1`. Define

    w=C' C^s C'' C^t,   n=s+t,   m=n+2,
    K=k'+k''+nk,   A=k'+h'+k''+h''+n(k+h),
    Delta=2^A-3^K>0,
    W(C,z)=D(C)rho(z)-rho(C)D(z).

**Candidate theorem.** `Delta` does not divide `rho(w)`, uniformly in
both runs and all six circuit parameters. More strongly, for `m>=92`,
`Delta` does not divide `W(C,C' C^s C'')`.

The large-`m` proof uses the elementary identities established below and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
measure, proved at tier 1]], only through

    1<B=2^A/Delta<2^L,   L=10+14 log2 K.                 (W)

Here is the width derivation. With `delta=A-K log2 3>0`, L328 gives
`delta>1/(360 K^{133/10})`. Since `ln 2>1/2` and
`1/(1-exp(-u))<=1+1/u` for `u>0`,

    B=1/(1-2^(-delta))<1+720 K^{133/10}<1024 K^14.

The only finite certificate used in the proof checks widths for
`1<=K<8192`, after an analytic bound reduces to precisely that range.
The small-`m` proof consumes Hercher's published Theorem 23 through the
explicit bridge below. L717 and the separate all-positive comparison
are contextual predecessors, not dependencies of this proof.

## Both readings give integers of prescribed depth

Suppose `m>=92`. Rotate and exchange the two defects so that
`t=max(s,t)>=45` and `0<=s<=t`. The divisibility equivalence below
justifies this normalization even for the stronger Wronskian statement.
Write

    a=k+h, N=2^a, T=3^k, b=2^k,
    D=N-T, r=T-b, B0=N-b, p=T/N, c=B0/N=1-2^(-h),
    N'=2^(k'+h'), T'=3^k', p'=T'/N', c'=1-2^(-h'),
    N''=2^(k''+h''), T''=3^k'', p''=T''/N'', c''=1-2^(-h''),
    alpha=log2 3, beta=alpha-1, X=2^k', Y=2^k'', M=max(X,Y).

Then `3/2<alpha<8/5`, `0<beta<3/5`, and

    p'<=X^beta/2,  p''<=Y^beta/2,
    p^n p' p''=3^K/2^A=1-1/B<1.                       (1)

The conductor `D` is odd and nonzero. If `D<0`, then `k>=2`,
`N>=8` and `T>=9`.

Put `P=W(C,C')` and `Q=W(C,C'')`. Expanding the first gives

    P=3^k' 2^k(2^h-1)-3^k 2^k'(2^h'-1)
      +2^(k+k')(2^h'-2^h).

If `k!=k'`, the first two summands have distinct valuations `k,k'`
and the last has larger valuation. If `k=k'`, factor the expression
as `2^k(3^k-2^k)(2^h-2^h')`; then `h!=h'`. Consequently `P!=0`,
and its valuation is `min(k,k')` in the first case and `k+min(h,h')`
in the second. In either case `v_2(P)<=k'+h'`. The same facts hold
for `Q` with double primes.

Concatenation gives
`rho(uv)=3^{|v|}rho(u)+2^{A(u)}rho(v)` and
`D(uv)=3^{|v|}D(u)+2^{A(u)}D(v)`. Thus

    W1=W(C,C' C^s C'')=T^s T'' P+N' N^s Q,
    W2=W(C,C'' C^t C')=T^t T' Q+N'' N^t P,
    N'' N^t W1-T'' T^s W2=Delta Q.                   (2)

The second summand of `W1` has valuation strictly above `v_2(P)`,
including when `s=0`. Thus `W1!=0`; likewise `W2!=0`. Since
`gcd(6,Delta)=1`, (2) makes `Delta|W1` equivalent to `Delta|W2`.

Suppose, for contradiction, that these divisibilities hold, and put
`j_i=W_i/Delta`, nonzero integers. Let `x_1=rho(w)/Delta>0` and
`x_2=rho(C'' C^t C' C^s)/Delta>0`. Concatenation, or summing the
finite geometric progression for `C^t`, gives

    D x_1=r+T^t j_1,   D x_2=r+T^s j_2,
    V_1=D(x_1+1)=B0+T^t j_1,
    V_2=D(x_2+1)=B0+T^s j_2.                         (3)

For `s=0` the second identity is the definition of `W(C,w')`; no
division by an empty geometric sum is used.

The first `k'` terms of `rho(w)` sum to
`3^(K-k')(3^k'-2^k')`. After adding `Delta`, the term at depth `k'`
is therefore `-3^(K-k')2^k'`. Every other term is divisible by
`2^(k'+1)`, because the next circuit begins at prefix exponent
`k'+h'>=k'+1`. Hence `v_2(rho(w)+Delta)=k'`. As `D,Delta` are odd,
(3) yields

    v_2(V_1)=k',   v_2(V_2)=k'',
    X<=|V_1|,     Y<=|V_2|.                          (4)

This uses integer `V_i`, not integer `x_i`. Their signs equal the
sign of `D`. If `D>0`, then `j_1>0`: a negative integer `j_1`
would give `Dx_1<=r-T^t<0`, since `t>=1`. If `D<0`, both `j_i`
are negative, including at `s=0`; put `l_i=-j_i>=1`.

## Affine estimates retain the signs

In the coordinate `y=x+1`, a circuit acts as `y -> p y+c`.
Let `S_j=1+p+...+p^(j-1)`, with `S_0=0`. Composing the four
blocks and solving for the fixed point gives

    y_1=B[c' p^n p''+c S_s p^t p''+c''p^t+c S_t].    (5)

Exchange primes and `s,t` for `y_2`.

If `D>0`, then `p<1`, `DcS_j=B0(1-p^j)` and
`Dc',Dc''<B0`. Grouping the first two and the last two terms of
`D(5)` gives

    0<V_1<BB0(1+p^t p''),
    0<V_2<BB0(1+p^s p').                            (6+)

For example the first group, after division by `B`, is
`p^t p''[Dc'p^s+B0(1-p^s)]<B0 p^t p''`; this holds at `s=0`.

If `D<0`, then `p>1`, `|D|cS_j=B0(p^j-1)` and
`|D|+B0=r<T`. The same two groups are bounded by
`r p^n p''` and `r p^t`. Therefore

    |V_1|<BTp^t(1+u),   u=p^s p'',
    |V_2|<BTp^s(1+v),   v=p^t p',   uv<1.           (6-)

These estimates use finite positive rational sums only.

## Positive repeated conductor

From (4) and (6+),
`X<BN(1+Y^beta/2)` and `Y<BN(1+X^beta/2)`. Thus

    M<(3/2)BN M^beta,
    M<[(3/2)BN]^(5/2),                              (7+)

using `1-beta>2/5`. Put `Z=[(3/2)BN]^(3/2)>2`.
It follows that `p',p''<Z/2`, whence

    p''(1+p')<(Z/2)(1+Z/2)<Z^2/2.

The exact pair identity is `P=B0 T'-D 2^k'-r N'<B0 T'`,
and likewise `Q<B0 T''`. Insert these into (2), divide by
`Delta=N^n N' N''/B`, and use `j_1>0` and `p<1`:

    1<=j_1<BB0 N^(-t)p''(1+p^s p')
           <BN^(1-t)p''(1+p')
           <(27/16)B^4 N^(4-t)<2B^4 N^(4-t).

Therefore

    (t-4)a<4L+1.                                   (8+)

By (7+), `k'+k''<5(a+L+1)`. Since `n<=2t` and `k<=a`,

    K<(2t+5)a+5L+5
      <[(2t+5)/(t-4)] * (4L+1)+5L+5<15L+8.       (9+)

Here `t>=45` gives `(2t+5)/(t-4)<=95/41<7/3`.
For `K>=4096`, the function `K-15(10+14log2 K)-8` is positive:
it is positive at 4096, and its derivative exceeds `1-420/K>0`,
using `ln 2>1/2`. Thus `K<4096`.

The exact certificate below then gives `B<2^11`. Returning to the
inequality before (8+) with this width gives
`(t-4)a<4log2 B+1<45`. But `t>=45` and `a>=2` give
`(t-4)a>=82`, a contradiction.

## Negative repeated conductor

From (4), (6-) and `p>1`,

    M<[(3/2)BTp^n]^(5/2).

Since `log2 p=alpha k-a<beta k`, this implies

    K<5(L+1)+(8+4n)k.                               (7-)

Indeed the prior bound is
`5(L+1)+5alpha k+(1+5beta)nk`, and `alpha<8/5`, `beta<3/5`.
Equations (3) and (6-) give

    1<=l_1<N/T^t+BT(1+u)/N^t,
    1<=l_2<N/T^s+BT(1+v)/N^s.                      (8-)

For a run length `q>=2`, `N/T^q<T^(1-q)<1/2`.
The following cases are exhaustive.

**A: `u<=1`.** The first line of (8-) gives `N^t<4BT`, so

    ta<alpha k+L+2,
    k<(L+2)/(t-8/5).

Using `n<=2t` and `(t+1)/(t-8/5)<11/10` for `t>=45` in (7-)
gives `K<14L+23`.

**B: `u>1` and `s>=t/2`.** Here `v<1`, `s>=23` and `n<=3s`.
The second line of (8-) gives `N^s<4BT` and
`k<(L+2)/(s-8/5)`. Therefore

    K<5(L+1)+[(8+12s)/(s-8/5)] * (L+2)<20L+34.

The last estimate follows from
`(s+2/3)/(s-8/5)<6/5` for `s>=23`.

**C: `u>1` and `s<t/2`.** Again `v<1`. Thus (6-) and (4) give
`Y<2BTp^s`, and

    u=p^s p''<=p^s Y^beta/2
      <(1/2)(2BT)^beta p^(alpha s).

In the first line of (8-), use `1+u<2u`, `N/T^t<1/2` and
`l_1>=1`. It follows that

    N^t<(2BTp^s)^alpha,
    ta<alpha[1+log2 B+alpha k+s log2 p].             (10-)

With `a>=k+1`, `log2 p<beta k`, `s<t/2`,
`alpha beta<24/25` and `alpha^2<64/25`, this gives

    [(13t-64)/25]k+t<(8/5)(L+1),
    k<40(L+1)/(13t-64).

As `n<3t/2`, (7-) now implies

    K<[5+40(8+6t)/(13t-64)] * (L+1)<27(L+1).

The last comparison is equivalent to `46t>1728`, valid for `t>=45`.
The bounds in A and B also lie below `27(L+1)`, since `L>=10`.
Every case therefore gives

    K<27(11+14log2 K).

At `K=8192`, the right side is `5211<8192`; the derivative of
left minus right exceeds `1-756/K>0` thereafter. Hence `K<8192`.

The finite certificate gives `B<2^11`. Reuse the actual-width
inequality in the applicable case. In A or B, with `q=t>=45` or
`q=s>=23`, respectively,

    (q-alpha)k+q<log2 B+2<13,

which is impossible since `q>=23`, `k>=2`. In C, (10-) gives

    [(13t-64)/25]k+t<(8/5)(log2 B+1)<96/5.

Its left side is at least `t>=45`. This contradiction finishes the
negative-conductor case and the entire `m>=92` range.

## Exact finite width certificate

For fixed `K`, the function `2^A/(2^A-3^K)` decreases with integer
`A` over positive cells. Its maximum is attained at
`A_K=ceil(K log2 3)=bit_length(3^K)`; `3^K` is not a power of 2.
The executable
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/uniform_width.py|finite width certificate]]
checks, using integers only, that

    2^(A_K)<2048(2^(A_K)-3^K)   for every 1<=K<=8191.

It checks all 8191 cells, validates the first-positive-cell construction,
and identifies the maximum by rational cross multiplication. The maximum
is at `(K,A)=(7621,12079)` and lies strictly between `2^10` and `2^11`.
The same routine rejects the false bound `B<2` at `K=1`. The owning
`evidence/main.py` runs this certificate in both full and quick modes;
its separate tuple mode makes no uniform claim.

This is a finite certificate of the displayed width assertion, composed
with the proved reduction on `K`. It is not an enumeration of unbounded
circuit parameters. Source proofs and the analytic reduction still
require mathematical scrutiny; a successful executable confers no tier.

## Small circuit counts and the whole conclusion

Suppose `3<=m<=91` and `x=rho(w)/Delta` is a positive integer.
The affine steps `(3z+1)/2^e` prescribed by `w` return `x` to itself.
Every iterate is a positive dyadic rational. If one first had negative
2-adic valuation, every subsequent step would lower that valuation,
making return impossible. Thus all iterates are integers. An even
iterate would make the next iterate nonintegral, so all are odd and
all exponents are exact.

Each circuit consists of `k` increasing odd shortcut steps followed
by `h` decreasing even shortcut steps. Thus the repeated orbit has
`m` local minima; its minimal period has at most `m`. It is nontrivial:
the trivial odd cycle has only exponent 2 and therefore only circuit
`(1,1)`, whereas the word contains two distinct circuits. Hercher's
Theorem 23 excludes such a nontrivial positive cycle with at most 91
local minima. Together with the large-`m` argument this proves the
candidate theorem for every member, including the equal-defect
reductions in the route's Lemma 0.

The source is
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's Theorem 23,
with Definition 5 fixing the local-minimum convention]]. It is consumed
as published at the card's claims-checked standing; its computational
corollaries are unverified. The card records the defect in the printed
Theorem 21 proof and
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183's author-recorded
repair]]; this is a source qualification, not an additional premise.
No independent re-verification of that source is claimed. The Wronskian
exclusion for `m>=92` does not depend on Hercher. The small-`m` argument
excludes integral `rho/Delta`, not Wronskian divisibility alone.

## Remaining work and extension boundary

The two-defect target has a complete candidate argument, with no
unbounded parameter residual. Acceptance still owes independent
whole-conclusion review, including the source bridge and the finite
width certificate. The proof is credited to Plasma AI.

For three or more defects, products of several defect slopes enter
the cyclic carry sum; bounding each independently loses the contraction
used in (7+). The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/bounded_defect_sketch|bounded-defect
extension sketch]] supplies cyclic Wronskian bounds for both signs and
excludes Wronskian divisibility through three defects. Its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|actual-entrance
extension]] bounds every fixed defect count and excludes integral
quotients through seventeen defects, using Hercher's published all-m
odd-cycle floor at its stated source standing. It subsumes this statement
through a different argument. Unrestricted defect counts remain open;
none of that extension is a premise of this proof.
