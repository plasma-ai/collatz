---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/switch_profiles
title: Exact switches on two ordinary integer histories
desc: Full fixed-parameter histories retain every signed target change and their nonzero endpoints.
tags: []
sources: []
created: 2026-10-26T06:13:25Z
updated: 2026-10-26T06:13:25Z
---

# Exact switches on two ordinary integer histories

***

These are literal histories of single ordinary integers, using the definitions
in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/_index|the family argument]].
They test the identity of
[[theory/g2_divergence/L4050_signed_terminal_bank_denominator/_index|L4050]]
without replacing the endpoint by zero. Their small futures are not new
all-parameter exclusions.

For prefix data (T,O,E), put U=3^(3a+2),
F_2(y)=y+4, F_3(y)=11y+8, and

```text
A(w,d)=1-22(c_d E+h_d 2^T)/(7 c_d 3^O),
U=A_initial + sum_switches epsilon*(72/7)*2^T/3^O
              +22*2^T*F_d(y)/(7*c_d*3^O).
```

Here (c_2,h_2)=(1,4), (c_3,h_3)=(11,8); epsilon is positive for 2 to 3.
One may include the switch at the terminal anchor, or retain the old target
with its old linearizer. Mixing the two conventions changes the identity.
The terminal switch adds neither a counted run nor the exit block.

## Four nonempty runs

At a=40806, k=122420, the seed has 194030 bits. Its accepted word is 3232,
of time fourteen. Its last anchor has depth three, and the next block exits
to depth zero. All four switches, including the terminal one, give:

| preceding time | preceding odd count | new target | old precision | new precision | new height |
| --- | --- | --- | --- | --- | --- |
| 4 | 3 | -155/21 | 7 | 10 | 155 |
| 7 | 5 | -53/27 | 10 | 14 | 53 |
| 11 | 8 | -26401/5103 | 14 | 17 | 26401 |
| 14 | 10 | -106537/45927 | 17 | 19 | 106537 |

The positive terminal term is exactly U-A at each chosen prefix. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/_index|evidence entry point]]
reconstructs the full integer from a, so no external fixture or modular-only
surrogate is required.

## Five nonempty runs

At a=1778076, k=5334230, the seed has 8454553 bits. The accepted word
2232232 has time 23 and five runs. Its terminal depth is three. The targets
are:

| preceding time | preceding odd count | new target | new precision |
| --- | --- | --- | --- |
| 6 | 4 | -31/9 | 13 |
| 10 | 7 | -14051/1701 | 19 |
| 16 | 11 | -613843/137781 | 23 |
| 20 | 14 | -24962369/3720087 | 26 |
| 23 | 16 | -157552457/33480783 | 29 |

The denominator's 3-adic order is O-2 in every row, irrespective of the sign
of the last switch. This is finite support for the all-length proof, not a
replacement for it.

## Real variation and rational height

Let P_i=2^(T_i)/3^(O_i), S_i=E_i/3^(O_i), and
R_i=P_i*y_i=Z+S_i. A complete block contributes S_i-S_(i-1)=P_i/2.
Each switch magnitude is (72/7)*P_i. Therefore

```text
sum_switches |delta_i| <= (144/7)*(R_m-Z) < 576/7.
```

The last strict inequality uses S_m<4, as in the convex-combination proof
of L4050. Bounded real variation coexists with an unbounded reduced
base-three denominator. It does not provide the missing height saving.

For initial depth three, a useful normalization is

```text
(7*3^k+9)/72 = sum_switches epsilon*2^T/3^O + (7/72)*terminal.
```

Replace 9 by 81 for initial depth two. The terminal term here is precisely
the one in the displayed bank; it is positive and of size comparable to U.
