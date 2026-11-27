---
name: theory/spine_potential/paid_excursion/L8983_literal_source_carry_calculus/_proof
desc: "Proof of L8983."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8983_literal_source_carry_calculus/_proof

***

Put y=x+1. An odd step sends y to 3y/2; an even step sends y to
(y+1)/2. Thus (P,Q,E) starts at (1,1,0) and updates to
(3P,2Q,3E) at an odd letter, and (P,2Q,E+Q) at an even letter.
Since P is odd, endpoint integrality specifies exactly one residue modulo Q.
It specifies the literal parity word as well: at each lift the two possible
sources differ by Q, so their time-u states differ by odd P. Exactly one
lift has each requested next parity. This inductively proves the residue
formula and the guard, with y as in the statement.

For one appended letter, substitute Q'=2Q, P'=AP and r'=r+Q*delta
into (u+2)Q'(r'+1)-P'. Subtract A[(u+1)Q(r+1)-P] to obtain
the stated one-step formula. Composing four letters gives
P'=AP, Q'=16Q, E'=AE+QC. Substitution in the new defect proves the
four-step formula, including its complete source-lift term.

If b>0, r'>=Q=2^u. Any four-extended word has coefficient at most
(3/2)^(u+4). For u>=1,

    (3/2)^(u+4)/2^u=(81/16)(3/4)^u < u+5.

At u=1 the inequality is immediate; its left side decreases and its right
side increases. Hence coefficient <(u+5)(r'+1). At u=0, r'+1>=2
and (3/2)^4<10. This proves the asserted strict sign. With b=0,
blocks with A<=9 contribute positively, whereas A=27 contributes
(53-11u)(r+1)Q and A=81 contributes -(65u+1)(r+1)Q.

For the decoder, each even letter at position j contributes 2^j times
an odd power of three to E. If the first even letter is at position a,
its contribution has valuation a, while every later term has larger
valuation. Therefore a=v2(E). A prefix 1^a0 has P=3^a,
Q=2^(a+1), E=2^a. Composing the tail gives

    E=2^a*3^(o-a)+2^(a+1)*E_tail.

This forces the recursion in the statement. The difference defining
E_tail is even because both terms are odd. Passing the count and
nonnegativity tests reconstructs 1^a0 and its tail. The remaining length
strictly decreases. If E=0 no even letter is possible, and conversely
the all-odd word has zero carry. This proves necessity, sufficiency and
uniqueness. These identities themselves also admit negative sources and,
with base three replaced by five and the correct shift, multiplier five;
they are not a sign- or multiplier-specific divergence exclusion.
