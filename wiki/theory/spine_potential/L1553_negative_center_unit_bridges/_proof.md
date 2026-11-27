---
name: theory/spine_potential/L1553_negative_center_unit_bridges/_proof
desc: Affine identities, integrality and explicit ordinary families prove the whole-cylinder unit bridges; fixed-tail failure has two exact repairs.
tags: []
sources: []
created: 2026-10-27T04:03:00Z
updated: 2026-10-27T04:13:59Z
---

# theory/spine_potential/L1553_negative_center_unit_bridges/_proof

***

Use chronological words. For a word w of length t and odd count O,

```text
F_w(x)=(3^O x+C_w)/2^t,       A_w=3^O/2^t.
```

These affine formulas may be evaluated formally even when a word disagrees
with parity. If m is an integer and F_w(m) is integral, reducing the numerator
modulo two forces its first parity. Peel that step and induct to force every
intermediate parity and integrality. Nonpositive integers stay nonpositive
under the literal map, so an integral source of a positive endpoint is
positive. This elementary observation is used every time a dyadic joining
source is shown integral below.

Suppose finite tails R,Q satisfy the formal identity F_R(-5)=F_Q(-1).
Write L=|R|, q=#1(R), M=|Q|, r=#1(Q), c=q-r, and

    W_j=U^j R,       V_j=1^(2j+c) Q,
    D=j+L-c-M.

Assume 2j+c>=1 and D>=1. The two words have the same number O of ones.
Every positive literal source n of W_j has the joining source

    m=(n+5)/2^D-1,       F_Vj(m)=F_Wj(n),       A_Vj/A_Wj=2^D.

Indeed F_U^j(n)=-5+(9/8)^j(n+5) and
F_1^h(m)=-1+(3/2)^h(m+1); their common formal tail value proves the
identity. Initially m is a dyadic rational. The integral common endpoint
implies 3^O m is an integer, so m is an integer. Also m>-1, and the
literal-parity lemma with V_j's initial 1 makes m positive and odd.

Delete that first odd step. The remaining donor is

    m'=3(n+5)/2^(D+1)-1 == 2 (mod 3),
    p'=O-1,             A_V'j/A_Wj=2^(D+1)/3 > 1.             (7)

It is positive, literal, and a unit on the whole original binary cylinder.
There is no extra ternary refinement. Further initial odd steps may be
deleted while 2^D(2/3)^k>1, trading gain for a smaller conductor.

An exact regular family is

    R=(10)^3(110)^2 101,       Q=01011000100100,
    F_R(-5)=F_Q(-1)=3095/16384.

Here (L,q)=(15,9), (M,r)=(14,5), D=j-3, and W_j is noncontracting exactly
for j>=8 among nonnegative integers j. Its smallest tail-prefix factor is 27/64;
the exact threshold follows by comparing (9/8)^j*(27/64) with one. Formula (7) gives

    V'_j=1^(2j+3)Q,       m'=3(n+5)/2^(j-2)-1,
    relative clock = 2^(j-2)/3.

At j=8 the least original source is 515496738811 and this unit donor is
24163909631. This is an infinite ordinary family, not merely a formal
identity. It supplies a strict unit gain for a family with linearly many zeros.
Coverage of an arbitrary original orbit remains open.

## Exact failure of one center menu and two repairs

After deleting leading ones, a formal path from -1 begins with 0 and reaches
-1/2. Subsequently its reduced dyadic denominator doubles at each step.
Consequently reachability of a/2^H, a odd, is decided by exactly H symbols
beginning with 0; this is not a depth-capped heuristic.

For R0=000001, F_R0(-5)=17/64. The complete numerator set at denominator 64
from -1 is

    -1,1,5,11,13,19,29,31,35,47,49,65,71,89,125,179.

Thus no Q satisfies F_Q(-1)=17/64, although U^j R0 is noncontracting for
every j>=30 and has positive ordinary realizers. More generally, put
z=F_R(-5) and consider a proposed donor 1^h Q with p<=O. On the entire
original binary cylinder its guard is exactly

    F_Q(-1) == z (mod 3^p).                                  (8)

