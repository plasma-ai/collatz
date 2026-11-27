---
name: theory/g1_tower/L3851_paid_signed_split_price/_proof
desc: Proof and exact scope of L3851.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# theory/g1_tower/L3851_paid_signed_split_price/_proof

***

This is the author proof of [[theory/g1_tower/L3851_paid_signed_split_price/_index|L3851]].
Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|finite checks]] support the explicit instances;
they do not certify the cofinal bound. The notation and target inequality
(G) are stated in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|complete consumer sketch]].

All logarithms are base two. For a nonzero integer n, out(n) removes
all factors of 2 and 3 from |n|. Include the negative endpoint in every
integer zero relation, divide all coordinates by their full gcd, and put
H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
All local three-coordinate relations used by an upper premise are nonzero.
The statements below are algebraic; no asymptotic estimate is inferred
from a finite check.

## Paid signed splits

### A complete one-column operation — proved at author standing

At a source-path comparison P+t with P,t>0 replace the one original toll
column t by Mt+(1-M)t, for an integer M>=2, and rejoin immediately:

    t = Mt+(1-M)t,
    X = P+Mt,
    P+t = X+(1-M)t.                                             (S)

All three relations are charged with their full primitive norms. The
source column is unchanged. Both pieces retain the same original column
support, opposite signs and exact valuations v2,v3; their outside
coefficients are computed after their actual phases, never relabeled.
Their expanded absolute mass is (2M-1)t, an increase 2(M-1)t. No binary
rank claim is made for these arithmetic pieces.

Put a=P/gcd(P,t), b=t/gcd(P,t),
d=gcd(a,M), e=gcd(a+b,M-1), and X'=a+Mb. The ratio of the product of the
three new comparison norms to the old comparison norm is exactly

    Q = M X'^2 out(d)^3 out(e)^3 /
        [d e (a+b) out(M)^2 out(M-1)^2 out(b) out(X')^2].        (S1)

This follows by writing the three complete H/W norms. In the signed final
comparison the height is X'/e, rather than (a+b)/e; retaining that maximum
is essential. The formula was checked at 11,222 small positive cases.

### A general refund prohibition is false

The strict primitive source-one row

    64 = 27+33+4

has original coefficients C_0=1,C_1=11,C_2=1. At P=60,t=4 use M=5:

    4=20-16,  80=60+20,  64=80-16.

The product of the three new comparison norms exceeds the old final norm
by exactly 5/4. On the whole circuit,

    D_old=log2 5,  D_new=2,
    S_old=log2 320, S_new=log2 2000.

Thus the variable price epsilon S+D decreases for
epsilon < log2(5/4)/log2(25/4), about 0.1218. There are two additional
comparison constants: a finite upper-bound comparison must also pay
2 C_3(epsilon). If the operation is used o(N) times those constants are
o(N), but that cofinal construction has not been supplied.

The expanded row mass rises from 64 to 96. The input source is still
27; no second bank, source copy or unpriced column appears. The signs and
phases of the new column pieces are +2^2*5 and -2^4.

Among actual normalized 30-step rows from odd seeds 3 through 599, the
full-outside-matching choice gave 387 improving occurrences. For example,
seed 223 at the eighth toll has normalized local a=489,b=1, M=163 and
Q=652/245. These are finite terminating-orbit controls, not an H1 family.

AP is not contradicted: the outside factor five in the strict witness
continues upward and is paid. The signed height and incidence ledger has
also changed. Paying a factor eventually is not the assertion that D, or
epsilon S+D, cannot improve.

### Full matching at one deep unit toll fails uniformly — proved at author standing

For a=3^d u, b=1, with u>1 prime to six, choose M=u. Put

    K=3^d+1, s=v2(K), e=gcd(K,u-1).

Formula (S1) simplifies exactly to

    Q = u*2^(2s-v2(e)) /
        [(3^d u+1) out((u-1)/e)^2]
      < 2^(2s)/3^d.                                            (S2)

Here s=1 for even d and s=2 for odd d. For every d>=2 the last bound is
less than one. Thus this specific full-matching refund cannot improve D
at a deep unit toll. All twenty unit-toll comparisons of the completed
deep fixture are in this domain. This is a structural explanation of that
immediate-rejoin failure, stronger and narrower than a negative lattice
sample. It does not price a different ordering that delays the leftover.

The exact formula and strict bound were checked at 1,683 pairs with
1<=d<=17 and u<300 prime to six. It does not cover arbitrary multipliers,
non-unit coefficients, multiple columns or other circuits.

### Broader multiplier repair, first-tested

Choose h with 2^h>3^d, let L=2^h-3^d and M=uL. Then the intermediate
subtotal is u*2^h. If e=gcd(3^d u+1,uL-1), e is a power of two, and

    Q = u*2^(2h) /
        [L e (3^d u+1) out(uL-1)^2].                            (S3)

The residual uL-1 is compulsory. At d=2,u=625,L=7, M=4375, it equals
4374=2*3^7 and Q=40000/19691>1. Thus (S2) cannot be extended even to all
full-refund multiples. The height increase in this example is about
15.925 bits and two comparison constants are added.

For each deep unit toll and the unit CRT toll, all twelve h starting at
bit_length(3^d) were tested. Every Q was below one: the best deep gains
were between roughly -21679 and -33048 bits, and the CRT gain was about
-1505 bits. The outside residual was expensive. This finite h range is
not a prohibition of all phases.

A separate exact congruence first test sought
uL-1=2^v3^c with 1<=v<=64, 0<=c<=64 and four candidate h for each
2<=d<=20. It found improving instances at d=2,3,4,5,6,7,10, including
depths outside (S2). These use varying ordinary integers u. They supply
no simultaneous family on one original orbit and no linear-in-N gain.

**Standing:** the operation and its prices are proved. The full-matching
unit-depth prohibition (S2) is proved at its scope. The wider residual
input is unknown on cofinal actual H1 states. The repair is not ruled out
by AP or by the retained finite failures.

## Expanded original-column mass

There are three different quantities: D, summed primitive comparison
heights S, and the expanded absolute mass of original signed columns.
They cannot be substituted for each other.

For the unit-toll full-matching operation, after removing the local smooth
gcd, P_i/t_i=3^d_i u_i and M_i=u_i. Performing each such column split
once, without splitting the source, gives

    V_split = z + 2 sum_i (u_i-1)t_i,
    (V_split-z)/z <= 2 sum_i 3^(-d_i),                           (M)

because P_i<=z. This is a bound on the actual weighted matrix expansion,
not on sum log M_i. It is compatible with huge multiplier heights.

On the completed deep row, the twenty multiplier heights sum to about
262523.831 bits, while the relative expanded-mass increment is strictly
between 2^-808 and 2^-807. The CRT unit-toll increment lies between
2^-204 and 2^-203, while its multiplier height is about 616.665 bits.
The increments are positive; a displayed floating log of the total mass
ratio can round to zero and is not an assertion of equality.

The broader multiplier M_i=u_i L_i similarly has relative increment at
most 2 sum_i L_i/3^d_i. If L_i is within a fixed factor of 3^d_i, its
logarithmic total mass ratio is O(log(m+1)), even though the summed
comparison heights can be large. This does not make its comparisons cheap;
the deep full-matching test already fails in D despite tiny relative mass.

**Open rank problem:** no ranked, disjoint binary source assignment is
constructed by these identities. Every arithmetic output has an original
column, sign and phase, but no theorem converts that information and (M)
into a signed rank price for L3606. The original phase, spatial support
and global rank obligations would still have to be proved. No source
capacity excess or free moving-bank restart is asserted.
