---
name: theory/g1_tower/L3883_finite_entry_potential_obstruction/_proof
desc: Fixed-dimensional arithmetic and exact vanishing-block analysis force unbounded defects for optimal one- and two-entry potentials.
tags: []
sources: []
created: 2026-10-27T18:33:15Z
updated: 2026-10-27T18:33:15Z
---

# theory/g1_tower/L3883_finite_entry_potential_obstruction/_proof

***

All logarithms are base two, and a=log2(3). Vertices are positive
integers prime to six. A legal edge m -> n at integer separation h>=1 is

    2^K n=3^D m+C, D,K>=h, C>0, gcd(C,6)=1.

Its weight, for 0<epsilon<1, is

    w(m,n)=(1-epsilon)K-log C-epsilon log(n/m).        (1)

Edges retain their exponents and toll, even when their endpoints agree.
A finite nonnegative potential V with a finite constant A would obey

    w(m,n)<=A+V(m)-V(n)                              (3)

at every legal edge. These are generalized positive integer relations;
they are not asserted to be shortcut Collatz words.

## Published arithmetic premise

The proof consumes [[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse Corollary 1]],
page 227, at S={2,3}. For each fixed number of coordinates and each
0<delta<1, every primitive nondegenerate integer zero-sum tuple has
outside-{2,3} product at least c_delta H^(1-delta), for some positive
constant. Indeed the printed finiteness theorem with threshold constant
one leaves only finitely many exceptions; the minimum of their positive
ratios and one absorbs them. The argument uses only three, four and six
coordinates. The source statement is checked in the library; its published
proof is an external premise, not reconstructed here. No bound uniform in
the number of coordinates is assumed.

## A stronger repair: optimize every single entry from one

The next potential uses unbounded arithmetic rather than a finite
list of tests. Define

    I_h(n)=sup [(1-epsilon)G-log C-epsilon log n],       (9)
    2^G n=3^E+C, E,G>=h, C>0, gcd(C,6)=1.

This supremum is finite and bounded above uniformly in n. Indeed
the primitive nondegenerate triple (3^E,C,-2^G n) has outside
product Cn and height X=2^G n. Evertse Corollary 1 at exponent
1-epsilon gives

    (1-epsilon)log X-log(Cn)<=K_epsilon,

after absorbing its finite exceptions. This is exactly (9). There
is at least one legal entry for every n, so I_h(n)>-infinity.
Consequently V_1(n)=K_epsilon-I_h(n) is a finite nonnegative,
fully arithmetic candidate for (3). It already permits all exponents,
not just a truncated search.

This candidate nevertheless fails with an unbounded edge defect.
For h=3 take

    8 n_D=7*3^D+11, D=3 modulo 4.

The banks n_D are positive and prime to six. The edge 7 -> n_D
has fixed toll 11 and weight -epsilon log n_D+O(1).
For ANY competing entry 2^G n_D=3^E+C in (9), put t=G-3>=0.
The four integers

    (7*2^t 3^D, 11*2^t, -3^E, -C)                  (10)

sum to zero and have gcd one: 11*2^t is coprime to 3^E.
They are nondegenerate. A proper vanishing pair would require
7*2^t 3^D=3^E or 11*2^t=3^E, both impossible; a proper
vanishing triple would leave a zero coordinate. Their outside
product is exactly 77C. Their height H is between X/2 and X,
where X=2^G n_D.

Fix delta=epsilon/2. The SAME fixed-dimensional corollary, now for
four coordinates, yields a positive constant c_delta, independent
of D,E,G, for which

    C>=c_delta X^(1-delta).                          (11)

The finite exceptions are absorbed into c_delta. Hence

    I_h(n_D)<=(delta-epsilon)G
                 -(1+epsilon-delta)log n_D+O(1)
             <=-(1+epsilon/2)log n_D+O(1).

The first line applies to each candidate entry before the supremum;
its G coefficient is negative. Since I_h(7) is a fixed finite number,

    w(7,n_D)+V_1(n_D)-V_1(7)
        >=(1-epsilon/2)log n_D-O(1) -> infinity.       (12)

No finite A in (3) works for this potential. This is a theorem about
the true single-entry supremum, not an extrapolation from finite tests.

