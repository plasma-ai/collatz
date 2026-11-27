---
name: theory/g2_divergence/L4750_joint_cut_lattice_height/_proof
title: Proof of the scoped cut-lattice identities
desc: The exact power remains in the lattice metric; integer elimination supplies no uncharged short vector.
tags: []
sources: []
created: 2026-10-27T09:01:43Z
updated: 2026-10-27T09:01:43Z
---

# Proof of the scoped cut-lattice identities

***

Use the notation of the statement. The affine identity gives

```text
lambda*2^T_j*y_j = c*3^O_j*P + D_j.
```

The vectors e_1=(1,-1,0) and e_2=(P,0,-1) form an integral basis of
{v in Z^3:v dot (1,1,P)=0}: a vector (a,b,c') in that plane is
(-b)e_1+(-c')e_2. Consequently

```text
v_j = D_j e_1 + c 3^O_j e_2.
```

Splitting the affine composition at cut i gives

```text
E_j = 3^(O_j-O_i) E_i + 2^T_i E_ij,
D_j = 3^(O_j-O_i) D_i + lambda 2^T_i E_ij.
```

Subtracting the rows proves the stated elimination identity. Since
e_1 cross e_2=(1,1,P), the determinant in basis coordinates gives

```text
v_i cross v_j
 = c(D_i 3^O_j-D_j 3^O_i)(1,1,P)
 = -c lambda 3^O_i 2^T_i E_ij (1,1,P).
```

In an integer combination, beta is an integer multiple of c 3^O_min.
If beta is nonzero its absolute value is at least |c|3^O_min.
For v=alpha e_1+beta e_2, the **sum** of the first two coordinates is
beta P. Hence 2||v||_infinity>=|beta P|, proving the height bound.
For a nonempty subword, the last carry update gives
E_ij=2^(T_ij-1) modulo three. Thus its three-adic valuation is zero.
In particular, the third minor has valuation
v_3(c lambda)+O_i+v_3(P).

Terminal integrality of a fixed word implies integrality at every earlier
cut: split its carry and reduce modulo the earlier power of two, which the
remaining power of three cannot cancel. Integrality of the next block forces
v_2(y)=d. If the terminal endpoint is also of depth two or three, all cuts
have their literal prescribed guards. These equivalent constraints do not
remove the full endpoint values from a certificate.

For example, P=3^470 and P'=3^470+22*2^8 give
z=7(P-1)/22 and z'=z+7*2^8. Both have depth two and follow one depth-two
block to a depth-two endpoint. Both P residues modulo 128 are 25, whereas
P'=1 modulo three and v_3(P)=470. The exact cut recovers P and distinguishes
these integers. Thus the lattice calculation cannot imply that every
certificate using cut values sees only the terminal congruence. The shifted
integer is not a counterexample to a theorem requiring P to be a power.

The algebra also holds for the 3x-1 cycle and a literal 5x+1 prefix, with
the corresponding base and signed carry. It therefore supplies no exclusion
on its own. Positivity of one ordinary orbit supplies the legal cuts; none of
the row manipulations converts finite cylinders into an infinite orbit.

**Verification record.** This is a self-contained author derivation. The
linked evidence replays the exact identities on the stated finite histories;
it does not certify a universal separation or independently review the proof.
