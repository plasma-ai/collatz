---
name: theory/g0_cycles/L7938_unit_midpoint_drift/_proof
desc: "Nearest integer midpoints of ordinary unit edges can require unbounded next-step corrections."
tags: []
sources: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:58:29Z
---

# theory/g0_cycles/L7938_unit_midpoint_drift/_proof

***

The more general calculation takes any positive odd n and positive
y congruent to 3 modulo 4. Since nu_2(3(8n+1)+1)=2 and
nu_2(3y+1)=1, the physical odd exponents of P,Q are exactly 2,1.
Their normalized successors at alpha=2 are the P',Q' stated above,
and their normalized heights change from H to H-1.

The sum S=P+Q is odd. Its two nearest integer midpoints are

    L=4n+2^(H-1)y, L+1.

Since H>=4 and n is odd, low(L)=4 and low(L+1)=1. Both have
the exact literal successor

    Z=3n+3*2^(H-3)y+1.

On the other hand,

    floor((P'+Q')/2)=3n+3*2^(H-3)y+2^(H-3).

Subtracting gives the claimed positive miss. Every pair of the two
midpoints has initial sum S+b with b=-1,0,1, while its successor
sum is 2Z=S'+b', with b'=1-2^(H-2). The corrected two-row forcing
identity reads

    1+2^H+4b'-3b=5-3b.

Its values 8,5,2 split as 4+4,4+1,1+1 respectively. Thus the
larger correction repairs the local equations exactly, rather than
just measuring a failed approximation, and its size is unbounded.

Taking n=6k+3 and y=12k+11 gives the four odd cores
48k+25,12k+11,36k+19,18k+17. They are all greater than one,
none is divisible by 3, and their minimum grows without bound.
For H=4,k=0 one obtains (25,176)->(19,136), while (100,101)
maps to (76,76), missing the next nearest pair (77,78).

These are local ordinary paths. The theorem neither supplies a
closed source nor rules out a global bound for differently selected
detached rows using both exact source returns.
