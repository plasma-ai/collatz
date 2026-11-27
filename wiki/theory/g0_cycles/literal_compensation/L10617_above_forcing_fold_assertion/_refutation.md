---
name: theory/g0_cycles/literal_compensation/L10617_above_forcing_fold_assertion/_refutation
desc: "Full repetition-factor cancellation and a minimum above the forcing do not force a proportional native fold."
tags: []
sources: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:34:08Z
---

# theory/g0_cycles/literal_compensation/L10617_above_forcing_fold_assertion/_refutation

***

The assertion is false at b=125. The source starts at 899 and has
word

    (1,1,1,1,1,1,1,1,1,3,1,1,2,1,2,1,1,1,2,1,2,1,1,5,4,
     1,1,1,1,1,1,1,5,1,1,2,1,1,2,2,1,1,1,2,1,1,2,2,1,4,
     1,1,1,1,1,3,4,4,1,1,1,1,1,2,1,2,1,4,2,1,1,3,2,2).

All 74 phases are distinct, odd and positive. Their minimum is 899,
their maximum is 181729, the total exponent is 118, and gcd(899,125)=1.
The complete phase list is retained as mathematical input in the linked
evidence assets and replayed through every row and the last seam. Here

    (k,a)=(37,59),
    D0=126176846412426125,
    E=1026744658194420851,
    125|D0, gcd(125,E)=1.

The source carry is divisible by E and its native forcing is exactly 125.
Nevertheless there is no presented(37,59) integer cycle at this forcing.
For any such cycle with minimum z, multiplying its rows gives

    2^59 = product_i(3+125/x_i) <= (3+125/z)^37.

The right side decreases strictly with positive z. Exact integer powers
show the inequality holds at 6220 and fails at 6221. It suffices to
iterate each odd z<=6220 for exactly 37 actual odd steps and check
both return and exponent sum 59. The complete unpruned check returns
no root. It includes targets of smaller primitive period presented at
these counts. Thus every hypothesis holds and the conclusion fails.

Without min(x)>b, another obstruction is b=191 and source

    e=(2,3,2,1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4),
    x=(47,83,55,89,229,439,377,661,1087,863,695,569,
       949,1519,1187,469,799,647,533,895,719,587,61,187).

It has counts(24,46), reduced counts(12,23), D0=7857167=191*41137,
E=8920049 and exact native conductor 191. The same inequality has
sharp integer bound 246; the complete 12-step, exponent-23 minimum
census is empty. All 463 eligible proper source factors also fail the
endpoint admission test. The minimum 47 is below b, so this does not
refute a fold-or-factor assertion restricted above b.

The b=125 source, by contrast, admits an actual changed-count repair.
At phase 7, u=(1,1,3), endpoints 17371 and 14731, D(u)=5 and C(u)=19.
The endpoint difference -2640 is divisible by 5 and the target is
475 -> 775 -> 1225 -> 475. Its primitive odd period three is below
the ORIGINAL source period 74. There are 16 admitted marked proper
factors in the complete factor check. In unit rational coordinates
this target is (19,31,49)/5; the conductor drops from 125 to 5, not 1.
These counterexamples refute native fold assertions, not L526 or an
ordinary-only selector.