If the two rational values differ, p<=v3(z-F_Q(-1)). A fixed Q therefore
has bounded permitted clock, whereas A_U^jR grows as (9/8)^j times a
positive constant. No finite menu of fixed tails from -1 covers all large j
when z is unreachable. This rules out the specified fixed-tail supplier,
not all inverse constructions.

### Allowing a later endpoint

There is an exact repair after the continuation 01:

    F_00000101(-5)=179/256=F_00111100(-1).

Now D=j+2. Every positive literal source of W_j=U^j00000101 has the unit
donor V'_j=1^(2j-3)00111100 and

    m'=3(n+5)/2^(j+3)-1,       relative clock = 2^(j+3)/3.

The original word is noncontracting exactly for j>=32: its smallest tail
prefix factor is 3/128. A full ordinary parametrization is

    a_j = 37*9^(-j) mod 256,       1<=a_j<=255,
    n=8^j(a_j+256u)-5,
    m'=3*2^(2j-3)(a_j+256u)-1,       u>=0.

Both words are literal, 0<m'<n, m' is a unit, and all prefix clocks of both
words are at least one. The congruence is the exact tail source class
x=32 modulo 256, because F_00000101(x)=(9x+224)/256.

The obstruction may persist for an arbitrary all-one continuation. Put
z_P=-1+3^P/2^(P+2), P>=4. These are precisely the all-one continuations
of 17/64, and none is formally reachable from -1. In shifted numerators
b=2^H(x+1), reachable values obey

    2^H-1 <= b <= 3^(H-1),
    0: b -> b+2^H,       1: b -> 3b.

For the target b=3^P, H=P+2, strip terminal ones. P<=3 contradicts the
lower bound. Otherwise, if the remaining word is not all zeros, its last
zero block has even length r>=2: the preceding numerator must be divisible
by 3. Put k=P+2-r<=P. That preceding numerator exceeds the upper bound,
since

    3^P-2^(P+2)+2^k-3^(k-1)
      >= 2*3^(P-1)-3*2^P > 0.

The all-zero exception is excluded by 3^P>2^(P+2)-1. Nevertheless,

    F_01(z_P)=F_(00 1^P 00)(-1).

Thus every such finite obstruction has the same adaptive repair. No positive
integer can remain all odd indefinitely, but its first departure need not
have the suffix 01: this observation alone does not prove coverage.

### Recycling the same cycle at the original endpoint

The first fixed-endpoint failure has a stronger repair outside the -1 menu:

    F_000001(-5)=F_000111(-5)=17/64.

Therefore U^j000001 joins U^(j-1)000111 from

    m=(n+5)/8-5,       relative clock = 8.

For j>=2 delete the donor's first odd step to get

    m'=3(n+5)/16-7 == 2 (mod 3),
    V'_j=(U^(j-1)000111) with its first symbol deleted,
    p'=O-1,       relative clock = 16/3.                      (9)

Integer endpoint equality again makes the dyadic expression an integer;
literal parity and positivity follow as above. In particular all the
noncontracting j>=30 cylinders are repaired at their original endpoint.
The identity actually comes from F_00000(-5)=F_00011(-5), so an arbitrary
common continuation can be appended. The failure of a -1 bridge is not a
failure of exact-center methods as a whole.

## Controls and remaining scope

For the positive 3x-1 control, the cycle 5,7,10 follows 110 forever and
need never take a repaired suffix. The signed local rewrites themselves
have ordinary realizers. For 5x+1 the formal fixed points of 1 and 110 are
-1/3 and -7/17. Their distinct odd denominator factors persist under every
formal word, preventing this particular bridge between those two centers.
Neither fact proves a statement about all orbits of either control map.

The complete incoming word is essential. If this construction is used
only after an earlier original prefix of clock A_s, its local relative
gain must exceed A_s to beat the original incoming clock. Coverage of one
fixed ordinary source and payment of that preceding clock remain open.
