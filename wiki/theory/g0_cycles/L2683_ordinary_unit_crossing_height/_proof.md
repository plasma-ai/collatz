---
name: theory/g0_cycles/L2683_ordinary_unit_crossing_height/_proof
desc: "An ordinary primitive unit source must cross its signed half-difference at absolute half-height at least three."
tags: []
sources: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# theory/g0_cycles/L2683_ordinary_unit_crossing_height/_proof

***

All indices extend along the cycle. Put P_i=2^ell_i*x_i and
Q_i=2^r_i*x_(i+t). Direct substitution in the two ordinary recurrences gives

```text
2^alpha_i*U_(i+1)=3U_i+2^ell_i-2^r_i,
U_(i+t)=-U_i, h_(i+t)=-h_i.
```

When H_i>0, one of P_i,Q_i is odd and the other has valuation H_i, so U_i
is odd and nonzero. When H_i=0, U_i=0 would mean x_i=x_(i+t), contrary to
primitivity. Thus every U_i is nonzero. Antiperiodicity forces an odd number
of sign crossings in every half-period.

At height zero the forcing difference is zero and no crossing is possible.
At positive height it is 1-2^H<0, so a crossing must go from U_i>0 to
U_(i+1)<0. At negative height exchange the paths; both h and U change sign.
Consequently every crossing has the orientation in the statement, and

```text
0<3u+1<2^H, u positive odd.
```

The smallest possible u is one, giving H>=3. Set k=v_2(3u+1). The strict
inequality gives k<H. Since x_i=2^H*x_(i+t)+u,

```text
3x_i+1=3*2^H*x_(i+t)+(3u+1)
```

has exact valuation k. Therefore e_i=k. The other physical exponent f is
at least one, so h_(i+1)=H+f-k>=2. Both ell_i and ell_(i+1) vanish, giving
alpha_i=k. This also makes U_(i+1) odd. A primitive source has a crossing,
so max H<=2 is impossible.

If max H<=3, every crossing has H=3,u=1,k=2 and U_(i+1)=-1. This
restricts the minimal case but does not classify the paths between crossings.

## Controls and integrality

Ordinary membership gives the nonzero integer lower bound u>=1 and its odd
parity. The denominator-11 and denominator-24917 near-sources fail it;
the denominator-1753 near-source has abs(U)>1 everywhere but still fails
integer membership. Rational unit sources with ordinary U can obey the
crossing restriction while their S is nonordinary. The restriction is not a
replacement for the second conductor.

Literal local examples are

| Map | Initial physical pair | Next pair | Exponents | h transition | U transition |
|---|---|---|---|---|---|
| 3x+1 | (25,3) | (19,5) | (2,1) | 3 to 2 | 1 to -1 |
| 3x-1 | (7,1) | (5,1) | (2,1) | 3 to 2 | -1 to 1 |
| 5x+1 | (9,1) | (23,3) | (1,1) | 3 to 3 | 1 to -1 |

The negative forcing reverses the alignment of U and h; multiplier five
changes the minimal crossing exponent. Thus the complete interface does
not apply verbatim to both maps. The primitive control cycles have totals
(1,1),(2,3),(7,11) for 3x-1 and (2,5),(3,7),(3,7) for 5x+1. None is a
primitive even-even antecedent. Doubling gives U=0 and loses primitivity.
