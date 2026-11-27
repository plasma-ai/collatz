---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/periodic_coverage
title: "Periodic source charges and unrestricted coverage"
desc: "Fixed periodic parameters admit the same bank with paid coefficients and normalization; growing primitive pasts and general H2 are independent gaps."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:20:00Z
---

# Periodic source charges and unrestricted coverage

***

For a fixed literal past u, write t,o,E_u for its affine data
and Q=3^o-2^t. With ordinary fixed parameters n,C, its root and
endpoint are

```text
R_n=(C*2^(nt)-E_u)/Q,        z_0=(C*3^(no)-E_u)/Q.
```

The root integrality and literal first-boundary guards are additional
hypotheses. They are not replaced by an endpoint congruence. For one
actual future word, let Y=22z+7 and c(2)=81,c(3)=9. Then

```text
Q*2^T(Y_end+c_R)=22C*3^(no+O)+K0*3^O
                  +Q*sum_(r<R)(c_(r+1)-c_r)*2^T_r*3^(O-O_r),
K0=(7+c_1)Q-22E_u.                                    (1)
```

This is the independent periodic derivation of the original-power
bank, not a choice of new C at each cut. Matching adjacent switches
as in [[theory/g2_divergence/L4775_paid_switch_matching/_index|the paid construction]] gives outside-S factors
kappa_S(Q)*K. Before primitive normalization the product charge is

```text
kappa_S(22C)*kappa_S(K0)*kappa_S(Q)^h*product(K),         (2)
```

omitting K0 if zero. Divide by the common outside-S gcd to the
number of coordinates. At two, replacing the source form by the
sum has ratio 2^(v_2(22C)-q), not 2^(-q); Q is odd. All places'
norms must also be retained before choosing primitive coordinates.

For fixed u,C the same fixed-run induction as
[[theory/g2_divergence/L4774_fixed_run_original_power/_index|L4774's conditional proof]] works with constants
depending on u,C,K. In fact 9 divides K0, since Q=-2^t modulo nine
and E_u=2^(t-1) modulo nine. If nonzero, its three-valuation lies
above all switch valuations. For sufficiently large n the leading
power dominates every possible bank, uniformly in the future word.
The finitely many smaller ordinary sources have bounded words at
fixed K by the elementary constant-run estimate. A group containing
K0 need not retain its first two-valuation, but the source bounds
the common two-valuation by the fixed v_2(22C). Each fixed joining
pattern fixes the group coefficient and its normalization. The
finite-pattern argument pays these costs; it gives no uniformity
over u,C or K.

## Guarded fixtures

| Primitive past | n | C | t/o | Accepted future |
| --- | ---: | ---: | --- | --- |
| 23 | 58 | 68 | 7/5 | empty |
| 23 | 59 | 76 | 7/5 | empty |
| 223 | 151 | 268 | 10/7 | 33 |
| 223 | 149 | 352 | 10/7 | 23 |
| 223 | 213 | 940 | 10/7 | 3 |
| 233 | 33 | 2512 | 11/8 | empty |
| 233 | 37 | 2044 | 11/8 | empty |

The four empty futures have only their endpoint guards, no invented
future cuts. The three nonempty futures retain all actual cuts with
the same n,C and all terms of (2). The two nonpower controls instead
use source 7U and pay its entire outside-S core. They do not refute
an ordinary-power input by removing its hypothesis.

## Why growing pasts are a separate obligation

If a primitive actual P5 past word w takes rho to z, set u=w,
n=1 and C=z-rho. Its affine identity gives

```text
Q*rho+E_u=C*2^t,              Q*z+E_u=C*3^o.
```

Thus uniform growing-primitive-period coverage already includes
arbitrary primitive P5 pasts at n=1. A proper-power word uses its
primitive period and repetition count, with its own guards. Merely
increasing n in the fixed 23 or 223 containers does not supply
this obligation. Moving primes of Q into S changes the arithmetic
problem; it cannot discard their cost in (2).

## Whole-target limitations and controls

For unrestricted complete odd/even runs 1^d 0^e, e>=1, in z=x+1,

```text
F_(d,e)(z)=3^d*z/2^(d+e)+1-2^(-e),
c_(d,e)=2^d*(2^e-1)/(3^d-2^(d+e)),
F_(d,e)(z)+c_(d,e)=3^d*(z+c_(d,e))/2^(d+e).
```

At d=e=1 the centre is -2, the multiplier is 3/4 and the ordinary
positive return z=2 has zero centre form. It is the trivial cycle,
not a divergent counterexample. It shows that bounded depth alone
does not provide the expansion and nonvanishing used by the bank.
The finite ordinary depth-four history from z=7623399336584049392
has twelve blocks, T=60,O=48, terminal depth two and twelve finite
pd cones. It has no P5 block. The retained checker verifies this
finite witness, not an infinite H2 history.

The full-joint count alternative also has an exact missing input.
Its endpoint centre is an arbitrary ordinary cofactor. Dividing by
it generally leaves the fixed multiplicative group; adding each
such cofactor to the group makes its rank uncontrolled. A fixed
arity S-unit solution count is not a height bound or a same-source
injection. General HG separately retains an arbitrary source core.

An analytic packaging does not remove the endpoint cost either.
After each P5 block, z=5 modulo nine and v_2(z) is two or three,
so log kappa_(2,3)(z)=log z-v_2(z)log 2. Along a hypothetical
infinite expanding history that cost is asymptotic to log z.
The endpoint is not a negligible-height S-unit substitute. The
pair (2^(-T),3^(-O)) is an S-unit pair, but no fixed nonzero analytic
relation with algebraic coefficients has been constructed from
the moving bank. The qualified ENS near-unit statement is not
consumed here.

Finally, the actual signed depth-two fixed point z=4 has zero
signed centre form. The literal quinary word 332223 takes
14743768 to 214550063188; its two singleton pair cores are 17 and
109. Its real expansion and telescoping identities are not
ternary separation. These native controls are distinct from
the two ordinary nonpower fixtures.
