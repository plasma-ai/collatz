---
name: theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/grammar
desc: "A direct three-state tile count and an unconditional upper-convergent reduction from expanded period thirty."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/grammar

## A direct full-language bound without endpoint padding

Use the hypotheses and notation of the elementary part of L2914. The complete
folded word is tiled by P,R,AB,DB,AEB. Its binary up/down skeleton is mechanical
with 9/22<gamma=c/n<1/2, so it has at most l+1 binary length-l factors, no DD,
no UUU, and more than 9l/22-1 down symbols in each length-l factor.

The tile language has three states: 0 is a tile boundary, 1 is just after A,
and 2 is just after D or E. Its labeled transitions are

    0 --P,R--> 0,  0 --A--> 1,  0 --D--> 2,
    1 --B--> 0,    1 --E--> 2,  2 --B--> 0.

The corresponding matrices after forgetting the full labels but keeping the
binary label are

    U=[[1,1,0],[1,0,0],[1,0,0]],
    D=[[1,0,1],[0,0,1],[0,0,0]].

Every complete context is a labeled path in this automaton, including a
context which starts inside a tile. For a nonempty fixed binary word, paths
from state 2 duplicate precisely those from state 1 if the first symbol is U;
if the first symbol is D there is no path from state 2. Paths from states 0
and 1 have different first full labels. The exact number of full words for a
binary word w is consequently

    (1,1,0) M_w (1,1,1)^T.                            (9)

An upper bound would suffice, but the equality makes the short counts below
particularly transparent.

Put v=(2,1,1)^T. Direct multiplication gives

    DU v=(5,2,0)^T <= (5/2)v,
    DU^2 v=(8,3,0)^T <=4v,
    D(1,1,1)^T=(2,1,0)^T<=v.

Any nonempty binary factor has the form

    U^s (DU^r1)...(DU^rk) D^epsilon,

where 0<=s<=2, each rj is one or two, and epsilon is zero or one. A final
up block may be a truncation of the actual gap; its matrix is still DU or
DU^2, so no boundary extension is needed. The all-up words of length one
or two are included by k=epsilon=0.

The initial factors are

    (1,1,0)U^s v = A_s,
    A_0=3, A_1=5, A_2=8.

The block weights are exactly obtained by assigning weight 8/5 to U and
25/16 to D: their products on DU and DUU are 5/2 and 4. Therefore, if w
has length l and d down symbols, (9) is at most

    A_s (5/8)^s (16/25)^epsilon
        (8/5)^(l-d)(25/16)^d.

For s=0,1,2 the first factor before (16/25)^epsilon is respectively
3,25/8,25/8, hence at most 25/8. Put q=25000^(1/22). Mechanical balance and
the exact identity (8/5)^22(125/128)^9=25000 give

    (8/5)^(l-d)(25/16)^d
      =(8/5)^l(125/128)^d
      <(128/125)q^l.

Multiplication by 25/8 gives the full, unrestricted context bound

    p(l)<(16/5)(l+1)q^l,  q=25000^(1/22).             (10)

Every fold decoration is retained. This strengthens the earlier
26(l+7)q^l bound by removing the artificial extensions of the window.

## Unconditional upper convergents for every n>=30

Let F=3n+2c and K=2n+c be the physical total exponent and odd period. Primitivity
gives gcd(n,c)=1, and the transformation has determinant one, so

    gcd(F,K)=1.

Positive unit forcing gives

    0<F/K-log2(3)<1/(3m log2).                        (11)

Since K<5n/2 and log2>2/3, it is enough to prove m>(25/4)n^2 in order to
obtain the strict Legendre threshold

    0<F/K-log2(3)<1/(2K^2).

The reduced rational F/K is then an upper continued-fraction convergent of
log2(3). The use of Legendre's elementary continued-fraction criterion is
the same as in the L2916 consumer; no transcendence or effective measure
is being supplied by it.

### Uniform tail starting at n=101

Put

    C_l=(16/5)(l+1)q^l,
    S_l=(27/2)3^(2l+floor(9l/22)).

If n>C_l, (10) gives repeated complete contexts. Ordinary integer terminal
spacing and L2914's Delta<2m/27 give m>S_l.

The exact comparisons

    q<8/5, q^5<10, q^4<101/16

follow, after clearing powers, from

    25000*5^22<8^22,
    25000^5<10^22,
    25000^2*16^11<101^11.

In particular C_4=16q^4<101 and C_5<192. At l=4,

    S_4=(27/2)3^9=265720.5
       >(25/4)*192^2 >(25/4)C_5^2.

For l>=4, S_(l+1)/S_l>=9, whereas

    (C_(l+2)/C_(l+1))^2
      =q^2*((l+3)/(l+2))^2
      <(64/25)*(7/6)^2=784/225<9.

Thus S_l>(25/4)C_(l+1)^2 for all l>=4. For every n>=101 choose the largest
l with C_l<n. It exists and is at least four. Then n<=C_(l+1), and

    m>S_l>(25/4)n^2.

### The finite context bridge from n=30

The short binary factors and their exact full-word counts from (9) are:

| l | binary factor : count |
| --- | --- |
| 3 | UUD:8, UDU:7, DUU:7, DUD:7 |
| 4 | UUDU:11, UDUU:12, UDUD:12, DUUD:11, DUDU:10 |
| 5 | UUDUD:19, UDUUD:19, UDUDU:17, DUUDU:15, DUDUU:17, DUDUD:17 |

These lists exhaust all binary words of the stated lengths with no DD or
UUU and with the down-count bounds implied by 9/22<gamma<1/2. Thus

    p(3)<=29, p(4)<=56, p(5)<=104.                    (12)

For 30<=n<=68, the length-three bound gives

    m>S_3=(27/2)3^7=29524.5 >(25/4)*68^2.

For 57<=n<=206, the length-four bound gives

    m>S_4=265720.5 >(25/4)*206^2.

These intervals overlap and meet the uniform n>=101 tail. Consequently every
ordinary P/R/V cycle with n>=30 satisfies Legendre's criterion. The l=5
count is retained as an additional exact check, but is not needed for the
bridge. The proof in [_proof.md](_proof.md) supplies the n<30 range and the complete
continued-fraction remainder.
