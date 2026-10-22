---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/bounded_defect_sketch
title: Cyclic Wronskian bounds for bounded defects
desc: |
  Author-recorded cyclic Wronskian bounds for both conductor signs,
  excluding divisibility through three defects and integral quotients
  through four. The separate actual-entrance argument gives a finite
  bound for every fixed defect count and exclusion through seventeen,
  with its published-source qualifications.
tags: []
sources: []
created: 2026-10-20T00:15:07Z
updated: 2026-10-20T00:15:07Z
---

# Cyclic Wronskian bounds for bounded defects

***

**Standing and target.** Complete author-recorded candidate proof, tier 0,
with no independent verification or allocated claim ID. The theorem below
excludes every positive integral quotient for a cyclic word with one,
two, three or four circuits different from a repeated circuit `C`, with all
parameters and separations unbounded. It subsumes the two-defect target.
The separate
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|actual-entrance
argument]] gives a finite parameter bound for every fixed defect count
and an integral-quotient exclusion through seventeen defects. It uses
more than Wronskian divisibility. None of these families is all of G0.

The starting point is the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/uniform_closure|two-defect
signed-depth argument]]. The new input is a cyclic normalization of the
affine carries. It avoids a naive bound with exponent `(r-1)(log2 3-1)`,
which ceases to be a contraction already at `r=3`. The argument derives
its interfaces directly; the two-defect conclusion is not a premise.

## Statement and exact interface

Use the exponent-word conventions of the uniform-closure page. For an
arbitrary fixed `r>=1`, write

    w=C_1 C^{s_1} ... C_r C^{s_r},
    C=(k,h),  C_i=(k_i,h_i)!=C,  s_i>=0,
    n=sum_i s_i>=1,  m=n+r,
    K=nk+sum_i k_i,  Delta=2^A-3^K>0,
    N=2^(k+h), T=3^k, D=N-T, B0=N-2^k,
    p=T/N, p_i=3^k_i/2^(k_i+h_i),
    B=2^A/Delta, alpha=log2 3, beta=alpha-1.

**Candidate theorem.** If `1<=r<=4`, then `Delta` does not divide
`rho(w)`. More strongly, if `r<=3` and `m>=92`, it does not divide any
of the Wronskians defined below. The four-defect conclusion additionally
uses the published all-m floor specified below; it does not exclude all
Wronskian-divisibility points. The circuits `C_i` need not differ from each
other. The hypothesis `n>=1` ensures that the repeated circuit occurs.

At each defect reading let `x_i` be the positive rational fixed point
and `V_i=D(x_i+1)`. Remove its trailing repeated run to define `W_i`
as `W(C,remaining block)`. The same identities as for two defects give

    Delta | W_i  iff  Delta | W_j    for all i,j,
    V_i=B0+T^(preceding run) j_i,    j_i=W_i/Delta,
    v_2(V_i)=k_i  under these divisibilities.           (1)

For completeness, the rotation step follows from

    2^{A(v)}W(C,uv)-3^{|v|}W(C,vu)=D(uv)W(C,v),

and `gcd(6,Delta)=1`; deleting a trailing `C^q` divides its Wronskian
by the odd unit `T^q` modulo `Delta`. The depth proof uses the first
`k_i` terms of the carry, exactly as on the uniform-closure page.
The expansion through the pair Wronskians has a first summand of
valuation `v_2(W(C,C_i))<=k_i+h_i`; every later summand has larger
valuation, since it contains the factor `2^(k_i+h_i)` and a further
even pair Wronskian. Thus every `W_i` is nonzero. These statements
hold for all signs of the circuit conductors.

Assume the divisibilities in (1). The quantities `V_i` are then
integers of sign `D`, even when the fixed points are not integers.
The whole cyclic product of slopes is

    product_i (p_i p^{s_i})=3^K/2^A=1-1/B<1.          (2)

L328, at its tier-1 standing, supplies `log2 B<L=10+14log2 K`.
The ordinary quotient condition still needs the full conductor
criterion. Excluding (1) is a sufficient, stronger conclusion.

## Cyclic depth bound for a positive repeated conductor

Suppose `D>0`, so `p<1` and all `V_i>0`. In the `V=D(x+1)`
coordinate, the block `C_i C^{s_i}` acts as

    V_(i+1)=q_i V_i+d_i,
    q_i=p_i p^{s_i},
    d_i=D(1-2^(-h_i))p^{s_i}+B0(1-p^{s_i}),
    0<d_i<B0.                                       (3)

