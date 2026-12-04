---
name: theory/models_computation/L7964_critical_return_exclusions/_proof
desc: |
  Return ceilings, complete native residue lifting and a rigorous finite list of primitive square periods.
tags: []
sources: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-27T21:14:19Z
---

# theory/models_computation/L7964_critical_return_exclusions/_proof

***

The definitions are those on the claim card. This is an author proof
with an exact finite computation, not an independent verification.

## Short same-future returns and integer order

If a value together with its length-k future occurs at times a and a+p with p<=k, equal future
words give period p on a driver interval of length p+k>=2p. Equal
integer values give G_w(d)=d for its length-p prefix w. If w=v^r,
then vv is critical and G_v^r(d)=d. Both elementary G maps are strictly
increasing on their integer domains. Hence any finite periodic point
of G_v is a fixed point: G_v(d)>d or G_v(d)<d would give a strictly
monotone finite orbit. This reduces ordinary-integer periodic points to fixed points.

The rational residue extension behaves differently: B has the cycle
4/7,3/7. The ordinary-integer order argument is the one used here.

## Return ceiling

For a critical factor u of p letters and b B's, let s=p+b and let
t_i be the true critical phase. A return at d satisfies

    d(3^p-2^s) = sum_i delta_i 3^(i-1) 2^(s-s_i),
    3d(t_p-t_0) = sum_i delta_i t_i = W.

Every nonzero coefficient on the right of the first identity is
3^(p-1)t_i/t_p, strictly below 2*3^(p-1). Therefore

    d < 2b 3^p / [3 |3^p-2^s|].                             (C1)

There is no lost sign and no large-minimum hypothesis.

## Complete finite certificate

`wiki/research/record_depth_duality/evidence/util/return_certificates.py` uses rational phase boundaries
2^ceil(i log2(3))/3^i, calculated by integer bit lengths of 3^i.
It obtains all 61 length-60 factors exactly. For inputs up to
68,132,050 it lifts only the native residue classes until the modulus
3^17 exceeds that cap, then propagates the survivors through the rest
of the word. Prefix sharing leaves 18 initial factor groups and 540002
lifted positive candidate pairs. The sole length-60 survivor under the
cap starts at 68,132,050 and ends at 127,337,333.

The complete small return check recomputes all 366091
candidate inputs through p=64. Its only returns are B and BB at 1,
(AB)^j at 3 and (BA)^j at 2 for j=1,2,3.

For 60<=p<=14935, both possibilities
s=floor(log2(3^p)) and s+1 are checked against (C1) with exact integers.
The largest ceiling is at p=14271 and its floor is 52,747,787, below
68,132,050. At p=14936 the ceiling first exceeds that minimum.
Consequently no critical return at d>=4 has p<14936. This is an exact
finite theorem, not an asymptotic estimate.

## Complete primitive-square candidate list

If vv is critical and v is primitive of length p with b B's, every
cyclic subword of v is balanced. If gcd(b,p)>1, windows of length
p/gcd(b,p) have an integer average number of B's; balance forces all
their counts equal. Adjacent windows then force a smaller period,
contradicting primitivity. Hence gcd(b,p)=1.

For prefix counts S_i, the integers z_i=pS_i-bi, 0<=i<p, have
different residues modulo p. Balance puts their total range below p,
so they are exactly p consecutive integers. Rotating at their maximum
gives S_i=floor(ib/p): every primitive root is conjugate to the lower
rational mechanical word at slope b/p.

For 1<=j<p, both floor(jb/p) and ceil(jb/p) occur as cyclic window
counts. Both must be critical counts, so floor(jb/p)=floor(j alpha).
Thus no fraction of denominator below p separates b/p from alpha.
The Stern-Brocot path from 0/1 and 1/1 therefore contains b/p. For
completeness, consecutive bounds with determinant one have the property
that any fraction strictly between them has denominator at least the
sum of their denominators; equality gives their mediant. Follow the
side containing alpha until that denominator reaches p. The condition
above forces the candidate to be precisely this mediant. This proves
the necessary candidate list without relying on the sampled word prefix
or on an imported classification of Sturmian squares.

Every comparison b/p < alpha is made as 2^(p+b)<3^p. Below 190537,
the candidate periods above 14935 are exactly

    14936, 15601, 16266, 31867, 47468, 79335, 111202.

The lower rational mechanical roots at all these periods share the
same first 60 letters. Their largest (C1) ceiling has floor
12,045,419,531. Exact residue lifting finds no positive survivor of
that one 60-letter prefix up to that cap. A fixed point of any conjugate
would give a fixed point at this chosen conjugate. Every rotation is
itself a critical factor because it occurs in vv, so the same ceiling
applies there. With the finite return exclusion this proves the stated primitive-square range.

The combinatorial necessary-list and conjugacy assertions were also
checked against complete phase-cell enumeration through p=100. The
proof, rather than this finite agreement, warrants their all-order use.

## Coverage of residue lifting

After j letters the full native domain is represented by classes r modulo
3^j, with current values v. Lifting r to r+h3^j, h=0,1,2, shifts v by
h2^(s_j); the next guard is tested on that actual value. Each positive
integer below the cap has a unique sequence of such lifts. Once 3^j exceeds
the cap, no class has two representatives in the interval, so direct native
propagation of those representatives is complete. Prefix sharing changes
only repeated work, not the represented inputs. Every required input is
generated by these formulas in the retained checker.

The range [1,64] handles short returns. Every return with
60<=p<=14935 survives a critical length-60 prefix and lies below the
complete minimum certificate, which excludes it. For larger primitive
square candidates the Stern-Brocot list supplies every possible period;
the common-prefix certificate then excludes their fixed points. The
integer monotonicity argument covers higher finite periods as well.

These proofs use one ordinary integer through every native step. They
give no all-period exclusion, no logarithmic survival estimate, and no
forward FAST theorem.
