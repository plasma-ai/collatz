---
name: theory/models_computation/pair_trace/L6055_same_landing_sum_nonvanishing/_refutation
desc: "A guarded same-landing three-row sum at original 27 is nonzero as a coefficient row and vanishes at that unchanged source."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-27T23:58:00Z
---

# theory/models_computation/pair_trace/L6055_same_landing_sum_nonvanishing/_refutation

Use R_i(z)=3^s_i z+C_i, N_i=t_i+1 and K_i=t_i+k_i.
For an odd original n, its half-source is h=(n-1)/2; set
X_i=T^N_i(n), Y_i=T^t_i(h), a_i=s_i-O_h(t_i), and
kappa_i=Y_i-X_i/3^a_i. The first integer of the rational kappa_i orbit
is M_i, reached after k_i steps. Its cleared original row is
G_i(z)=R_i(z)+2^(K_i+1)M_i. Rational parity means parity in Z_2;
every denominator before clearing is an odd power of three.

## A guarded three-row counterexample

Pair nonvanishing does not extend automatically to short integer sums of guarded same-landing rows. The following actual finite prefix is a counterexample.

For the **same original n=27**, at cuts t=6,7,9:

| t | X | Y | s | a | kappa | clearing word | K | M | C_i |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | 161 | 2 | 6 | 4 | 1/81 | 101000101 | 15 | 1 | 925 |
| 7 | 242 | 1 | 7 | 5 | 1/243 | 110110001 | 16 | 1 | 2903 |
| 9 | 182 | 1 | 8 | 5 | 61/243 | 111100001 | 18 | 1 | 9221 |

All original prefixes retain the floor 27. The actual half-source is
13, all three clearing lengths are 9, and their full concatenated carries
are 33595, 68081, 270035 respectively. Thus all the source/clearing
full original affine identities hold. Nevertheless the coefficients

    (c_1,c_2,c_3)=(-160,-28,27)

obey

    sum c_i*2^K_i=0,
    sum c_i*R_i(z)=-729*z+19683,
    sum c_i*R_i(27)=0.                              (22)

The coefficient row is nonzero, is primitive after division by 729,
and the sum of absolute combination coefficients is only 215. There
is no original-source substitution or pre-descent counterexample to
JOIN here: (22) refutes only an automatic nonvanishing rule for signed
sums of guarded rows.

The reason is algebraic, not special to a convergent calibration. For
three rows let t=(2^K_i), A=(3^s_i), B=(C_i) be three-vectors and set

    c=t cross (n*A+B),       Delta=det(t,A,B).

Then c dot t=0 and the resulting coefficient row is

    (c dot A,c dot B)=(-Delta,n*Delta).              (23)

If Delta!=0, this gives a nonzero integer row vanishing at the
unchanged n, whether or not that original later diverges. Division by
the common coefficient gcd is allowed. Its cost is not bounded here
uniformly; (22) supplies a small exact finite example. If a divergent
family had all such determinants zero, that would be a further
structural hypothesis, not the pair theorem's conclusion.

**Repair tested and left open.** Restricting to two rows on a nonperiodic orbit restores nonvanishing; the original-pair content claim gives its exact price. A sign-separated
combination also works: after division by 2^K_i, if all positive-weight
evaluations lie strictly to one side of all negative-weight evaluations,
terminal cancellation cannot make the total value zero. But keeping
that separation while reducing coefficient height is an additional
selection problem. It does not follow from short coefficients or the
full incoming conductor. On the same three cuts, coefficients (-8,8,-1)
give the strictly separated row 5103*z+6603, value 144384 at 27 and
primitive quality 512/1951. This repair passes its first test but
supplies no growing quality. There is no proof here that an unrestricted
short-row family has a paid member outside the evaluation relation
H_A*n+H_B=0. This is the same obstruction that the proposed transfer
was meant to remove, now with a fully guarded finite witness and an
exact rank-three formula.

The full guard replay and the exact three-row witness are checked by [[theory/models_computation/pair_trace/L6054_original_pair_content/evidence/_index|the shared original-row evidence]], which preserves the unchanged source and every clearing word.
