---
name: theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_proof
desc: "Exact forced parity windows and noncommuting expanding pairs through each live copy."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T11:27:40Z
---

# theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_proof

## 1. The exact 50/14 split

The source residue of f_q R is n=2q mod 32, so its first five parities
are fixed by q. For an odd suffix s=1,3,5, the source of its q-labelled
copy is n=8q+s mod 128, fixing its first seven parities. Call a copy
forced-hit if that fixed parity window contains 111. Otherwise call it
live; this is only finite symbolic terminology, not a claim that some
positive orbit follows it forever.

| rule | live incoming labels | forced-hit incoming labels |
|---|---|---|
| fR | 0,1,2,3,4,5,6,8,9,10,11,12,13 | 7,14,15 |
| fftR | 0,2,3,4,6,7,8,10,11,14,15 | 1,5,9,12,13 |
| fttR | 0,1,2,4,5,6,7,8,9,12,13,14,15 | 3,10,11 |
| tftR | 0,1,2,3,5,6,8,9,10,11,12,13,14 | 4,7,15 |

There are 50 live and 14 forced-hit copies. Every forced-hit source is
in E4={n: some T^i(n)=7 mod 8, 0<=i<=4}. A 111 window starts after
at least one step, since the source is guarded. Its offset is at most
2 in a five-parity window and at most 4 in a seven-parity window.

Hence any rule subset retaining A, all B, and these 50 live D copies
simulates EVERY guarded canonical step with both endpoints outside E4,
regardless of which of the other 14 copies are removed. For any
nonnegative value V weak on the remaining canonical steps,

    W(n)=V(n)*[n outside E4]

is a finite weighted-automaton value weak on the full guarded map. E4
is recognized modulo 128 and is guarded-forward-closed, and the mask lemma follows directly:
outside-to-outside steps retain weak descent, outside-to-inside steps end
at zero, inside-to-inside steps have both values zero, and inside-to-outside
guarded steps are excluded by forward closure. More generally E_h is
recognized modulo 2^(h+3): congruence at that modulus fixes residues modulo
8 through h iterates. A guarded source in E_h hits class 7 after at least
one step, so its image is again in E_h. This proves the required E4 facts. A lift modulo 3 commutes with this mask.

The table and its hitting offsets are derived by exact parity iteration
on the defining residues, not by sampling large orbits. The executable enumeration and retained full table are in
`wiki/research/models_computation/guarded_mod8_termination/evidence/`.

## 2. An expanding guarded pair through any live copy

Let w be the fixed five- or seven-parity word of a live copy. It contains
no 111. Put

    U=10110110,  W=10110110110,  E=00 w 00,
    X=U E W^L,                  Y=W E W^L,

where L>=1 is large enough that the multiplier of X exceeds 1. Such L
exists because the multiplier of W is 2187/2048>1. The multiplier of Y
is 9/8 times that of X, so it too exceeds 1. Both blocks begin with 1
and end with 0; every concatenation of X,Y is guarded. Every block
contains the target parity window, so every block uses its target
dynamic copy at least once in a sufficiently large positive realization.
The two blocks have length difference 3 and odd-count difference 2.

We must check that exchanging X,Y has a nonzero translation; two words
with the same formal affine fixed point would not supply that input.
For a parity word Z write F_Z(x)=(3^a_Z x+gamma_Z)/2^m_Z. Composition
is F_(AB)=F_B composed with F_A. The affine maps F_U and F_W intersect
only at x=-7, where both have value -5. Since

    F_X=F_H composed with F_U, F_Y=F_H composed with F_W,
    H=E W^L,

they have a common fixed point only if F_H(-5)=-7. But H begins with
0. Its first operation maps -5 to -5/2, of negative 2-adic valuation.
Every following formal parity operation, either x/2 or (3x+1)/2,
decreases that valuation by 1. The final value cannot be the integer -7.
The maps therefore have distinct fixed points and do not commute.
(Their slopes exceed 1, so neither is the identity.)

Equivalently, the explicit integer

    C=gamma_XY-gamma_YX
      =3^a_Y gamma_X+2^m_X gamma_Y
       -3^a_X gamma_Y-2^m_Y gamma_X

is nonzero. Writing C=2^nu c with c odd, the swap identity is

    r_(phi X Y chi)-r_(phi Y X chi)
      =-2^(m_phi+nu) c 3^(-a_phi-a_X-a_Y) mod 2^m.

There is also a direct formula, avoiding the fixed-point argument:

    C=2^8 3^(5+a_H) (gamma_H-5*3^a_H+7*2^m_H).

It follows by inserting gamma_X=3^a_H*421+2^8 gamma_H and
gamma_Y=3^a_H*5069+2^11 gamma_H. Since H begins with 0, gamma_H is
even and m_H>=1. The parenthesized integer is odd. Thus nu=8 for
EVERY pair constructed here, independent of w and L, and in particular
C cannot vanish. The exact checker also verifies this formula.

This proof of noncommutation uses the formal affine maps only to compute
the swap constant. All barrier segments themselves are the positive
integer Terras realizations, with t>=2^m and matched finite endpoints.

The exact check constructs the smallest L>=1 giving an expanding X for
each of the 50 live copies. It checks expansion by integer comparisons,
the length/odd-count differences, absence of 111 in joins, the target
window, and C!=0. The largest L is 101, the largest block length is 1133,
and every nu is 8 as proved above. None of these finite size bounds is needed
for the existence proof.
