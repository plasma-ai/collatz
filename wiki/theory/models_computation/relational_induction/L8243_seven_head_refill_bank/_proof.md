---
name: theory/models_computation/relational_induction/L8243_seven_head_refill_bank/_proof
desc: "Seven positive original heads supply every phase of a compound refill, with exact word guards and prices."
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# theory/models_computation/relational_induction/L8243_seven_head_refill_bank/_proof

***

Use the native shortcut words E and O, and set

    V=OOOOEOOOEEE, B=EO V^5, A=3^36, D=2^57,
    f(Y)=3^34(9Y+19)/D,
    e=(2,18,9,2,2,3,2), p=(5,1,43277,37,7,10,17),
    H_i(Y)=3^e_i Y-p_i.

The source starts at n=(2^(11r+3)w-47)/3, where r>=13 and w is
positive odd with 2^(11r+3)w=47 modulo 9. Its prefix OOE V^r
reaches 3Y_0-17, Y_0=3^(7r)w. Suppose q>=5 subsequent B blocks
are native, and put Y_j=f^j(Y_0).

## Seven exact transition identities

The seven literal words in the `bank` field of
`wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json`
are R_i in index order. They have length 57 and odd counts
52,27,29,36,37,35,36. For each i, with j=i+1 modulo 7,

    T_B(3Y-17)=3f(Y)-17,
    T_(R_i)(H_i(Y))=H_j(f(Y)).                     (1)

Writing c_i for the carry of R_i, the complete affine certificate is

    k(R_i)+e_i=36+e_j,
    c_i-p_i*3^k(R_i)=19*3^(34+e_j)-D*p_j.

The native guard of each R_i on H_i(Y) is exactly the source B
guard on 3Y-17. To check it, reconstruct the native input residue of
each literal word, add the anchor and invert its odd coefficient modulo
D. The resulting seven residues are the same as
(native_residue(B)+17)/3 modulo D. This proves the entire guard, not
only a selection of positive examples. It also makes every composition
of (1) an advance of actual trajectories.

## Original suppliers

The following seven heads are fixed at the original n. In rows 4 and 5,
write 7r+2=2l+g with g in {0,1}; in row 6 use 7r+3=2l+g.

| Head h | Initial native prefix | Value after that prefix |
| --- | --- | --- |
| 2^(11r-4)*3^3*w-17 | V^(r-1) | (128/81)Y_0-17 |
| 2^(11r-5)*3^4*w-17 | V^(r-1) | (64/27)Y_0-17 |
| 2^(11r-139)*3^88*w-17 | V^(r-13) | (16/27)Y_0-17 |
| 2^(3l)*3^g*w-5 | (OOE)^l | 9Y_0-5 |
| 2^(3l)*3^g*w-7 | (OEO)^l | 9Y_0-7 |
| 2^(3l)*3^g*w-10 | (EOO)^l | 27Y_0-10 |
| 2^(7r+18)*w-1 | O^(7r+18) | 3^18 Y_0-1 |

The initial powers of two supply each whole prefix guard. All displayed
fractions are integers because 3^91 divides Y_0. The seven `suppliers`
entries in the witness file give fixed continuation words, including any
head-only alignment. Their lengths are 292,291,289,285,285,285,285.
Their full affine images are H_i(f^5(Y_0)) at indices

    1,4,0,5,2,3,6,

respectively. The native guard of B^5 on 3Y_0-17 implies the entire
head continuation guard in each row. These are finite congruence and
coefficient/carry checks, performed from the literal words by the evidence.
No assumption about the behavior of a signed rational trajectory is needed.

Thus every member of the bank at Y_5 is reached by one of the seven
original heads. Equation (1) permutes their destinations through every
further native block, proving complete supply at Y_q for every q>=5.

## Uniform whole prices

Each head is positive at r=13,w=1, and the relevant coefficient is
positive. The checker verifies the complete h<n inequalities, constants
included, at r=13 and r=14. Their extension is elementary. In the
first three rows, increasing r by one scales the head and source leading
coefficients by 2^11. The head anchor is 17>47/3, so these inequalities
persist. In rows 4--6, increasing r by two scales the head coefficient
by 2^21 and the source coefficient by 2^22. The two base parities
therefore suffice, including the smaller head anchors. In the final row,
the factors per unit r are 2^7 and 2^11. In every case the positive
coefficient difference makes the whole-value margin smallest at w=1.

These original prices are never recomputed at an intermediate H_i or
Y_j. Even a large intermediate companion remains a tail of its original
smaller positive head. For the separate induction on n=2m-1, the heads
are consequently known convergers under the hypotheses A(t), t<m.

This is complete coverage of the seven phases during a native B run,
not complete merger coverage at a departure. The verification is
author-recorded; twenty literal CRT replays are additional calibrations
of the finite identities, not the reason the result is uniform in r,q,w.
