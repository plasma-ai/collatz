---
name: theory/g0_cycles/L2936_ternary_return_descent/_proof
desc: "Exact affine returns, negative-unit exit decoding, count repayment and full ordinary cyclic descent."
tags: []
sources: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:35:00Z
---

# theory/g0_cycles/L2936_ternary_return_descent/_proof

This is an author-recorded proof. No arbitrary-source selection is used.

## Word data and the returns

For a positive exponent word w put K=length(w), A=sum(w),
Delta=2^A−3^K and F_w(x)=(3^K x+rho_w)/2^A. Appending a gives

    rho_(w,a)=3 rho_w+2^A,       A_(w,a)=A+a.

Write P=(1,2), Q=(1,2,2), H(x)=(x+2)/3 and M(x)=(x+3)/2.
The following table gives complete integer identities.

| Source | Target | K | A | Delta | rho_source | rho_target | Saving |
|---|---|---:|---:|---:|---:|---:|---:|
| U=(1,2,1,2,1,4,1,1,1,1,2) | (1^8,4,2,3) | 11 | 17 | −46075 | 695783 | 201211 | 1 |
| B=(1,2,2,2) | (1,1,1,4) | 4 | 7 | 47 | 101 | 65 | 2 |
| E=(2) | (2) | 1 | 2 | 1 | 1 | 1 | 0 |
| C1=P Q^2 P | (1^6,2,1,2,5) | 10 | 16 | 6487 | 171469 | 61481 | 3 |
| C2=P^2 Q^2 P | (1^9,3,2,5) | 12 | 19 | −7153 | 1666997 | 550897 | 4 |

Every row satisfies

    3 rho_target=rho_source+2Delta,
    H F_source=F_target H.                         (1)

The displayed recurrence verifies every entry, so the table is an exact
certificate rather than a finite numerical extrapolation. Negative Delta
for U and C2 means their affine source maps are expanding.

There is also an unbounded Q insertion. Direct calculation gives

    F_(1) H=M,       M F_Q=F_(1,1,3) M.            (2)

For S in {U,B,C1,C2}, its target t begins with 1. Equation (1) is therefore
H F_S=F_tail(t) M. For every r>=0, (2) gives

    H F_(Q^r S)=F_((1),(1,1,3)^r,tail(t)) H.       (3)

Both new words have counts (K_S+3r,A_S+5r). Q has two blocks while
(1,1,3) has one; deleting or adding a first 1 changes no block count.
Thus the saving in (3) is r plus the saving of S. Equations (1) and (3)
compose for arbitrary finite concatenations.

## Exact negative-unit interpretation of exits

This derivation also identifies the limitation of free target-clock changes.
For positive rational lambda and positive odd integers alpha,beta, set

    C_(lambda,alpha)(x)=lambda(x+5)−alpha.

For a source word s with counts k,a, put

    D_s=rho_s+5(2^a−3^k),
    z=alpha+lambda D_s/3^k.

For a target word t of counts l,b, coefficient comparison shows that

    C_(mu,beta) F_s=F_t C_(lambda,alpha)            (4)

holds exactly when

    mu=lambda 3^(l−k)2^(a−b),
    (3^l z−rho_t)/2^b=beta.                       (5)

The second equation is the composition of the 3x−1 branches of t.
Conversely, a native 3x−1 path from z to beta gives (4). If the second
equation holds for a positive word and positive odd integer beta, reverse
the letters using v -> (2^e v+1)/3. Every reverse value is positive and
has odd numerator and odd denominator. Each forward division then has
exact exponent e. Thus (5) is an exact native-path characterization, not
just a relaxed affine equality. In particular a beta=1 exit exists precisely
when that rational 3x−1 orbit reaches 1. An earlier visit to 1 can be
followed by exponent-one steps.

This characterization alone does not make the corresponding positive
open target ordinary. Its endpoint C_(mu,beta)(x_end) must also be an odd
integer. Complete cyclic identities below supply that condition globally;
an isolated dual exit does not.

For H, lambda=1/3 and alpha=1. Since F_P fixes −5, an exit from P^r
back to G=(9x−11)/8 is impossible for every r: at x=−5 its target would
map H(−5)=−1 to G(−5)=−7, whereas each positive 3x+1 branch preserves
[−1,infinity). This rules out that chart, not every exit chart.

More strongly, let s=P^r Q, r>=0, and allow an arbitrary target length
and any positive mu, but insist on an exit C_(mu,1). Here

    D_s=3*2^(3r+4),
    z=1+2^(3r+4)/3^(2r+3).

The first 3r+3 exact 3x−1 exponents are one: at each preceding step
z−1 has 2-adic valuation at least two. After those steps the value is

    z_r=1+2*3^r.                                  (6)

