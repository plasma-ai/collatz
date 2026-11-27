---
name: theory/models_computation/moving_scale_hubs/L5973_boxed_inverse_weight_barrier/_proof
title: "A residue and one valuation cannot supply a boxed inverse power weight \u2014 proof"
desc: "Entirely boxed, known bounded ordinary paths defeat every positive fixed-residue plus burst-valuation power weight."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# A residue and one valuation cannot supply a boxed inverse power weight — proof

***

Put \(D=27Q\). For every integer \(z\ge1\), the actual word 011 gives

\[
8Dz-10\ \longrightarrow\ 4Dz-5\ \longrightarrow\ 6Dz-7
\ \longrightarrow\ 9Dz-10=v.
\]

The first input is even and the middle two are odd. All vertices are positive
and no larger than \(v\), while \(n=8Dz-10<v\). The endpoints are
congruent to \(-10\) modulo \(Q\). Also

\[
n+1=9(8Dz/9-1),\qquad v+1=9(Dz-1).
\]

Each parenthesis is \(-1\) modulo 3, since \(27\mid D\), so both
valuations are exactly 2. The positive multipliers in \(f\) are identical,
and \(s>0\) yields \(f(n)>f(v)\). Inverse superharmonicity along the
three included edges would instead give \(f(v)\ge f(n)\).

These may be chosen as known bounded nonperiodic paths. The element 2
generates the unit group modulo every power of 3: induction from
\(\nu_3(2^{2\cdot3^j}-1)=j+1\) gives full order
\(2\cdot3^j\) modulo \(3^{j+1}\). Thus there are arbitrarily large
\(h\) with \(2^h\equiv-10\pmod{9D}\). Taking
\(z=(2^h+10)/(9D)\) makes \(v=2^h\), whose orbit reaches 1. All four
vertices tend to infinity with \(h\), so no exceptional bounded range
repairs the inequality. They are outside the terminal 1,2 cycle.

The result concerns fixed \(Q\) and arbitrary positive weights on the one
listed valuation. It asserts nothing about weights depending additionally
on the root, the remaining source budget, or a full unit core.