There is a cyclic reading at which every proper backward partial
product of the positive `q_i` is at most 1. To see this, put
`a_i=log q_i`, whose sum is negative by (2), and choose a least
partial sum among the positions before the final term. A backward
segment without wrap is the chosen partial sum minus another one,
hence nonpositive. A wrapped segment has the same difference plus
the negative total sum, and is also nonpositive.

At that reading, solving the affine return in (3) gives

    V_i=B sum_(j=0)^(r-1) d_(i-1-j)
                         product_(l=1)^j q_(i-l)
        <r B B0<rBN.                                (4)

Indices are cyclic; the empty product is 1. Let `Z_i=max(N,V_i)`.
Because `2^k_i<=V_i` by (1), `p_i<=V_i^beta/2`. Also `N>=4`
and `beta>1/2`, so `Z_i<=Z_i^alpha/2`. Equations (3) give

    V_(i+1)<V_i^alpha/2+N<=Z_i^alpha,
    Z_(i+1)<Z_i^alpha.

Starting at (4), this proves the finite cyclic bound

    S:=sum_i k_i<H_r log2(rBN),
    H_r=1+alpha+...+alpha^(r-1).                      (5)

The bound depends on `r`, not on the separations or defect parameters.

Choose a longest repeated run `t=max_i s_i`, and begin immediately
after it, so it is the trailing run. Its nonzero integer `j` in (1)
is positive: `Dx=r_C+T^t j>0`, while `r_C<T<=T^t` for `t>=1`.
For each pair, expanding the Wronskian gives
`W(C,C_i)<B0*3^k_i`. Dividing the composite expansion by `Delta`,
discarding internal factors `p^{s_i}<=1`, and using
`p_i<=2^{beta k_i}/2` yields

    1<=j<BN^(1-t) sum_(i=1)^r product_(l=i)^r p_l
         <BN^(1-t) 2^{beta S}.

The last bound uses `sum_(q=1)^r 2^(-q)<1`; every suffix sum of
the positive `k_i` is at most `S`. Combining with (5) and
`1+beta H_r=alpha^r` gives the central inequality

    (t-alpha^r)(k+h)
      <alpha^r log2 B+(alpha^r-1)log2 r.              (6)

Equations (5) and (6) are the proposed general positive-conductor
interface. They are not assertions that their constants close every
`m>=92` for arbitrary `r`.

## At most three defects with positive repeated conductor

Let `1<=r<=3`, `D>0` and `m>=92`. Then `n>=89` and `t>=30`.
In (5)--(6), enlarge `H_r` to `H_3`, `alpha^r` to `alpha^3` and
`log2 r` to `log2 3`.
Use the rational bounds

    alpha^3<41/10,  H_3<26/5,  log2 3<8/5.

Writing `a=k+h`, (6) and (5) imply

    (t-41/10)a<(41/10)L+124/25,
    K=nk+S<(3t+26/5)a+(26/5)(L+8/5).

For `t>=30`, `(3t+26/5)/(t-41/10)<4`. Hence

    K<(108/5)L+704/25<22L+29.

This forces `K<8192`: at 8192 the right side of the last inequality
is 4253, and the derivative of `K-22(10+14log2 K)-29` is positive
thereafter. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/uniform_width.py|complete
finite width certificate]] therefore gives `B<2^11`.
But (6) would then force

    (t-alpha^3)a<(41/10)*11+124/25=2503/50,

whereas its left side exceeds
`(30-41/10)*2=259/5>2503/50`. This is a contradiction.

Thus Wronskian divisibility is excluded for every member with at most
three defects, `D>0` and `m>=92`.

## Negative repeated conductor: the cyclic slope sum

Suppose `D<0`, so `p>1` and `k>=2`. Let `ell_i=s_(i-1)` be the
repeated run preceding `C_i`, with cyclic indices. Define

    u_i=p_i p^{ell_i},  P=product_i u_i=1-1/B<1,
    F_i=1+u_(i-1)+u_(i-1)u_(i-2)+...+
        product_(j=1)^(r-1) u_(i-j),
    R_i=BT F_i.

