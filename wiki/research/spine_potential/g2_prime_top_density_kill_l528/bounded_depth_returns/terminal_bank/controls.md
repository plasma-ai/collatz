---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/controls
title: Control maps and the root arithmetic they retain
desc: The signed bank transports to odd affine maps, but the depth-two negative-offset cycle and the positive five-map lattice block an automatic conclusion.
tags: []
sources: []
created: 2026-10-26T06:13:25Z
updated: 2026-10-26T06:13:25Z
---

# Control maps and the root arithmetic they retain

***

For the map qx+c, with odd q and c in {1,-1}, use the ordinary-integer
coordinate z=(q-2)x+c. Its depth-d affine return is
f_d(z)=(q^d*z+c*2^d)/2^(d+1). Define

```text
C_d=q^d-2^(d+1), H_d=c*2^d, F_d(z)=C_d*z+H_d,
2^T*y=q^O*z0+E,
zeta(w,d)=-(C_d*E+H_d*2^T)/(C_d*q^O),
kappa=H_2/C_2-H_3/C_3.
```

Direct substitution, with epsilon positive at a 2-to-3 switch, gives

```text
z0=zeta_initial+kappa*sum_switches epsilon*2^T/q^O
                  +2^T*F_d(y)/(C_d*q^O).              (Q)
```

The signed-bank algebra alone is therefore map-uniform. The following tests
explain why it cannot be promoted to a universal exclusion argument.

## The vanished linearizer for 3x-1

For q=3,c=-1, the actual depth-two cycle has z=x-1=4 and

```text
f_2(4)=(9*4-4)/8=4,  F_2(4)=4-4=0.
```

The terminal term in (Q) vanishes on this positive cycle. The positivity
argument for 3x+1 explicitly uses the plus sign; a transport that retained a
nonzero terminal term here would be false.

## The positive lattice for 5x+1

For q=5,c=1, one has z=3x+1, so the correct integer lattice is z=1 modulo
three, and

```text
(C_2,C_3)=(17,109),  kappa=4/17-8/109=300/1853.
```

The positive integer z0=14743768 follows the actual word 332223 and ends at
depth two. Every anchor remains in the lattice. The three signed switches,
including the terminal switch, and the positive terminal term satisfy (Q)
exactly. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/_index|evidence entry point]]
checks the coordinate, depths, integrality, and bank simultaneously.

There is additional arithmetic in the special root normalization. Start from

```text
R_a(q)=(C*16^a-8)/(q^3-16).
```

Applying depth three a times and then depth two gives

```text
Z_a(q)=[C*q^(3a+2)+4*(q^3-2*q^2-16)]/[8*(q^3-16)].
```

To make the numerator a constant multiple of q^(3a+2)-1 requires
C=4*(16-q^2*(q-2)). At q=3 this is 28 and gives the positive family of the
main argument. At q=5 it is -236, giving negative roots and endpoints.
Furthermore an integral q=5 root is one modulo three only when C=0 modulo
three; -236 is one modulo three. This normalization loses both positivity
and the required integer lattice under transport.

The distinction identifies arithmetic unavailable to the control map. It
supplies no new estimate for 3x+1. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/exact_power_gap|exact-power separation problem]]
still has to be solved; the bare identity (Q) cannot solve it by itself.
