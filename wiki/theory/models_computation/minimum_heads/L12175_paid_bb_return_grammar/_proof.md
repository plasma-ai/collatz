---
name: theory/models_computation/minimum_heads/L12175_paid_bb_return_grammar/_proof
desc: "Complete argument for L12175, including admission, original prices and precise limitations."
tags: []
sources: []
created: 2026-10-29T17:07:35Z
updated: 2026-10-29T17:07:35Z
---

# theory/models_computation/minimum_heads/L12175_paid_bb_return_grammar/_proof

***

Use T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. Write
A_t=3^O_t/2^t, with O_t the number of odd inputs before time t,
and L(x)=lim_t T^t(x)/A_t wherever the limit is finite.

Author-recorded conditional mathematics. These classes are excluded for a
global least positive divergent completion, with the existence of that
minimum retained. They do not cover every minimum word, prove E_min9, or
establish H1 DOMAIN. No independent verification tier is claimed.

Let T be shortcut 3x+1, A=110, B=101, and r=9/8. For a literal word U,
write T_U(x)=(3^O(U)x+C(U))/2^|U|. At Z9 block boundaries the maps are
(9x+5)/8 and (9x+7)/8. A positive ordinary Z9 source diverges, and

    L(n)=n+5+(2/9) sum_(j: block j is B) (8/9)^j.

In particular L is finite and positive. Put

    G(x)=(5x+19)/6, G0(x)=(5x+3)/6, F(x)=5(x+3)/2.

F copies source A to output110 and source B to output011. Both have the
same block clock, so L(F(x))=(5/2)L(x). Every boundary x is odd, making F
integral. G is initially admitted by n=1 mod3; G0 by n=0 mod3. Their
positive donors are smaller than n when n>19 and n>3 respectively.

## Immediate cylinder exit

For W=AAABBABBABABAA and

```text
H=111111111010111011101110101010100111110010,
```

N(W)=N(H)=42, O(W)=28 and O(H)=29. Direct carry composition gives

```text
19*3^28+2*C(H)=5*C(W)+15*2^42,
T_H(G(n))=F(T_W(n)).
```

On n=1 modulo3, n>19, both endpoints are positive integers. The
parity argument below supplies the complete head. Its clock is three
times the source clock, and the F continuation costs5/2, so the
original completion price is5/6. This is a cylinder exclusion with
an unrestricted Z9 future.

## 1. An infinite return grammar and finite exits

For D in {3,4} and k>=0 define the block words

    R_(D,k) = A^D BB A^k BB A B AA,
    E_(D,k) = A^D BB A^k BB A B BB.

Define P_3=1^9 010 and P_4=1^12 000. Their complete output heads are

    H_R = P_D 111 (011)^k 101110101010100001,
    H_E = P_D 111 (011)^k 101110101010011001.

For N=3(D+k+8), both heads have length N. H_R has 2N/3 odd
letters and H_E has 2N/3+1. The full coefficient identities are

    T_(H_R)(G(n)) = G(T_(R_(D,k))(n)),
    T_(H_E)(G(n)) = F(T_(E_(D,k))(n)).                 (1)

Here and below block words in T are expanded to their three-bit words.
The following state path proves (1) for every k, rather than by a finite
enumeration. A state (p,q) denotes px+q. An input/output edge means
T_output composed with the old state equals the new state composed with
T_input.

| Input | Output | New state (p,q) |
| --- | --- | --- |
| A^3 B from G | 1^9 010 | (15/2,71/2) |
| A^4 B from G | 1^12 000 | (15/2,71/2) |
| B | 111 | (45/2,205/2) |
| A, repeated k times | 011 each time | (45/2,205/2) |
| B | 101 | (45/2,193/2) |
| B | 110 | (45/2,179/2) |
| A | 101 | (45/2,175/2) |
| B | 010 | (15/2,53/2) |
| AA, return alternative | 100001 | G |
| BB, exit alternative | 011001 | F |

For n=1 mod3 the initial G(n) is an integer. Every return ends with A,
so its source endpoint is again 1 mod3 and its G endpoint is integral.
An exit has an integral F endpoint. Starting from an integer, a wrong
prescribed parity introduces a dyadic denominator which every later
prescribed shortcut step increases; it cannot end at an integer. Thus
these coefficient identities force every indicated parity. Positive
initial donors then have positive states throughout. The argument uses
the one source and its actual complete prefix, without changing realizers.

Let R be the set of all R_(D,k) and E the set of all E_(D,k). If the
actual infinite source word lies in either

    R^omega, or R^* E {A,B}^omega,                       (2)

and n=1 mod3, n>19, then the ordinary donor G(n) has

    L(G(n))=(5/6)L(n).                                  (3)

For infinitely many returns, each complete head clock is exactly its
source clock; at the successive boundaries the affine offset19/6 divided
by that clock tends to zero. This proves (3) along an unbounded sequence
of times. For positive shortcut orbits, x_t/A_t is nondecreasing, so its
full limit is the same. The donor has unbounded boundary states; a
positive ordinary deterministic orbit with an unbounded subsequence tends
to infinity, since infinitely many visits to a bounded set would repeat
a state and force a bounded cycle. Neither bounded k nor bounded return
lengths are required.

