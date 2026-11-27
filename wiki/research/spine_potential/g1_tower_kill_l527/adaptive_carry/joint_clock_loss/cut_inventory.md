---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cut_inventory
desc: Exact joint cut capacities, their bridge overlaps, and the original-source root in the cross-endpoint congruence repair.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:40:20Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cut_inventory

Use the complete rows and bridge tolls of the [whole-target sketch](_index.md):

```text
2^K_(j,k) m_k=3^D_(j,k) m_j+E_(j,k).
```

At a fixed terminal k put B=out(m_k), F_j=out(E_(j,k)) and
g_j=gcd(out(m_j),B), where out removes the powers of two and three.
[[theory/g1_tower/L3785_complete_cut_content_profile/_index|L3785 proves
the exact joint profile and inventory formulas]]:

```text
g_j=gcd(B,F_j),
gcd(g_j,g_l) | out(E_(j,l)),                         j<l,
product_(j in J) g_j
 | B product_(j<l in J) gcd(out(m_j),out(m_l)).       (1)
```

For a fixed number of earlier cuts in a window whose bridge tolls have
logarithms o(N), the last formula implies sum log_2 g_j<=log_2 B+o(N).
One sufficient condition is that every relevant full bridge has
K_(j,l)+d_j=o(N), since

```text
E_(j,l)<=(l-j)3^D_(j,l)2^K_(j,l),
D_(j,l)<=K_(j,l)+d_j.
```

This is an upper inventory bound. It supplies no large g_j at a useful
cut. A short terminal block does not make bridges between arbitrary
earlier cuts short. Nor does adjacent coprimality remove the pair factors:
L3785's actual seed 5832699 has cut gcds 85 and 17, terminal outside bank
2335715 with just one factor 17, and all adjacent banks coprime.

## Simultaneous finite capacities

For one complete finite word, let I=lcm F_j and fix a realizer M_*.
The parity-preserving translation

```text
M(t)=M_*+2^(K+1)t,
m_k(t)=m_k(*)+2*3^D t,                 t>=0
```

attains every endpoint residue modulo I. Thus its profiles are exactly
(gcd(r,F_j))_j for r modulo I. The residue zero saturates every capacity
at once. Any proposed finite independence of these cut demands must be
consistent with this simultaneous saturation.

The exact evidence tests both the regular ramp d_i=5+i with single even
gaps and the complete shallow-burst ramp
d_i=7+6i, stretch 0(110)^((d_i+8)/3), at 4, 8 and 12 resets. At 12
resets their clocks are 150 and 1140, while the logarithms of their
saturating original banks are approximately 1457.76 and 11504.92.
Those source prices are retained. Constant-depth controls also share
the bridge factors 17, 78697 and 8044028928955 among separated cuts,
while adjacent banks remain coprime. The generating formulas and parity
checks, rather than cached output, are in the
[evidence entry point](evidence/_index.md).

These examples vary the original integer across words and demands. They
decide the finite near-coprimality proposal, not the fixed-source H1
supplier. The surviving repair must couple distinct endpoints of the
same original integer or impose additional arithmetic structure.

## Cross-endpoint congruences

If H_k is prime to six and required to divide m_k, the full prefix gives

```text
M = R_k := -3^(-D_(0,k)) E_(0,k)       (mod H_k).    (2)
```

For j<k, subtract these residues modulo h=gcd(H_j,H_k). Composition
E_(0,k)=3^D_(j,k)E_(0,j)+2^K_(0,j)E_(j,k) shows that their difference
is a unit times E_(j,k). Hence the residues are compatible exactly
when h divides E_(j,k). The bridge restriction survives the Chinese
remainder theorem.

On an actual source write the combined congruence M=R modulo
L=lcm H_k. Every pair (U,V) with UR+V=0 modulo L satisfies
UM+V=0 modulo L. If |U|M+|V|<L, then UM+V=0 exactly. The direction
(1,-M) is always present. A large modulus has not supplied a small
nonzero evaluation.

An actual replay from x_0=131071 keeps M=1 through all endpoints. Its
all-cut content demands at endpoints 4, 7, 12 and 14 are respectively
(H_k,R_k)=(103,1),(7,1),(77,1),(65,1). Their combined modulus is 515515.
All 121 lattice pairs in |U|,|V|<=60 evaluate to zero. This is a finite
test of the displayed root mechanism, not a universal prohibition of
cumulative arithmetic.

**Standing.** The profile, inventory and congruence identities are proved
at author standing. Deleting the overlap charge is false. Inferring a
nonzero small form merely from a growing modulus is unjustified. The
useful adaptive-cut content supplier remains open. The
[rational-center repair](rational_centers.md) explicitly preserves
nonzero signed residuals and then prices their coefficients.