For `r=1`, `F_i=1`. These are positive rational quantities; the
finite suffix sum satisfies exactly

    F_(i+1)=1+u_i F_i-P.                              (7)

The same cyclic normalization used in (4), now applied to the `u_i`,
gives some `F_i<=r`. It does not assert that every `F_i` is bounded.

All `j_i` in (1) are negative, since `Dx_i<0` and `r_C>0`.
Put `l_i=-j_i>=1` and `Z_i=-V_i>0`. The pair identity gives

    -W(C,C_j)=r_C 2^(k_j+h_j)+D 2^k_j-B0 3^k_j
             <T 2^(k_j+h_j).

Insert these upper bounds in the composite Wronskian expansion and
divide by `Delta`. The suffix products are exactly those in `F_i`, so

    1<=l_i<BT F_i/N^{ell_i},
    N^{ell_i}<R_i,
    2^k_i<=Z_i=T^{ell_i}l_i-B0<R_i p^{ell_i}.         (8)

This direct Wronskian estimate is essential: it keeps the integer
`l_i>=1` at every reading, including zero-length runs.

Put

    delta=log_N p=(alpha k-a)/a>0,  a=k+h,
    gamma=alpha(1+delta)=alpha^2 k/a,
    alpha<gamma<alpha^2<64/25.

Since `p^{ell_i}=(N^{ell_i})^delta<R_i^delta`, the slope bound
`p_i<=2^{beta k_i}/2` and (8) give

    u_i<(1/2)R_i^beta p^{alpha ell_i}
        <(1/2)R_i^{gamma-1}.

Multiplying (7) by `BT` therefore gives

    R_(i+1)<BT+(1/2)R_i^gamma<R_i^gamma.              (9)

For the last inequality, `R_i>=BT>9` and `gamma>3/2`, so
`R_i^gamma>2BT`. Starting at the reading with `F_i<=r`, (9) yields

    sum_i log2 R_i<=H_r(gamma) log2(rBT),
    H_r(gamma)=1+gamma+...+gamma^(r-1).

Summing (8), first in the run coordinate and then in the depth
coordinate, gives the two bounds

    n a<H_r(gamma) log2(rBT),
    sum_i k_i<(alpha k/a)H_r(gamma) log2(rBT),
    K<(1+alpha)(k/a)H_r(gamma) log2(rBT).             (10)

In particular the run lengths cannot be discarded independently of
the slope sums. Equations (7)--(10) are a closed inequality system
for every fixed `r`; whether its constants finish a specified count
is a separate question.

## At most three defects with negative repeated conductor

Let `1<=r<=3` and `m>=92`, so `n>=89`. Since

    H_r(gamma)<=1+64/25+(64/25)^2=6321/625<51/5,
    log2(rBT)<L+(8/5)(k+1),

(10) and `a>=k+1` imply

    89(k+1)<(51/5)[L+(8/5)(k+1)],
    k+1<(255/1817)L<L/7.

Using `1+alpha<13/5` and `k/a<1` in the last line of (10) now gives

    K<(13/5)(51/5)[L+(8/5)(k+1)]
      <(28509/875)L<33L.

Thus `K<8192`: at 8192, `33(10+14log2 K)=6336<8192`, and the
left-minus-right derivative is positive thereafter, exceeding
`1-924/K` by `ln 2>1/2`. The same complete finite certificate gives
`B<2^11`.

Return to the first line of (10) with the actual width, replacing
`L` by 11 in the displayed inequality. It would force

    1817(k+1)<2805,

which is impossible for `k>=2`. This finishes the negative repeated
conductor and the whole `m>=92` range for at most three defects.

## Four defects: finite odd-length caps

Let `r=4` and `m>=92`, so `n>=88` and the longest run has `t>=22`.
The common Wronskian-divisibility antecedent still supplies (5), (6)
and (10). It suffices here to bound `K`: the resulting cap is below
a published lower bound for genuine integer cycles. That last input
cannot be applied to rational points satisfying only the divisibilities.

For `D>0`, put `q=4096/625` and `H=1157/125`. The elementary bound
`alpha<8/5` gives `alpha^4<q` and `H_4<H`. Thus

    (t-q)a<qL+2(q-1),
    K<(4t+H)a+H(L+2).

For `t>=22`, the decreasing ratio `(4t+H)/(t-q)` is at most
`60785/9654<63/10`. Consequently

    K<(315898/6250)L+276523/3125<51L+89.