The same repair fails for every fixed h. Choose a fixed bank u>1
prime to six, and a fixed positive c prime to six for which
(u3^D+c)/2^h is an odd integer along an exponent progression.
Such c and a progression are obtained modulo 2^(h+1). Its value
modulo three is automatically nonzero. Replace 7 and 11 in (10)
by u and c and put t=G-h. The nondegeneracy argument still holds:
u cannot be a power of three, and c2^t cannot equal 3^E for E>=h.
The outside product is ucC. Equations (11)-(12) follow unchanged.

## A further repair: optimize every two-edge entry

Fix h=3, epsilon=1/100 and delta=epsilon/2. All logarithms remain
base two. Let I_2(n) be the supremum of total weight over exactly
two legal edges from one to n. The four-coordinate positive relation

    2^N n=3^(E1+E2)+3^E2 C1+2^K1 C2, N=K1+K2,

has gcd one, no proper vanishing subsum, outside product n C1 C2
and height 2^N n. Evertse at exponent 1-delta gives

    total weight <= (delta-epsilon)(N+log n)+O(1).

Thus I_2 is bounded above uniformly. Every n has a two-edge entry:
use 1 -> 1 with (E,K,C)=(3,5,5), followed by an entry into n.
Hence I_2(n) is finite and V_2(n)=K_2-I_2(n) is nonnegative for
a sufficiently large constant K_2. This is the true supremum over
all exponents and all intermediate banks.

It also fails the Bellman inequality with an unbounded defect. Set

    A=15+32j, B=13+32j, j>=0,
    m=(7*3^A+11)/8,
    n=(7*3^(A+B)+11*3^B+88)/64.

These are banks prime to six. The first numerator gives m=15 modulo
16; B=1 modulo 4 then gives 3^B m+11=8 modulo 16. Both
quotients are prime to three. There is a legal three-edge path

    1 -> 7 -> m -> n

with parameters (3,3,29), (A,3,11), (B,3,11). Therefore

    I_2(m)+w(m,n)>=-epsilon log n+O(1).                (13)

We prove, uniformly over ALL two-edge competitors into n,

    I_2(n)<=-epsilon log n-(1-delta)a min(A,B)+O(1).   (14)

Write a competitor as the complete four-coordinate relation above,
with all E_i,K_i>=3 and C_i positive prime to six. Put t=N-6>=0.
After inserting n, its three positive coordinates are

    L1=7*2^t 3^(A+B), L2=11*2^t 3^B, L3=11*2^(t+3),

and the three negative coordinates are -R0=-3^(E1+E2),
-R1=-3^E2 C1 and -R2=-2^K1 C2. The six-tuple has gcd one,
since R0 is a power of three and L3 is prime to three. If it is
nondegenerate, its outside product is 847 C1 C2 and its height
is at least 2^N n/3. Evertse gives

    log(C1 C2)>=(1-delta)(N+log n)-O(1),

which implies (14) since delta<epsilon and
log n>=a min(A,B)-O(1).

For a degenerate tuple, partition into minimal vanishing subsums.
R0 cannot be the sole negative coordinate of a block. If t>=1,
every positive coordinate is even. If t=0, L1 and L2 individually
are not powers of three; L3 is even; L1+L2 and the full sum are
even; L1+L3 and L2+L3 are prime to three. This exhausts all
nonempty positive subsets. Thus the block containing R0 uses one
toll, and precisely two blocks remain, with negative counts two and
one. The block with R0 cannot use both tolls, since a second block
would have no negative coordinate.

If R0 and R1 share a block, the R2 block contains L3 by its
ternary valuation. Its positive subset is one of these three:

- L3 alone: K1=t+3, K2=3, C2=11, E2=B, and
  3^E1+C1=2^t(7*3^A+11). The four-tuple
  (7*2^t 3^A,11*2^t,-3^E1,-C1) is primitive and nondegenerate.
  A proper vanishing pair would equate a positive coordinate to
  3^E1, which is impossible. Its outside product is 77C1 and its
  height is at least a fixed multiple of 2^t3^A. Consequently
  log(C1 C2)>=(1-delta)(t+aA)-O(1).
- L3+L1: K1=t, K2=6, C2=7*3^(A+B)+88, E2=B and
  3^E1+C1=11*2^t. The primitive nondegenerate triple gives
  log C1>=(1-delta)t-O(1), while log C2>=a(A+B)+log 7.
- L3+L2: K1=t, K2=6, C2=11(3^B+8), E2=A+B and
  3^E1+C1=7*2^t. The corresponding triple gives
  log(C1 C2)>=(1-delta)t+aB-O(1).

