---
name: research/spine_potential/paid_excursion/offset_admission/source_escape
title: "Exact source residues and their unpaid continuation"
desc: "A complete cylinder recursion, finite source coverage and the precise local-charge failure."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Exact source residues and their unpaid continuation

***

## Exact finite recurrence

For a binary prefix of length n retain its open initial offset cylinder
(L,U), and integers

    t_n=(p t_0-c)/2^n,   p=3^o_n,
    0<=r<2^n,           x=T^n(r).

To append e in {0,1}, set b=(e-x) mod 2 and

    r'=r+b2^n,  z=x+bp,
    x'=(3z+1)/2 if e=1, otherwise z/2;
    (p',c')=(3p,3c) if e=1, otherwise (p,c+2^n).

Intersect the old cylinder with
(c'/p',(c'+3*2^n)/p'). Retain the child exactly when this intersection
is nonempty. The formula T^n(r+2^n)=T^n(r)+p, valid on their common
prefix, proves the source update. The cylinder intersection enforces
the new terminal offset, not just the selected branches. The exact
original equation is

    p(r+1)+c=2^n(x+1).

Every length-n word has one residue modulo 2^n. Let R_n be the
minimum positive source admitting a nonempty cylinder. The all-odd
word gives a positive representative below 2^n. The zero residue
cannot survive two letters, and at length one residue 1 is already
smaller than its positive representative. Thus R_n is computed by
the positive least residues in the retained tree.

For a fixed ordinary positive m, once 2^n>m its representative is
m and every later source-bit choice must be zero. The statement
R_n->infinity would therefore exclude every fixed positive source
from the forced class. The stronger proposed bound is

    16 R_n^2>=2^n,

filed as [[theory/spine_potential/paid_excursion/L12970_quadratic_offset_residue_separation/_index|the open
quadratic separation supplier]]. It is sufficient for
[[theory/spine_potential/paid_excursion/L12966_forced_offset_integer_escape/_index|forced-class escape]],
not for the whole target without the other admission cases.

## Finite coverage and its reduction

The exact depth-n cylinder counts for n=1,...,14 are
2,3,4,5,6,8,11,15,20,26,33,43,57,76. At n=30 and 42 they are
5800 and 148858. The least residues satisfy
R_33=...=R_38=3041127. Thus R_(n+2)>=2R_n is false even though the
quadratic separation bound survives these tests. The original has a
long admitted stall; it is not replaced by a word-only witness.

The source-cutoff test enumerates the tree only to depth K=46, giving
439190 leaves and 1853130 total nodes. Each leaf's unchanged positive
source is then followed until its feasible offset interval empties.
The maximum length is 77, attained at m=47900411685033. No positive
m<2^46 violates quadratic separation at any feasible prefix length.

This is complete finite coverage. A violation at n<=46 would have
m<2^(n/2-2)<2^n and so be a least residue checked in the tree. A
violation at n>46 must pass through a depth-46 leaf, whose exact
ordinary continuation is checked. The cap 108 exceeds the violation
threshold for every m<2^46, and no continuation reaches it. No random
residue model is used in this reduction. A separate direct
Gamma-interval calculation checks all 4095 positive sources below
2^12 and the 32 displayed large-source records.

The count alone cannot prove infinite escape. For fixed M the missing
quantity is the number of m in [1,M] whose depth-n cylinder remains
nonempty. An absolute error tending to zero in this integer count
would suffice. A Haar-null image or a relative error growing with
the total number of cylinders does not.

## Full source payment in a stall charge

The source credit Q_n=m^2/2^n halves during a zero-bit continuation.
[[theory/spine_potential/paid_excursion/L12967_local_phase_stall_charge/_index|The local-charge refutation]]
retains a 183-step positive native prefix with m=(2^183-211)/179.
At 176 and 182 its offset, parity and normalized current cylinder
coincide, while Q falls by 64. The argument extends to every fixed
binary precision. Its finite scope does not refute an eventual
source-dependent estimate restricted to infinite survivors.

Adding current height Z=x+1+t repairs that inequality only with an
endpoint price: for the six-step witness Z grows by 243/64, so a
factor Z^a must have (243/64)^a>=64. Source normalization
Z/lambda=Gamma cancels the gain. An inverse power of the initial
cylinder width has the same issue. The repetition identity
2^ell | Dm+A does bound matching length when D is fixed; changing
period centers introduces denominators whose total original-source
price remains unknown.

The primitive inverse formula from
[[theory/spine_potential/paid_excursion/L12968_primitive_offset_ancestry/_index|the exact return ancestry]]
gives one continuing chain and only logarithmically many return
ancestors below an endpoint. It therefore does not turn one source
into the large family needed for a counting contradiction.

The next arithmetic estimate must bound the entire zero-bit
continuation state (p,c,m,x,L,U), or pay its changing endpoint and
denominator costs at the same m. It remains open. The
[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|deterministic evidence]] reconstructs every
finite source and endpoint used above.