At `K=16384`, the final right side is `10595`. Its derivative is
less than 1 thereafter, since `51*14/(K ln 2)<1428/K`. Hence

    K<16384                       when D>0.          (11)

For `D<0`, `H_4(gamma)<420169/15625<27`, `a>=k+1` and (10) give

    88(k+1)<27[L+2+(8/5)k],
    k<(135L-170)/224,
    K<(351/5)[L+2+(8/5)k]
      <(3861/28)L+3861/70<138L+56.

At `K=32768`, the last right side is `30416`; its derivative is
less than 1 thereafter, since `138*14/(K ln 2)<3864/K`. Hence

    K<32768                       when D<0.          (12)

Neither cap uses a finite parameter scan or the actual-width certificate.
They hold at the Wronskian-divisibility antecedent itself.

## Small circuit counts and composition

For `m<=91`, a positive integer `rho(w)/Delta` yields an odd cycle
with the exact exponent word, by the dyadic-valuation bridge proved
on the uniform-closure page. Its minimal period has at most `m`
local minima and is nontrivial because `C` occurs and some `C_i!=C`.
Hercher's Theorem 23 therefore excludes it. The source is consumed
as published at the qualified claims-checked standing recorded on
[[../library/hercher_2023_no_mcycles_91/_index|the Hercher card]] and
on the uniform-closure page: the Theorem 21 proof qualification and
unverified computational corollaries remain disclosed. For `r<=3`, the
large-`m` argument uses no Hercher input.

For `r=4` and `m>=92`, use **Hercher, Corollary 24, Table 1, final
row, printed page 16 of the JIS version**: every nontrivial cycle has
more than `7.20*10^10` odd members, for every `m`. An integral quotient
gives a shortcut-map cycle whose given traversal has exactly `K` odd
steps. Its minimal cycle has `K_cycle<=K`, so the published floor
contradicts (11) and (12) even when the word is not primitive.

This is the older all-m row, not the conditional raised floor of
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4]]. The
Hercher card records the statement as claims checked, with the source
proof and computations unverified. The printed proof attributes the
last row to earlier `m`-independent results and Definition 4's published
verification floor; it does not derive that row from Theorem 21 or
Corollary 19. The journal's Definition 4 uses `695*2^60`, the held
arXiv version uses `704*2^60`, and the displayed all-m row agrees.
This source and computation reliance remains part of the four-defect
candidate. It does not use Corollary 29 or a `2^71` verification premise.

This proves the candidate theorem, uniformly in all its unbounded
parameters. The independent review obligation covers the whole
conclusion, including the elementary bridge, L328's exact interface,
the complete finite width certificate and the four-defect source reliance.
Neither the cyclic
normalization nor the finite check alone proves it. The proof is
credited to Plasma AI.

## Remaining bounded-defect target

Equations (5)--(6) and (10) hold for every fixed `r` under the common
Wronskian-divisibility antecedent. That weaker hypothesis permits
rational orbit values, and its coarse height propagation does not close
the uniform exclusion beyond the stated counts. In particular,
`H_5((8/5)^2)` does not let `n>=87` absorb the `k` term. This is a
limitation of these estimates, not an obstruction to the original target.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral
entrance bound]] retains the actual target hypothesis and gives
`2^k_i<=x_i+1` at every defect, without the factor `|D|`. At the first
nonempty repeated run after a normalized reading it also bounds the base
circuit depth. Keeping the smaller propagation exponent at preceding
empty runs then gives

```
K<11(64/25)^r(10+14 log2 K).
```

It holds for every `n>=1`, so no interval of circuit counts below a new
tail threshold is lost. Its finite parameter reduction is valid for every
fixed `r`; the qualified published cycle floor excludes integral hits
through `r=17`. It does not extend the stronger Wronskian exclusion
through `r=3` proved here.

The remaining hard link is control when the number of exceptional
circuits grows. The exponential factor still permits such growth, and
no structural upper bound on actual cycle itineraries is supplied.
The six-defect relaxation family on that page explains why further
magnitude refinement alone does not restore actual entrance integrality.
The relevant repair is to keep that hypothesis before bounding heights,
not to repeat a larger finite census. Whole-conclusion independent
scrutiny remains owed for both arguments at their different scopes.
