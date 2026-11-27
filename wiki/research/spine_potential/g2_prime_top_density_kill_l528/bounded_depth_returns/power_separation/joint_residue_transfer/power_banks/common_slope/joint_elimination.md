---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/joint_elimination
title: "Two-sided cuts still give one cylinder"
desc: "Least binary and ternary cofactors combine to the original affine word; a paid repair retains the general source core."
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# Two-sided cuts still give one cylinder

***

Let a nonempty departure-valid past v have data (t,o,E), and put
rho=-E*3^(-o) mod 2^t, the least nonnegative representative.
It is a nonzero multiple of four, so rho<=2^t-4.
The reverse maps imply 0<E/3^o<4. Hence

```text
0<z=(3^o*rho+E)/2^t<3^o.
```

Thus z is also the least positive ternary residue
E*2^(-t) mod 3^o. Only candidates with z in D enter the
past-and-future problem.

For an actual future w with data (T,O,F), elimination gives

```text
2^(t+T)*z_end-3^(o+O)*rho=2^t*F+3^O*E=E(vw).       (1)
```

Its integrality is exactly

```text
rho=-E(vw)*3^(-o-O) mod 2^(t+T).                    (2)
```

A specified integral final composition forces earlier integrality:
at the last block the extra term is divisible by the earlier
two-power, and the odd multiplier can be cancelled. Induction
recovers each nested departure cylinder. A terminal depth guard
adds the next block cylinder. The bound rho<2^t selects the
zero lift of the shorter cylinder; it supplies no second
independent congruence. The principal coefficients in (1)
are coprime, so there is no common primitive-gcd refund.

Two ordinary witnesses retain the same rho at all cuts:

| b | rho | Past word | Future |
| ---: | ---: | --- | --- |
| 56 | 1239718501984936 | 322223233222332 | 2322 |
| 83 | 15769285956287090538216 | 3323222333222322333222 | 2222323 |

Their past endpoints are 82633942544761436 and
12136127013995074894872572, and their future endpoints are
198545396863835372 and 62277373503686080500326636.
The combined carries have 73 and 112 bits. The outside-{2,3,11}
cores of 22rho+7 are 27273807043668599 and
346924291038315991840759. The
[evidence](evidence/_index.md) recomputes all these identities
and guards from the displayed ordinary roots.

Keeping both banks as separate coordinates preserves their
opposite place roles, but elimination still gives (1), and
the unreduced vector pays both banks and the full root core.
No subcritical estimate for that charge is proved. A missing
input is an arithmetic relation between the two ordinary
cofactors beyond their least-residue definitions.

## Scope of two other unsuccessful estimates

For a single power-bank switch cut write
A=7*3^(N+O), M for its nonzero bank and q=v_2(A+M).
Assuming abc, removing the common factor (which divides 63)
and using rad(A)|21, rad(A+M)<=2(A+M)/2^q gives the loose bound

```text
q <= (1+epsilon)log_2(42 rad|M|)
       +epsilon log_2(A+M)+K_epsilon.
```

The size estimate |M|<=657*3^O yields only a next-run recurrence
with coefficient (1+2epsilon)(3/4)log_2(3)>1 on the preceding
time. Such an inequality permits arbitrarily many geometrically
growing runs. This particular radical-by-size relaxation does
not prove W6; a sharper joint radical estimate is unproved.
This is a conditional calculation, not a consumed abc premise.

Likewise the displayed Cauchy--Schwarz/Parseval estimate in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/joint_counts|joint-count analysis]]
leaves an error on the scale 2^(0.2718b). That failure concerns
that norm bound, not every harmonic estimate. Controlling the
actual paired frequencies could fall outside it.

The elimination algebra has signed and quinary analogues.
The signed cycle has a zero centre form; the quinary real
expansion cannot supply ternary arithmetic separation. No
whole-method impossibility is inferred from these calculations.
