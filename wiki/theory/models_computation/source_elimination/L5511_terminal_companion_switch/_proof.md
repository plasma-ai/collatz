---
name: theory/models_computation/source_elimination/L5511_terminal_companion_switch/_proof
desc: "An infinite companion-deadline counterexample admits a fresh smaller-rank companion on an exact terminal guard."
tags: []
sources: []
created: 2026-10-27T22:50:25Z
updated: 2026-10-27T22:50:25Z
---

# theory/models_computation/source_elimination/L5511_terminal_companion_switch/_proof

[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|..]]

***

Author-recorded mathematics only. Write T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even positive x. If y is the odd part of x, define rho(x)=(y+1)(2/3)^v3(y+1). The original n and its rank R remain fixed. H(R) denotes the induction hypothesis that every smaller canonical rank terminates. A positive companion of rank below R pays n under H(R) when their literal orbits meet. H(R) is not an unconditional convergence assertion.

## Even waiting for the fixed companion to terminate is insufficient

The following infinite family makes the failure symbolic and supplies a
new terminal switch. Put

    N0=181549864782, D=188286357654=2*3^23,
    N=N0+D*j, j>=0, X=2^N,
    K=(2^(N+6)+17)/3^23,
    n=2^30*K-5, m=2^27*K-5,
    u=(2^N-1)/27, V=(2^N-1)/9,
    B=N-3, A=2N/3+2.

These are exact compressed positive integers. Repeated squaring checks

    2^N0=122091935041 modulo 3^24,
    2^(N0+6)+17=2*3^23 modulo 3^24,
    N0=0 modulo 54, N0!=0 modulo 162.

The period D preserves these equalities; the elementary order assertion
2^(2*3^r)=1 mod3^(r+1) follows inductively by cubing and the binomial
formula. Thus K is positive odd and K=2 mod3, so 3|n and rho(n)=R=n+1.
Likewise u is positive odd with v3(u)=1. One can see its exact valuation
without using an external lifting theorem: for even N the same cubing
induction gives v3(2^N-1)=1+v3(N)=4 here. For the remaining factor of N/2 prime to3,
factor x^r-1=(x-1)(1+x+...+x^(r-1)); the latter factor is r
modulo3, so it contributes no extra valuation. Finally

    9^10*K=3+2^6*u,  V=3u,  V=7 modulo 8.

These are precisely the changed-companion entry guards with ell=10,h=5.
In particular rho(m)<R/12. The source and m enter (81V-1,V-1) at
clocks 36 and 33. Their common native word EOO gives

    source:    81*2^B-10 at clock 39,
    companion: 2^B       at clock 36.

For the next B letters the companion uses only E. Write q=B/3; it is a
positive odd integer. The source follows (EOO)^q, with actual endpoints

    z_i=3^(4+2i)*2^(B-3i)-10, 0<=i<=q.

This follows from the negative reference cycle -10,-5,-7,-10. At each
nonterminal block the variable term is divisible by eight, proving all
three actual parities. Thus

    T^(N+36)(n)=3^A-10,
    T^(N+33)(m)=1.

The latter is m's first visit to 1. The bounds below give
m=(R-36)/8>2^(N-7) for N>=10, and native T(x)>=x/2 gives
T^i(m)>2^(N-43)>1 for every i<=36. The subsequent divisions are the
full length-B even run. The original source
has no rank decrease through N+36, despite the companion's termination.

Here are explicit bounds proving that last assertion. With
c=2^36/3^23<1,

    R=c*2^N+17*2^30/3^23-4 < 2^N,
    R>2^(N-3).

The second inequality follows already for N>=10 from
(c-1/8)*2^10>4. The original packet and five-odd prefix have no rank
decrease by the earlier ell>=10 prefix proof. The ranks along the head
EOO are at least (9/2)*2^N-4>R. Let

    L_i=3^(4+2i)*2^(B-3i).

Before the last cycle endpoint the odd ranks in the i-th block are
L_i/2-4. These increase with i and start at (81/16)*2^N-4>R.
The last endpoint has ternary valuation exactly two in its increment,
so its rank is 4*3^(A-2)-4=36*9^q-4>8^(q+1)=2^N>R.
Every intervening even point normalizes to one of these checked odd
points. All bounds hold on the whole displayed N progression.