For a finite string of returns followed by an exit, the accumulated head
clock is three times the accumulated source clock. The F companion
therefore has original price (5/2)/3=5/6. Every return and every switch is
paid. In particular arbitrarily late exits do not acquire an unaccounted
r^j cost. Every infinite-return word contains BB infinitely often.

## 2. Entry from the missing native residue and a dyadic entry

Starting at G0, each of the following paths reaches G with equal input
and output clocks. D is any positive integer, not a substituted initial
depth.

| Input block word | Complete output head |
| --- | --- |
| A^D BAAA | 111 (011)^(D-1) 101100001111 |
| A^D BBAA | 111 (011)^(D-1) 101000110111 |
| A^D BABAA | 111 (011)^(D-1) 101100100110111 |

The first A takes G0 to (5/2,5/2), and the remaining A's loop there with
output011. B takes it to (5/2,3/2). The three displayed finishing paths
are direct coefficient identities. Their final source letter A supplies
G's guard1 mod3. Initial admission n=0 mod3 and final integrality force
the literal complete heads as above. Thus each of these prefixes followed
by either language in (2) gives an original price5/6 descent from G0(n).
This includes the actual minimum's shortest permitted initial A-run D=3.

There is also an entry requiring no ternary guard. If the source starts
with A, set J(n)=(5n+17)/8. The next Z9 boundary is odd, so n=11 mod16;
J(n) is an odd integer, and

    T_1(J(n)) = G(T_A(n)).                              (4)

The source A clock is9/8, and the one-letter head clock is3/2. Appending
either language in (2) gives

    L(J(n))=(5/6)*(9/8)/(3/2)*L(n)=(5/8)L(n).

For n>17/3 this is a positive smaller donor. This pays the whole original
history, even though input and output clocks have different lengths. It
does not turn an initial A-run of three into a deeper one: this class has
the actual word A followed by a return or exit word, hence at least four
initial A blocks.

## 3. Exact failure of one long-B repair

This obstruction is to a specified pair of donors and the specified
completion price, not to all inverse heads or all possible descents.

For an equal-length core-five affine path use states (e,h) for

    f_(e,h)(x)=(5*3^max(e,0)*x+h)/(2*3^max(-e,0)).

Write f=px+q and w=q/p. One source block with carry C in {5,7},
and an output three-bit head with j odd letters and carry c>=0, gives

    p'=3^(j-2)p,
    w'-7=(9/8)(w-7)+(7-C)/8+c/(8p').                    (5)

Consequently w>7 is forward invariant. It prevents reaching G (w=19/5)
or F (w=3), and grows at least as r per source block.

The donors (5n-51)/6 on n=0 mod3 and (5n-53)/6 on n=1 mod3
reach S=f_(-2,-55) after source AAAB. Their heads are respectively
011110010011 and110010110011. This S seemed promising because B
loops there with output110, allowing an arbitrarily long B-run. But its
escape has the following exact description:

    S --A/000--> U=f_(-4,-65),
    U --B/011--> f_(-4,125), with w=25>7,
    U --A/110--> V_4=f_(-4,25),
    V_m --A/000--> V_(m+2),       m even and m>=4,
    V_m --B/110--> f_(-m, 5(19+3^m)/4), with w>7.

An ordinary positive infinite Z9 source cannot be eventually all A or
eventually all B. Indeed the integer boundary value plus5 or plus7
would be multiplied by9/8 forever, forcing divisibility by every power
of8. Hence every ordinary continuation from S eventually has an A and
then a later B, and must enter the invariant region w>7.

It follows that these two donors cannot merge into F at original price
5/6, or return to G at that price, along any ordinary continuation after
AAAB. For a donor of slope5/6, coefficient equality with F forces the
head to have exactly the source length and one extra odd letter, by
unique factorization of2 and3; allowing a different head length cannot
evade this particular conclusion. Another price, donor, or companion is
not excluded. In particular this does not assert L(b)>=L(n).

## 4. Controls and the remaining link

For native3x-1 all word carries and all offsets change sign. The same
identities therefore use G=(5x-19)/6, G0=(5x-3)/6 and F=5(x-3)/2.
The G guard becomes n=2 mod3. Its known positive cycles have completion
zero, so the positive-L strict descent argument does not exclude them.

For native5x+1, rebuilding the two return identities R_(3,0) and
R_(3,1) with their own carries forces the shared affine slope

    -19226214252213/1290144389506490 < 0.

Thus this same return grammar has no positive affine supplier under that
control. Independently, the universal A->110, B->011 companion would be
(119x+35)/34, never integral at an ordinary integer. The checker derives
these constants and replays three native cycles for each control.

This gives a complete original-price construction across repeated BB,
including a native-zero entrance and arbitrarily many paid returns.
What remains open is incidence: a global minimum's actual word need not
enter this grammar. The unbounded transducer does not make that assertion.
Finite head pools still miss explicit late-tail and long-B prefixes.
Neither their misses nor the exact obstruction in section3 closes the
remaining word classes. H1 source-dependent grouping and DOMAIN are
separate from this Z9 construction.

The shared evidence checks the symbolic edges, original prices, native
controls and complete ordinary integer histories. The all-k reduction is
the displayed looping state, not a finite census.
