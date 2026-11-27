---
name: theory/models_computation/relational_induction/L8275_affine_identity_signature/_proof
desc: "The orbit-signature criterion, its invariance, and an exact full-source obstruction with a paid repair."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8275_affine_identity_signature/_proof

***

All evaluated starts below are positive ordinary integers. Word identities
are identities of rational affine functions; native guards are separate
requirements and are retained at the evaluated input.

## The signature criterion

Let s(v)=2*kappa(v)-tau(v), where tau and kappa count the first native
path to 1. The cycle 1,2,1 has two letters and one odd letter, hence
signature zero. For every native word W on a convergent v,

    s(v)=2*#O(W)-|W|+s(T_W(v)).

This remains valid if W traverses the cycle. Suppose
T_F(X(z))=T_G(Y(z)) identically, with a/c=3^p*2^q. Equality of
the leading coefficients and unique factorization give

    #O(G)-#O(F)=p, |F|-|G|=q.

At z0 the native paths meet. Subtracting their signature equations
proves s(y)-s(x)=2p+q.

Conversely assume this equality. Take the complete native paths from x
and y to 1. Append j_x and j_y copies of OE respectively. Choose
nonnegative integers j_x,j_y so that

    2*(j_x-j_y)=q-tau(x)+tau(y).

The right side is even by the assumed signature equality, so this is
possible by increasing both indices if necessary. The resulting words
F,G satisfy |F|-|G|=q and #O(G)-#O(F)=p. Their leading
coefficients as functions of z therefore agree. Their values at z0
are both 1, so their constant terms agree too. This proves the affine
identity, and the construction is native at the given ordinary starts.
It also supplies native identities on every ordinary guard where both
words are native. The argument uses both convergence certificates;
it cannot be used to infer convergence of an unexamined source.

For invariance, advancing X by a native word with K odd letters and
L letters replaces (p,q,s(x)) by (p+K,q-L,s(x)-2K+L).
The defect s(y)-s(x)-2p-q is unchanged. The same calculation applies
on the other side. An integral positive incoming predecessor reverses
that calculation. Thus merely moving the two clocks, or prepending a
fixed native incoming word, cannot remove a nonzero defect for the
same pair of parameterized paths.

## A full native two-block input

Define

    V=OOOOEOOOEEE, B=EO V^5, P=OOEOOEEEOOEOEEEO,
    S=OOE V^53 B^7 P OOEO (OEO)^20,
    F0=S EOEE O^4 EO (OEO)^2 EEEE OOEO,
    R=F0 EEOOEOEE.

For a word W write T_W(z)=(A_W*z+C_W)/D_W. Put
r_W=-C_W*A_W^(-1) modulo D_W, with 0<=r_W<D_W. Its least
positive native multiple of 9, for these nonzero residues, is

    N_W=r_W+D_W*((-r_W*D_W^(-1)) modulo 9).

Set n=N_R. Exact integer word arithmetic gives
|S|=1065, |F0|=1089, |R|=1097 and

    n=N_F0+7*9*2^1089, floor(log2 n)=1095.

Let x=T_S(n), w=(x+6)/256. The complete words are native, w is
positive odd, and the source reaches X=3^5*w-1 by S EOEE O^4.
The actual two-block escape in F0 is retained. The shared first
1095 letters of n and h=n-2^1095 have 692 odd letters; the
two endpoints differ by exactly 3^692.

The retained executable finite certificates give the following exact
first hitting times and odd counts:

| Start | tau | kappa | s |
| --- | ---: | ---: | ---: |
| X=3^5*w-1 | 5790 | 2958 | 126 |
| Y_1=3^4*w-1 | 5053 | 2494 | -65 |
| Y_2=3^3*w-1 | 5053 | 2495 | -63 |
| Y_3=3^2*w-1 | 5053 | 2496 | -61 |
| Y_4=3*w-1 | 5053 | 2497 | -59 |
| Y_5=w-1 | 5053 | 2498 | -57 |
| n | 6863 | 3639 | 415 |
| h=n-2^1095 | 6269 | 3267 | 265 |

For X(w),Y_delta(w), the slope ratio is 3^delta. Each defect
is therefore -193. No native affine word identity can hold through
this value of w, whatever the two word lengths. For the genuine
top-bit pair, regarded as n and n-2^1095 on its fixed bit-length
interval, the slopes are equal and the defect is -150. An affine
identity on an unbounded arithmetic refinement containing the input
is excluded as well, because equality on infinitely many values would
be an identity of the affine functions.

These are tests of specified word identities, not impossibility results
for finite-input reasoning. An arithmetic guard can isolate one integer
inside the bit-length interval, where equality need not be a functional
identity. A new induction head can also change the defect.

The integral ladder entries v_delta=2^(5-delta)*w-1 exist for
0<=delta<=5. All are positive. For delta=0 the entry exceeds n
and is divisible by 3; every native ancestor is a larger doubling,
so no incoming prefix at this entry pays. For delta=1..5 the
defect obstruction applies after their native O^(5-delta) runs,
including any fixed incoming prefix before the entry. The entries
with delta=4,5 are themselves smaller than n. Negative shifts,
other ladder coefficients, later incoming targets, and singleton
equalities are outside this specified bank.

## The original is paid

The exact word R has 692 odd letters. Its affine data satisfy

    0<3^692/2^1097<1,
    0<C_R/(2^1097-3^692)<119<N_R.

Consequently every positive multiple of 9 native on R has
0<T_R(n)<n. At the particular original above, literal replay also
shows that 1097 is the first descent clock, two steps beyond its
shared top-bit prefix. Thus a different, explicitly priced induction
head closes the entire R guard. The failed identity bank did not
refute co-orbiting or the full relational calculus.

## Controls and scope

The proof uses the actual 3x+1 cycle OE at 1, whose signature is
zero, and its affine multipliers 3 and 2. It assumes convergence of
the two inputs for its criterion. It does not obtain convergence from
finiteness of a numeral or from a head certificate alone. The true
top-bit pairs (5,1),(17,1) remain disjoint under 3x-1 and 5x+1;
the evidence retains those checks. The native full source and the
price inequality above are specific to the +1 carries.