In each case insert the bound into

    total weight=(1-epsilon)(t+6)-log(C1 C2)-epsilon log n.

The t coefficient is delta-epsilon<0, so (14) follows.

If R0 and R2 share a block, parity forces t=0 and K1=K2=3.
The R1 block is odd and divisible by three, so its positive subset
is L1 alone or L2 alone. In the first case E2=A+B,C1=7 and
R0>=3^(A+B+3)>11*3^B+88, contradicting positivity of the other
block. In the second E2=B,C1=11, and the first edge requires
8m'=3^E1+11, impossible modulo eight. This last exclusion uses
the complete prefix integrality; the endpoint sum alone is weaker.

All cases are exhausted. Only fixed dimensions three, four and six
were used. In each dimension the finite Evertse exceptions can be
absorbed into one positive constant, independently of A,B and every
competitor. Equations (13)-(14) now give

    w(m,n)+V_2(n)-V_2(m)
        >=(1-delta)a min(A,B)-O(1) -> infinity.        (15)

Exactly two-entry optimization therefore cannot supply a finite A
in (3). This does not address optimization over unbounded path lengths.

## Increasing the separation does not repair two-entry optimization

The same failure holds for every fixed integer h>=3.
The uniform four-coordinate upper bound for I_2 is unchanged. Every
bank still has a two-edge entry: first use the loop 1 -> 1 with
D=h and K sufficiently large, then a legal entry to the bank.
Thus I_2 is finite and uniformly bounded above for this h as well.

Keep c=11,
put Q=2^(2h+1), and let r be the odd residue
(2^h-c)3^(-h) modulo 2^(h+1). Choose the least positive CRT
representative u satisfying

    u=(2^h r-c)3^(-h) modulo Q, u=1 modulo 3.

It is prime to six and is not one: 3^h+11 is not divisible by
eight. Put P=2^(2h), A=B=h+Pj for j>=0, and

    m=(u3^A+c)/2^h,
    n=(u3^(A+B)+c3^B+2^h c)/2^(2h).

Euler's theorem gives 3^P=1 modulo Q. Thus m=r modulo
2^(h+1) and 3^B m+c=2^h modulo 2^(h+1), so both banks are
odd; their ternary residues are nonzero as well. Fix any entry
1 -> u, with D=h and K sufficiently large. The next two edges
have parameters (A,h,c) and (B,h,c), and their complete path has
weight -epsilon log n plus a constant depending only on h.

For a two-edge competitor put t=N-2h>=0 and replace the six-tuple by

    (u2^t3^(A+B), c2^t3^B, c2^(t+h),
     -3^(E1+E2), -3^E2 C1, -2^K1 C2).

It is primitive and its outside product is u c^2 C1 C2. The
seven-subset exclusion of a block containing R0 alone is unchanged:
u,c>1 are prime to six, and parity and ternary residues suffice.
When R0 shares a block with R1, the three possibilities become

- L3 alone: K1=t+h, K2=h, C2=c, E2=B and
  3^E1+C1=2^t(u3^A+c).
- L3+L1: K1=t, K2=2h, C2=u3^(A+B)+2^h c, E2=B and
  3^E1+C1=c2^t.
- L3+L2: K1=t, K2=2h, C2=c(3^B+2^h), E2=A+B and
  3^E1+C1=u2^t.

The same primitive nondegenerate four- and three-coordinate bounds
give respectively (1-delta)(t+aA), (1-delta)t+a(A+B), and
(1-delta)t+aB as lower bounds for log(C1 C2), up to O_h(1).
When R0 shares a block with R2, t=0 and K1=K2=h. The R1=L1
case contradicts

    3^(A+B+h)>11*3^B+11*2^h,

since A,B>=h>=3 and 3^(2h)>11(1+(2/3)^h). The R1=L2 case
requires 2^h m'=3^E1+11, impossible modulo eight. Nondegenerate
six-tuples retain height at least 2^N n/3. This proves

    I_2(n)<=-epsilon log n-(1-delta)a min(A,B)+O_h(1)

uniformly over all two-edge entries, and hence an unbounded Bellman
defect for every fixed h>=3. The fixed choice of u makes every
coefficient constant depend only on h. No conclusion about the
h=1 or h=2 two-entry functions, or about unbounded-history functions,
is needed for this statement.
