---
name: theory/models_computation/L11864_uniform_filtered_arc_obstruction/_proof
desc: "No single nonannihilating integer filter puts all no-000 binary tails into one closed torus arc of width one ninth; proof."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# theory/models_computation/L11864_uniform_filtered_arc_obstruction/_proof

***

**Standing.** Author-recorded.

Write r=9/8. For an integer polynomial c(x)=sum_(j=0)^d c_j x^j,
the filtered tail C(e)=sum_j c_j z_j has coefficient sequence

    u_i=(1/9) sum_(j<=min(i,d)) c_j(8/9)^(i-j),
    C(e)=sum_(i>=0) u_i e_i.

The sequence is absolutely summable, and u_(d+j)=u_d(8/9)^j.
Also u_d=(1/9)(8/9)^d c(r), so u_d is nonzero.

For each integer c with c(r)!=0, let i
be the first index with u_i not integral. Such an index exists: otherwise
the integer tail u_(d+j)=u_d(8/9)^j tends to zero, forcing u_d=0 and
c(r)=0. Since previous u's are integers, u_i is a nonintegral multiple
of 1/9. Its circular distance from zero is at least 1/9.

Choose J>max(d,i+2) with 0<|u_J|<1/90. In an all-one context, the two
independent isolated flips at i,J preserve no 000. The four C values
differ, up to common translation and sign, by

    {0,u_i,u_J,u_i+u_J} mod1.

If the circular distance of u_i exceeds 1/9, its pair already fails
the arc cover. At distance exactly 1/9, the tiny nonzero second flip
makes the four-point covering width strictly larger than 1/9. A shared
nonconstant tail may be appended without changing their differences.
Thus neither the full shift nor no-000 admits one uniform filter/arc
certificate of this width.
