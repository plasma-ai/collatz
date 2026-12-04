---
name: theory/models_computation/L12012_growing_loop_heads/_proof
title: "Compatible growing loop heads \u2014 argument"
desc: "A nonlinear incoming valuation guard constructs smaller unit heads at every ternary depth, but does not cover all switching domains."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Compatible growing loop heads — argument

***

Use the halted shortcut map T and the exact incoming root A of L12009. A unit is a positive integer not divisible by 3. The source window is w(n)=2bitlen(n)^2+9*1_{n=27}.

**Standing: author-recorded, tier 0; general coverage open.**

For unit y>1 with y=1 mod 3 write D=v3(y-1), u=(y-1)/3^D and
z=1+4^D u. The word (10)^D maps z to y literally. After i pairs the
integer is 1+4^(D-i)3^i u; every pair starts at 1 mod 4 and all values
exceed 1. If z is a unit, let a=A(z) have incoming odd depth p. Then

    1^p (10)^D maps a to y.                                (3.1)

The source, its word, p and D all come from this SAME endpoint. If a<y,
this is an earlier-source merger; at a forward endpoint y=T^j(n) the
required comparison is the stronger a<n, not just a<y.

Define rho(D) as the least positive p with 3^(D+p)>2^(2D+p). A sufficient
all-height guard is

    v3(4^D u+2) >= rho(D)+1.                               (3.2)

It forces z=2 mod 3. Stripping to a unit loses at most one available odd
predecessor, so the actual p>=rho(D). Since z>=5 the halt exception z=2
does not occur. Therefore

    a+1=(2/3)^p(4^D u+2)<3^D u+2=y+1,

with 1<a<y and a a unit. The simpler guard v3(4^D u+2)>=D+1 also
suffices, since rho(D)<=D. For every D the sharp guard contains the
infinite positive progression

    u=(-2*4^(-D) mod 3^(rho(D)+1))+3^(rho(D)+1)t, t>=0.

Here u=1 mod 3, so v3(y-1)=D exactly. First tests replayed 56 examples
of the stronger guard and 50 of the sharper guard, through D=129 and
127-bit lifts. For D=2,u=10, y=91,z=161,p=4,a=31 and the incoming word
is 11111010. The smaller source still needs certification; the merger alone
is not a global natural rank.

This uses an unbounded incoming word and source-dependent nonlinear
valuation. It is not a renamed finite additive tuple. K has its separate
natural-floor proof and escapes L7717's additive O(h) class on powers of
two. Fixed finite successor readouts remain excluded by L9926.

For testing, define B(y) as the smaller of A(y) and the head (3.1) when
available, and A(y) otherwise. The proposal

    min{j:B(T^j(n))<n} <= w(n), above the held base,

is **open**, as is its necessity from C. This specific growing proposal
survived the retained fixed-source tests. Its exact immediate misses in the research account do not
refute coverage at later j.
