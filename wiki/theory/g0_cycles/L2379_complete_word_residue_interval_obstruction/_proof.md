---
name: theory/g0_cycles/L2379_complete_word_residue_interval_obstruction/_proof
desc: "Exact argument and limitations for L2379."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:35:00Z
---

# theory/g0_cycles/L2379_complete_word_residue_interval_obstruction/_proof

***

## Complete increments and the arithmetic test

Write P_p(w) for the unsigned affine numerator of a positive exponent
word and J_p(w,F) for its signed numerator. On disjoint replacement
intervals whose lengths, total exponents and sign parities are unchanged,
affine composition gives

    Delta P_full = sum 2^A_prefix * p^n_suffix * Delta P_interval,
    Delta J_full = sum eps_suffix * 2^A_prefix * p^n_suffix * Delta J_interval.

The multipliers are unchanged by other choices, so the increments add.
Require also that every choice retain the plus-pair identity and that
at least one u_j be nonzero. Then g>0. For each resulting plus-pair
word L,R, L2372 gives P(LR)=(X+Y)U. Its remaining
ordinary sum condition is q|U. Every binary choice has
U=U0+sum x_j*u_j, with x_j in{0,1}; hence U is congruent to U0
modulo g and lies in[Umin,Umax]. This proves the necessary test in the
statement. If h=gcd(q,g), it first requires h|U0 and then fixes m in
one residue class modulo g/h. It remains necessary to realize the actual
word and clear the signed conductor; passing this test alone does neither.

## Exact source and binary switches

Use the source A0B0, its21 flags F0, and forcing f from L2373.
Its two blocks have clocks(length326,total517). Its initial plus pair is

    L0=(1,1,5,2,1,3), R0=(6,2,1,1,1,2).

Append the generator list (G N^3 G N^4 G N^4)^8, where

    G_L=(1,1,1,1,5,1), G_R=(2,2,1,1,2,2),
    N_L=(2,1),         N_R=(1,2).

There are24 G pieces. Independently exchange each G with its following
first N in both halves. Transport flags with their letters. The intervals
are disjoint and retain their clocks and parities; all21 flags remain
admissible. Both generators are minus pairs at k=2, so all complete words
retain P(R)-P(L)=2(X+Y), X=2^517,Y=3^326.

At the original f, the residuals are q=7 and qM=5. Compute the24
exact increments (u_j,v_j) by composing each single switch. The finite
polynomial product of (1+z^u_j*w^v_j), with exponents reduced modulo
(7,5), has2396745 in its coefficient at(0,0). A separate split into
two12-switch lists gives the same count. The support contains7 residues:
all signed increments are zero modulo5. Every accepted actual word is
ordinary by L2372's full inverse-grid criterion. This is not full support
on the35-element product group.

For mask183, whose set bits specify switches using zero-based positions,
the complete literal reconstruction gives original period1304, sum
period652, minimum in(44f,45f), and maximum in(95999f,96000f).
The source maximum is in(100736f,100737f). Every inverse phase and every
literal valuation is checked, so this is a strict original-rank decrease.
The complete reconstruction of64 accepted masks gives63 strict decreases;
no optimum over all accepted words is asserted.

At f=1, q has511 bits and qM has1033 bits. The24 increments have

    g=19170017280=3210*2^13*3^6.

The exact interval and congruence have no common m. The independent
two-list calculation also gives no solution to Delta U=-U0 modulo q,
and only the zero mask has Delta U=0 modulo q. The first test is affine
because the original control source is not itself ordinary at f=1.

## Closing-tail and enlarged-prefix repair

All endpoint pairs below are obtained by enumerating positive exponent
words at exactly the specified clocks and matching their exact P values.
For a pair of clocks(length n,total b), plus means
P(R)-P(L)=2(2^b+3^n), and minus means
P(R)-P(L)=2(2^b-3^n).

The final three N pieces have clocks(6,9); there is only one minus pair,
the original. The initial clocks(6,13) likewise have only one plus pair.
Replacing the entire final G N^4 at clocks(14,22) gives723 minus pairs.
The first23 remaining switches have gcd91689598379704320, and the
arithmetic interval test excludes every one of these tail repairs at f1.

For the enlarged grammar absorb the first G into the initial piece. Allow
every plus pair at clocks(12,23): there are4025. Keep the following
three N pieces, retain switches at the next22 G pieces, and use every
minus pair at clocks(14,22) for the final G N^4. All complete halves
still have clocks(326,517). The22 middle increments have

    g=48071756155298418524160=3210*2^32*3^20,
    gcd(q,g)=1.

For each endpoint pair let U* be its complete numerator before the middle
switches. Across all choices, any integer m=U/q must lie in[37946,47128].
For each of the4025*723 endpoint pairs the required residue is

    m == U* q^(-1) (mod g).

None lies in that interval. The checker verifies this by an indexed
residue join and independently by the full endpoint product. This proves
that no word in the enlarged grammar has an ordinary unit-forcing sum,
even allowing arbitrary admissible flags. A signed repair alone cannot
repair this failure.

All counts and exact inequalities are recomputed from the specified words
in the retained evidence, with checks active under Python optimization.
The enlarged grammar has12205739212800 distinct complete word pairs;
the exclusion uses the arithmetic interval test, not a trajectory cutoff.

## Scope and changed-map controls

The composition formulas hold for an odd multiplier p and the full
residuals use the original forcing f. The displayed generator identities
are identities for p3; they are not silently reused at p5. The p3 clocks
here also have2^517<5^326, so they cannot close a positive-forcing p5
sum. Negative forcing and negative ordinary sources do not give the
positive source used here. No native control cycle is excluded.

The tested H4 source is not an actual forcing-one source and is outside
the held H>=40 residual. No E_min source is asserted to belong to this
grammar. A finite empty grammar neither refutes a source-conditioned
word construction nor supplies its universal existence theorem.