For r=1,2 the values 7 and 19 enter the cycle 7,5. For r=3,4 the values
55 and 163 enter the cycle 55,41,61,91,17,25,37. These exact cycles avoid 1.
Consequently P^r Q has no C_(mu,1) exit of any target length for these
four r. This is an all-length failure of this specified family of charts;
it is not a prohibition on a different beta or a longer source.

## Two-Q repair and repayment of both counts

For s=P^r Q^2 the same initial 3r+3 ones leave the dual value

    1+118*3^(r−3).

At r=1 and r=2 the remaining exact paths to 1 are

    127/9 -> 31/3 -> 15 -> 11 -> 1,   exponents (2,1,2,5),
    121/3 -> 15 -> 11 -> 1,           exponents (3,2,5).

Together with the preceding ones these are exactly the target words in
the C1 and C2 rows. Equation (5) gives mu=3/8 and beta=1 in both cases.
Finally

    H F_P=C_(3/8,1).

Consuming one further source P with no target letter restores H. It
repays the extra two target odd steps and extra three target divisions.
The complete words therefore have equal separate K,A, not merely a
matching slope. This proves the two repaired rows by a second derivation.

For comparison, allowing beta=7 already gives

    C_(4,7) F_(P Q)=F_(1^6) H.

This exit is valid algebraically, but its changed chart and counts by
themselves supply no closed target. It explains why the beta=1 failure
must not be extended to all chart choices.

## Complete dyadic recovery interface

Put J=(2,1), G=(9x−11)/8, and

    L=P J P^2 Q,
    W=P^3 Q^2 P Q^2 P Q^2,
    R=(2,1,1,2,1,2,2,1,2,1,4,1,1,2,1,2,1,8,1),
    L'=(1,1,2,5,1,1,1,2),       W'=(1^12,R).

Direct affine comparison with the recurrence above gives

    H F_L=F_L' G,       G F_W=F_W' H,
    G F_P=F_J G,        G F_Q=F_(1,1,3) G.         (7)

The window L W and target L' W' have counts (39,62) and saving eleven.
For any concatenation Z of H returns, (1), (3) and (7) replace

    source L Z W       by       target L' tau(Z) W'.

Their counts agree and their saving is eleven plus that of Z.
Equations (2) and (7) also allow Q^r immediately before W, with target
(1),(1,1,3)^r,(1^11,R) replacing that Q^r W; this adds saving r.
Arbitrary cyclic concatenations of P, Q and these complete windows obey

    8 rho_target=9 rho_source−11Delta.             (8)

A Q or complete window gives a strict saving. All words displayed here
have A<2K, except E which has equality; any non-E H return makes that
inequality strict in the H language. The G language always has A<2K.

## Ordinary closure and primitive rank

For a closed positive source, x=rho_source/Delta and Delta>0. Delta is
coprime to six. In the H language, (1) gives

    y=rho_target/Delta=(x+2)/3.

If x is an integer, Delta divides rho_source, so (1) and coprimality
give Delta dividing rho_target. Equation (8) gives the same implication
for the G language. At a rotated target cut the numerator identity

    2^e rho_next=3 rho_current+Delta

propagates that divisibility. Every target numerator is positive and odd;
division by the positive odd Delta makes every target vertex positive
and odd. Each prescribed exponent is therefore its exact valuation.
This is where the hypothesis of one closed ordinary source is essential.

For a reduced rational source p/q, q is coprime to six. In the H case
the target denominator both divides Delta and divides 3q. Hence it
divides q; the inverse relation x=3y−2 gives the opposite divisibility.
The full reduced denominators are equal. For (8), the two slopes are
9/8 and 8/9, and the same argument using coprimality to six gives equality.

Since Delta>0, the source excess A−K is positive. The only positive
ordinary odd fixed point of 3x+1 is 1, with exponent
two. A word presenting that cycle has A=2K. The strict A<2K above
therefore excludes a trivial target. Let its primitive root repeat d
times. If d>1, its primitive excess (A−K)/d is smaller than the primitive
source excess A−K. If d=1, the proven block saving lowers the second
coordinate. Thus the original primitive rank decreases. No assertion
that the target remains in the source language is needed.

The consequence is that a globally least-rank countercycle cannot admit
the stated parsing. It is not an unconditional exclusion of every cycle
in a subclass independently of what smaller cycles might exist.

## Controls and the open implication

The two negative-unit cycles are active obstructions in (6), not excluded
by the construction. Negating the forcing conjugates the H identities to
the chart (x−2)/3; their conditional parsing hypothesis does not cover the
native cycles through 5 and 17. Multiplier five changes the identities.
Its cycles through 13 and 17 remain exact controls.

Universal strict ordinary cyclic selection, or universal coverage by an
adequate set of returns, remains unproved. The finite grammar checks in the
research account only delimit these explicit languages. No negative-unit
convergence conjecture, rational-source exclusion, or bounded-carry premise
is used in the proof.
