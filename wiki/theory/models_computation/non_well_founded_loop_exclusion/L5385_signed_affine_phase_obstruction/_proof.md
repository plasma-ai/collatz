---
name: theory/models_computation/non_well_founded_loop_exclusion/L5385_signed_affine_phase_obstruction/_proof
desc: "Zero-bottom carry defects and leading boundaries force every reachable dynamic margin to vanish."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5385_signed_affine_phase_obstruction/_proof

***

This proves
[[theory/models_computation/non_well_founded_loop_exclusion/L5385_signed_affine_phase_obstruction/_index|L5385]].
For a symmetric matrix (x,y,z), positivity implies x,z>=0; when z=0,
it also implies y=0. All six linear carry parts of the fixed phase are
equalities, so only the constant defects need to be considered.

Write z_U=(p_U)_z. In carry order AF, BF, CF, AT, BT, CT, the bottom
coordinates of the defects are

    0, z_F+z_B-z_A-z_T, z_C-z_B,
    z_A-z_B, z_T+z_B-z_C-z_F, 0.

They are nonnegative and their sum is zero. Therefore each is zero,
and there are k,h>=0 such that

    z_F=z_T=k, z_A=z_B=z_C=h.

The A boundary has bottom coordinate h-k, so h>=k. The AF carry
has top coordinate k-h, so k>=h. The B boundary has bottom coordinate
h-2k, so h>=2k. It follows that k=h=0.

Every carry defect now has bottom coordinate zero, and hence middle
coordinate zero. Write y_U=(p_U)_y. The AF, CF, AT, BT and CT
middle equations give, respectively,

    y_A=y_F, y_C=y_F, y_A=y_T,
    y_T+y_B=y_F, y_C=y_T.

Thus y_F=y_T=y_A=y_C=v and y_B=0. The B boundary has bottom
coordinate zero and middle coordinate -v, forcing v=0.

Write x_U=(p_U)_x. The C boundary has top coordinate
x_C-x_F-x_T, which is nonnegative. The weak odd comparison is
x_T-x_C>=0. These give x_F<=0. The even comparison on D is
z+x_F>=0; at z=0 it gives x_F>=0. Consequently

    x_F=0, x_T=x_C.

Each linear map preserves the z coordinate and every translation has
z coordinate zero. Starting from 0 therefore keeps z=0 under every
word. The two dynamic differences there are z+x_F=0 and x_T-x_C=0.
Neither parity can provide a strict step on a reachable numeral.
