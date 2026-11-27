---
name: theory/g1_tower/L832_inverse_spine_localization
desc: |
  An inverse join with bounded excess over its necessary height cost
  can leave a long odd spine only near its beginning in forward time.
  A signed integer shadow gives an exact finite-prefix reduction;
  ternary approximation to zero or one gives a separate inverse-depth bound.
tags: []
sources: []
id: L832
statement: |
  Let T(z)=(3z+1)/2 for odd positive z and T(z)=z/2 for even z.
  Let U(z)=(3z+1)/2^v2(3z+1) on positive odd integers.
  All step counts and exponents are integers.
  Let y,N be odd integers with 3<=N<=y,
  let 1<=D<v2(y+1), and put x=T^D(y). For a positive odd z and
  k>=0 write J_k(z;N)={positive odd m<N : U^k(m)=z}.
  Define r0=min{r>=0 : 3^r(N-1)>=2^r(y+1)}. For s>=0 let
  H_s=max({0} union {h>=1 : 3*2^(2h+s)<2*3^(h+s)}).
  Then J_k(x;N) is empty for k<D+r0, and, for every r>=r0
  and s>=r-r0,
  J_(D+r)(x;N)=union_(0<=h<=min(D,H_s)) J_(h+r)(T^h(y);N).
  H_0=H_1=0, and 2H_s<3(s-1) for s>=2. More precisely, on any
  actual positive odd inverse path z_0=x,
  z_i=(2^b_i*z_(i-1)-1)/3, with b_i>=1 and z_(D+r)=m<N,
  write B_i=sum_(j<=i)b_j, S_i=B_i-i, u=(y+1)/2^D.
  For i<=D the numbers q_i=2^B_i*3^(D-i)*u-z_i are positive
  odd integers, with q_0=1, q_i=(2^b_i*q_(i-1)+1)/3 and
  q_i<=2^S_i. If the first b_i>1 occurs at i0<=D, put
  h=D-i0+1 and S=S_D. Then q_i>1 after departure, those h
  values are distinct, 2^S>=3*(4/3)^h,
  2^r*(2^S*y+2)<=3^r*(N-1), and
  2^(r+1)*(y*(h+1)+1)<=3^r*(N-1).
  If there is no departure in the first D steps, z_D=y.
  Independently, J_(D+r)(x;N) is empty whenever
  0<=r<=max(v3(y),v3(y-1)).
  All statements concern finite actual integer paths; no H1 or
  convergence assertion is made. [map: shortcut T and accelerated U]
status: proved
tier: 0
lean: Collatz.L832.claim
depends_on: []
created: 2026-10-21T17:22:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L832_inverse_spine_localization

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L832_inverse_spine_localization/_proof|_proof]]: A positive signed shadow prices departures from an odd spine.
Its product identity gives linear localization in the height excess;
integer transport near ternary anchors zero and one forbids shallow joins.

[[theory/g1_tower/L832_inverse_spine_localization/evidence/_index|evidence/]]: Exact inverse searches compared with forward iteration, signed-shadow
identities, both ternary anchor barriers, actual smaller joins and
natural finite pd controls with whole-future certificates.

***

## Significance

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/spine_lifting/_index|adaptive inverse-lifting attack]]
tries to turn a long actual odd run into a smaller seed sharing the same
future. This result removes the redundant portion of that run from every
inverse search with a specified excess over the necessary height cost.
The remaining forward prefix has length less than three halves of one
less than that excess, regardless of the original run length; excess
zero or one permits no departure.

The target bound remains the original `N`. A predecessor below a later
orbit value need not be below `N`. The result applies to all admissible
inverse words, including changes of exponent parity and paths with large
intermediate values.

The depth obstruction at `y=1 mod 3^A` also applies to ternary units.
Together with
[[theory/g1_tower/L830_ternary_prescribed_pd_completion/_index|L830's prescribed natural completions]]
it supplies arbitrarily deep natural pd controls that defeat every
fixed allowance of extra inverse steps. Such finite controls do not
refute a selector using an entire H1 future.

## Proof

The
[[theory/g1_tower/L832_inverse_spine_localization/_proof|proof retains the signed shadow, the complete carry and every integer guard]].
It uses no conjecture about the negative Collatz map. The finite shadow
paths already have a proved forward endpoint at its fixed point one.

The `-1` in each inverse step is the literal forward `+1` carrier. It
becomes `+1` in the signed shadow and a positive carry in the
ternary-divisibility argument. These signs cannot be discarded.

`D` counts consecutive odd transitions inside a run, `r` counts additional
inverse odd steps, and `s` measures the excess over `r0`; none is a keyhole
ladder index. The result detects or shortens existing joins. It does not
force one, bound the excess needed by a natural H1 source, or prove a
keyhole conjunct.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L832_inverse_spine_localization/evidence/main.py
```

The evidence checks the inverse search against forward iteration, the
literal signed identities, the finite-prefix reduction, actual successful
joins and natural controls for the height obstruction. The universal
statements rest on the written proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named in the
`lean:` field, `Collatz.L832.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit are retained, and no independent verification is asserted, so
the tier stays as recorded.

## Roadmap

The stated arithmetic reduction and depth obstruction are proved. The
linked G1-K attack still needs a smaller join on the same complete H1
future, with a justified inverse length and height allowance.
