---
name: theory/spine_potential/paid_excursion/L11388_aperiodic_binary_window_lattice/_proof
desc: "Reduction modulo a prime turns a deficient binary window span into an eventual finite-state recurrence."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:24:15Z
---

# theory/spine_potential/paid_excursion/L11388_aperiodic_binary_window_lattice/_proof

***

Fix k,t. For any prime ell, suppose the windows fail to span
F_ell^k. A nonzero linear functional annihilates them. If s is its
last nonzero coefficient index, the relation determines e_(j+s)
from e_j,...,e_(j+s-1) modulo ell, for all j>=t. When s=0 the
tail is zero. Otherwise the finite set of states in F_ell^s and
the deterministic transition imply eventual periodicity modulo
ell. The binary alphabet {0,1} embeds injectively in F_ell, so
the original binary sequence is eventually periodic. This is a
contradiction. Thus the windows span modulo every prime.

Spanning modulo 2 supplies a finite set with a nonzero integer
k by k minor. The subgroup L of Z^k spanned by all the windows
therefore has full rank and finite index. If its index were greater
than one, a prime divisor ell would make the image of L a proper
subspace modulo ell, by the integer diagonal form of a full-rank
lattice. This contradicts the preceding paragraph. Hence L=Z^k.
Every one of the k standard basis vectors is a finite integer
combination of windows, so the union of those finite sets generates
Z^k. This proves the finite-subset assertion without controlling
which indices or coefficient sizes occur.

For the recurrence consequence, suppose a carry period of length
L repeats after a fixed initial segment. Its full affine map is

    q^L Z'=p^L Z+B,  B>=0.

Put D=p^L-q^L>0 and let Z_h denote successive period boundaries.
Then

    q^(Lh)(D Z_h+B)=p^(Lh)(D Z_0+B).

Coprimality forces the fixed positive integer D Z_0+B to be
divisible by q^(Lh) for every h, impossible. Thus the carry tape
is not eventually periodic and the first part applies.