Therefore termination of the fixed lower-rank companion does not force
the source to have met it or paid its rank by the aligned deadline.
The unmatched source terminal atom at 3^A-10 cannot be discarded.

## A changed companion repairs an infinite subfamily after that deadline

Take j=18 modulo 2^18 in the preceding family. Equivalently,

    A=688446 modulo 2^20,
    Y=3^A=2488121 modulo 2^22.

The equivalence uses A=A0+125524238436*j, whose step has exact binary
valuation two. The same elementary squaring computation shows the
period of 3 modulo 2^22 to be 2^20. Thus this is a genuine infinite
subfamily of the already integral originals, not a new independent lift.

Choose the new original companion

    b=2*3^(A+2)-1, rho(b)=2^(A+3)<2^B<R.

The strict exponent inequality follows from N/3>8. At its first odd
image b is 27Y-1. Put

    S=OOOOEOEOEEEOEEOOEOOOEO,
    U=EOEOEOEOOEEEOEOEEOOOEE.

Both words have length 22. S has 13 odd letters and U has 10. Their
exact affine identity is

    T_S(Y-10)=T_U(27Y-1)=(3^13*Y+3522821)/2^22.

They are native at Y=2488121; adding 2^22 to Y changes every proper
prefix by an even integer. This proves native legality on the whole
guard. Hence the unchanged original and new b meet at clocks

    source N+58, companion 23.

This merger is later than the old m's first hitting time and has no
earlier forward rank decrease. For the stronger assertion of no decrease
even at the meeting, retain the extra odd-endpoint guard

    j=262162 modulo 2^19,
    A=1737022 modulo 2^21,
    Y=6682425 modulo 2^23.

On that nonempty subfamily the merger strictly precedes every forward
rank decrease. The broader guard still has its literal merger and
no-strictly-earlier-payment conclusion; its even meeting endpoints are
not silently assumed to have high rank. To check the remaining 22 source
letters without materializing Y, write a checkpoint as

    (3^o*Y+c_i)/2^i.

At each odd checkpoint s_i=v3(c_i+2^i) is finite. The first source
letter is O, so c_i is odd for i>=1; the zero case c_i=-2^i is
impossible there, and i=0 gives c_i+1=-9. Since A is huge,
v3(3^oY+c_i+2^i)=s_i. Put M=N/3. The rank is

    C_i*9^M+E_i,
    C_i=3^(o+2)*2^s_i/(2^i*3^s_i),
    E_i=(c_i+2^i)*2^s_i/(2^i*3^s_i).

The finite exact table in the retained evidence's exact coefficient calculation, including the now-odd
meeting endpoint at i=22 on the stronger guard, has at M=400,
C_i*9^M>=8^M and C_i*9^M+E_i>8^M for every odd checkpoint.
The difference C_i*9^M-8^M is then positive and increasing with M.
Thus every such rank is greater than 8^M=2^N>R for all M>=400.
The final source letter is O, so every earlier even point reaches a
checked odd checkpoint within the known word, and the extra guard makes
the endpoint itself a checked odd point. All original M are much
larger than 400. This retains every small-parameter exception explicitly:
there are none in the stated N progression.

The retained evidence recomputes the modular lift,
both affine words, the entire finite rank table and the exponent bounds.
The two unbounded native runs are checked by their displayed exact cycle
formulas, not by a numerical traversal of the enormous original.

## Atoms, controls, and exact remaining gap

For every new original the atom is still a_n=4/R^2. The deadline
comparison at clocks N+36 and N+33 has boundary

    delta_n-delta_m-delta_(3^A-10)+delta_1.

The unmatched source atom remains. Termination of m is not absorption
of n. On the proved switched subfamily, the literal source/new-companion
prefix difference has boundary delta_n-delta_b and norm at most N+81.
Thus its weighted transport cost is at most (N+81)*a_n. Since
R>2^(N-3), this is at most 256*(N+81)*4^-N, summable on the stated
progression. This is a cost bound for this proved subfamily, not a
vanishing bound for the remaining original-source mass.

The native original prefix begins OO at n=3 mod4. For 3x-1 and 5x+1
the first odd image of such an n is even, so the same certificate fails
its literal plus-three guard. The complete positive control cycles
through 5 and 17 for 3x-1 and through 13 and 17 for 5x+1 keep their
positive cycle indicators. No grammar witness alone is transferred to
a control; native letters, coefficients and original rank must all hold.
