---
name: theory/g0_cycles/L11481_resonant_initial_numerator_exclusion/_proof
desc: "Full argument, finite obligations and verification scope for the resonant numerator exclusion."
tags: []
sources: []
created: 2026-10-29T03:06:16Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L11481_resonant_initial_numerator_exclusion/_proof

***

The complete author proof is sections 1 through 3 below. They write p=2^18,
D=p-1, B0=(p*z_B-z_A)/D, mu_i for the slope that corresponds to z_i, and K1
for the equality B0=T_g(-1/4), which they contradict. DENS and HW are in
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the actual BOD conventions]]. The theorem on this card
assumes the explicit finite-word height and cylinder hypotheses; the scope section of
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/resonance|the resonant numerator argument]]
explains how the conditional actual-unit geometry supplies them.
That application is not an additional unproved premise of the finite-word
statement.

Verification record: author derivation and exact executable local
certificates only. The linked evidence rebuilds eleven rejecting prefixes,
all 16256 early-defect fourteen-letter cylinders and the five initial
residue obstructions. It also checks the four native comparison cycles
and their correct shifted constants. No independent or formal review,
source-proof acceptance or integer-cycle coverage is asserted.

## 1. The length offset has only five possibilities

Height order and DENS/HW force A<B. Set n=B-A, F=S_B-S_A. From
|n*log2(3)-F-18|<1.01 and F>=n one gets n>=30, hence F>=30. There is a
unique dominant binary term in B0, so K1 gives

    S_B=G+20.                                           (1)

Let l=|g| and q=B-l. Since exponent minus length is even, q is even.
The normalized positive-intercept bounds give

    mu_B/3 <= B0 <65*mu_B,
    mu_g/12 <= T_g(-1/4) <64*mu_g.

For a nonempty BOD word, its normalized intercept is at least 1/3.
DENS gives the upper bound by the geometric series
(1/3)*sum_(t>=0) 8*(2^(3/2)/3)^t =24+16*sqrt(2)<64.
Also mu_B/mu_A>2^16 and z_A>=0, so z_B>z_A; these facts justify the
barycenter bounds even when A=0.

Consequently

    1/780 < mu_B/mu_g =3^q/2^20 <192.

The exact inequalities 780*3^6<2^20 and 3^18>192*2^20 leave only

    q in {8,10,12,14,16}.                               (2)

In particular l=B-q>=n-q>=14. No upper bound on n, no limit on the number
of lower defects, and no real compact-set separation is needed below.

## 2. The coupled local word forces seven leading ones

Finite local lemma: if g has length at least 14 and the upper word 13g and
its forced lower word under Y+1=(25/6)(X+1) are BOD-admissible in some block
phases, then g begins with seven ones.

An eleven-leaf prefix certificate proves the local lemma. A first 3 after
zero through five ones immediately rejects: the forced lower prefixes are
32, 3112, 312, 315, 3133 and 31313, respectively. The first four have
forbidden exponents; the last two have no admissible block phase. With six
leading ones, the only surviving prefixes are 1111113, 11111131,
11111133 and 111111331. Their five terminal extensions
111111311, 111111313, 1111113311, 1111113313 and 111111333 all reject,
by a forbidden exponent or by the phase condition in the upper or lower
word. Hence this branch cannot reach length ten.

The retained exact certificate also checks all 2^14-2^7=16256
fourteen-letter words with a 3 in one of their first seven places. For each
word the exact
upper odd cylinder has precision sum(13g)+1. The image has one less binary
bit. Either the upper word has no admissible phase or the forced lower word
has a forbidden exponent or has no admissible phase. Zero cases remain.
There is no depth-limit inference: a forbidden prefix cannot be repaired by
continuing the word. No graph-completion claim is needed for this lemma.

This is also implied by the complete 114-state graph in [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/alternative_bound|the alternative bound]]; its paths
with fewer than seven leading ones have length at most nine. The direct
cylinder certificate avoids using the graph JSON as a premise.

Write g=1^L v with L>=7, allowing v empty. For a word w let

    N_w=2^sum(w)*T_w(0).

This is an odd positive integer when w is nonempty, and N_empty=0. The
exact numerator of the upper target is

    m_g=2^(G+2)*T_g(-1/4)=4*N_g-3^l
       =3^(l+1)+2^(L+2)*(N_v-3^|v|).                    (3)

Thus m_g==3^(l+1) modulo 2^9.

## 3. K1 now forces a forbidden prefix of the entire initial word

Let W be the complete initial word from 0 to B. Let N_A denote the
numerator of its prefix to A and N_B=N_W. Multiplying K1 by 2^(G+2) and
using (1) gives the exact equality

    N_B = D*m_g + 2^(F-18)*N_A.                          (4)

The second term is divisible by 2^12 because F>=30. Combining (3), (4)
and D== -1 modulo 2^18 gives, in the odd-denominator binary residue ring,

    y_0 := N_B/3^B == -3^(l+1-B) = -3^(1-q) mod 2^8.   (5)

This retains the lower-prefix term. It does not presume A is large or
positive; A=0 is included by N_A=0. The shortened initial-prefix decoder
restricted to the lower prefix is therefore unnecessary.

For any word W=(e_0,...,e_(B-1)), the exact numerator recurrence is

    N_W=3^(B-1)+2^e_0*N_tail.

Before the last letter, N_tail is odd. Therefore the initial letters of W
are recovered literally from y=N_W/3^B by the auxiliary map

    e=v2(3y-1),   y <- (3y-1)/2^e.                     (6)

This is an algebraic decoder for a 3x+1 word; it is not an assertion that
the original orbit is a 3x-1 orbit. Here B>=30, so all first three letters
have nonempty tails and (6) is exact at every step needed.

The five residues from (2) force:

| q | y_0 mod 256 | initial letters or obstruction | sufficient bits |
| --- | --- | --- | --- |
| 8 | 221 | 1, then exponent at least 4 | 5 |
| 10 | 53 | 1,2 | 4 |
| 12 | 205 | 1,3,3 | 8 |
| 14 | 165 | 1,2 | 4 |
| 16 | 189 | 1, then exponent at least 4 | 5 |

Four rows contain a forbidden exponent. In the q=12 row the second and
third letters are both 3 in the first phase-zero block. Hence that row is
also impossible. Every possible q is excluded, contradicting K1.
