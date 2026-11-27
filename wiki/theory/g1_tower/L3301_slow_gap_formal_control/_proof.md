---
name: theory/g1_tower/L3301_slow_gap_formal_control/_proof
desc: |
  A formal H1 word has short good rows and real convergence while every fixed prime-power reduction is polynomial.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# theory/g1_tower/L3301_slow_gap_formal_control/_proof

***

Let a formal word consist of d_j odd steps followed by g_j even
steps, j>=0. At shortcut time t its depth is the remaining odd-run length
on an odd position and zero on an even position. Define score 3d(t)-2t;
a position is present-dominated (pd) when its score is at least every
future score. H1 means that depths at all sufficiently late pd positions
exceed each fixed bound. This is a statement about a formal word, not
about an infinite ordinary-integer orbit.

## The slow-gap construction

**Proved counterexample to the structural inference, not to H1's
one-integer premise.** Set d_j=j+100. Choose m_j as the largest positive
integer with 2 lcm(1,...,m_j)<=sqrt(j+100), and put

    g_j=2 lcm(1,...,m_j).

Then g_j<=sqrt(d_j), m_j tends to infinity, and all g_j are even.
The literal reset coefficients are

    c_(p_j)=(2^g_j-1)2^G_j,  p_j=sum_(i=1..j)d_i,
    G_j=sum_(i<j)g_i.

The scores at successive odd-run starts decrease by
2d_j+2g_j-3>0. Every even position is dominated by the next run start,
because 2g_j<3d_(j+1). A pd position in run j has depth at least
d_j-floor((2d_j+2g_j-3)/5), which tends to infinity. Thus this is a
formal H1 word with unbounded pd depths. Every row is good, since
v3(2^g_j-1)=1+v3(g_j/2)=O(log d_j). Its local length is O(j), its
clock N is asymptotic to j^2/2, and good short-row depth mass tends to
one. Fixed-Q depth concentration also has mass tending to zero.

For every fixed odd prime p and every a, eventually g_j is divisible
by (p-1)p^(a-1), so p^a divides 2^g_j-1. At p=2, G_j tends to
infinity. Hence every fixed prime-power reduction of this series,
of every tail, and after any fixed permissible scalar content removal,
is eventually polynomial. No fixed-prime nonrationality theorem can
be inferred from these structural properties.

This example also has absolute real convergence: p_j=Theta(j^2),
G_j+g_j=O(j^(3/2)), so the real summands tend to zero exponentially
in j^2. The necessary positive-clock inequality g_j<log2(3/2)sum_(i<=j)d_i+O(1) is
satisfied, since g_j=o(sum_(i<=j)d_i). Thus neither real convergence
nor that particular integer-growth repair removes this control.
The infinite word has NOT been realized by one positive integer.
The shared evidence reconstructs separate exact positive realizers of four finite
prefixes and labels them as separate integers.

At j=15,63,255,1023 the tested short ratios are approximately
0.13056,0.03811,0.01181,0.003517, while the good depth mass ratios
are 0.95556,0.94604,0.95139,0.96975. The asymptotic assertions above
are proved from the formulas, not extrapolated from these values.

For completeness, write N_j=sum_(i<j)(g_i+d_(i+1)). Then
N_j=j^2/2+O(j^(3/2)+j), while sum_(i<j)d_i=j^2/2+O(j).
The ratio of the latter mass to N_j tends to one. For each epsilon>0,
every sufficiently late row has d_j+g_j+d_(j+1)<epsilon N_j. The
good-row inequality follows from 1+v3(g_j/2)<=1+(log_3 d_j)/2<31d_j/32
for d_j>=100. Removing any fixed number of the largest depths from
the first j rows costs O(j), negligible compared with N_j.

For a fixed prime-power modulus, fixed tail deletion and division by any
fixed integer content preserve eventual zero coefficients because every
relevant valuation tends to infinity. The real convergence estimate uses
log2(c_(p_j)(2/3)^p_j)<=O(j^(3/2))-log2(3/2)Theta(j^2).
All of these are deterministic asymptotic bounds, independent of the
finite sample values.


**Verification.** Author-recorded mathematical argument. The shared finite evidence checks the stated examples and controls, without promoting the infinite conclusion.
