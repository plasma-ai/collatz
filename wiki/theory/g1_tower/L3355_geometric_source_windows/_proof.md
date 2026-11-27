---
name: theory/g1_tower/L3355_geometric_source_windows/_proof
desc: "The coefficient recurrence proves the geometric window, and actual source divisibility supplies its full precision."
tags: []
sources: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:06:38Z
---

# theory/g1_tower/L3355_geometric_source_windows/_proof

## Full source and geometric window

For the shortcut map with odd multiplier a and increment eta, let e_m be the number of even steps after m odd steps and before the next odd step. Set J_m=sum_(i<=m)e_i and J_-1=0. Let z_m be the odd state after those even steps, and retain

    Y=(a-2)x_0+eta, V_m=(a-2)z_m+eta,
    f_m=eta 2^J_(m-1)(2^e_m-1),
    S_m=sum_(i<=m) f_i (2/a)^i.

The affine branch recurrence gives Y+S_m=2^(m+J_m)V_m/a^m. Thus

    W=(Y+f)/(1-aq/2), W_m=2^J_m V_m.

For arbitrary formal f and Y, not requiring an orbit, put U=PW. In

    (1-aq/2)U=P(Y+f),

the coefficient at k>n is [Pf]_k. The coefficients for n<k<N vanish precisely when U_k=(a/2)U_(k-1). This proves the geometric window characterization. Evaluate the degree-n truncation of this identity at q0=2/a: its left side telescopes to q0^n U_n and its right side is YP(q0)+C(q0). Multiplication by a^n proves the value identity. Consequently zero value is equivalent to U_n through U_(N-1) all vanishing. Reversing the coefficients of P gives the stated current-row kernel.

## Precision requires the source valuations

For P with integral coefficients on an actual source, monotonicity of J gives

    v2([PW]_N)>=J_(N-n),
    v2([Pf]_N)>=J_(N-n-1).

The coefficient identity at N is

    a[PW]_(N-1)=2([PW]_N-[Pf]_N).

Since a is odd, its right side has valuation at least 1+J_(N-n-1). The geometric window and value identity give

    v2(Yw_1+w_2)
      =N-1+v2([PW]_(N-1))
      >=N+J_(N-n-1).

The same argument permits odd coefficient denominators; complete odd division cannot change a dyadic valuation. Bare integrality of W alone would not supply the J term. The argument uses the source of the same integer orbit, with f_0 and every intervening even gap retained.

## Matching future words and periodic comparisons

After p prescribed steps with o odd symbols, the branch map is

    x -> (a^o x+eta C)/2^p.

If two integer states realize this word, subtracting shows that 2^p divides their difference, because a is odd. If the next parities differ, their states after p steps differ by an odd integer; the original difference has valuation exactly p. Distinct integer states therefore differ in absolute value by at least 2^p. Injectivity is required to apply this nonzero bound along one trajectory.

If a length-l word u occurs at t, substituting its branch map proves

    (2^l-a^o)x_t-eta C_u=2^l(x_t-x_(t+l)).

If the future at t agrees with u repeated through exactly p>=l symbols, the futures at t and t+l agree through exactly p-l symbols. Hence their periodic and pair margins are equal. Infinite periodic matches and finite words whose comparison reaches the stored boundary are not resolved finite pairs. Equal real values are also omitted from a nonzero separation test.

This identity covers the specified periodic comparisons. General support-two contact vectors and higher bounded-support vectors need not arise this way. No universal sparsity obstruction follows.

## Controls

All identities hold for a=3, eta=-1 and a=5, eta=1. At a=5 the bank is Y=3x+1 and must satisfy Y=1 modulo three. Positive 3x-1 cycles need not have distinct states, so the nonzero integer-pair bound cannot exclude a repeated state. This argument retains the original bank and makes no inference from a changing family of finite integer seeds.
