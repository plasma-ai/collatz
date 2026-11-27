---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/minimum_selection
desc: "Complementary proper-arc inequalities select exactly the closed minimum phases; ordinary endpoint sections give a conditional exclusion consumer."
created: 2026-10-29T17:40:00Z
updated: 2026-10-29T17:40:00Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/minimum_selection

All statements are author-recorded, without independent review. The
[canonical source notation](_index.md) applies throughout.

## Closed minimum height

Put Y_i=X_i+1 and c=129/128. The canonical recurrence is

    Y_(i+1)=s_iY_i+c,  s_i=3^(a_i+4)/2^(a_i+8).

For an ordinary source Y_i>c. With r=3^K/2^E<1, multiplication gives

    r=product_i(1-c/Y_i).

The elementary inequality1-product(1-t_i)<=sum t_i, for 0<t_i<1,
implies

    Y_min <= Nc/(1-r),
    X_min <= U := 129N*2^E/(128D)-1.                 (7)

**Proved:** some canonical anchor of an ordinary source is in[131,U].
This is a bound on the canonical minimum only. It is never applied as
a bound on every anchor, or confused with the physical minimum rank.

## Exact global phase selection

**Proved.** Let a cyclic affine word have maps

    F_i(x)=a_i x+b_i,  a_i>0, b_i>0,
    r=product a_i<1.

It has a unique positive closed orbit. At phase i intersect, over all
proper arcs to other phases j, the conditions

    F_(i to j)(m)>=m,
    F_(j to i)^(-1)(m)>=m,       m>0.                 (9)

This intersection is nonempty if and only if phase i attains the
minimum of that closed orbit. For distinct canonical values it selects
exactly one phase. Repeated words may correctly select tied copies.
The selector uses the full cyclic word through complementary arcs,
but does not test whether D divides C.

**Proof.** For two complementary arcs write

    F(x)=a x+b, G(x)=c x+d, ac=r<1, a,b,c,d>0.

Their closed values satisfy

    x_i=(cb+d)/(1-ac), x_j=(b+ad)/(1-ac),
    x_j-x_i=[b(1-c)-d(1-a)]/(1-ac).                 (10)

The backward condition is(1-c)m>=d. If c>=1 it is impossible for
positive m, and a<1 makes(10) negative too: i is not a minimum. If
c<1 it gives m>=d/(1-c). For a>=1 the forward condition is automatic
and (10) is positive. For a<1 the two conditions give

    d/(1-c)<=m<=b/(1-a),

which is nonempty exactly when x_j>=x_i. Thus a non-minimum phase is
rejected by its pair of arcs to a smaller phase. Conversely, the actual
closed value at a minimum satisfies every condition simultaneously.
This proves the assertion about the whole intersection.

For canonical P_a words, the conditions are

    m>=C_b/(2^E_b-3^K_b)       for every proper past arc,
    m<=C_f/(2^E_f-3^K_f)       for each proper future arc
                                with positive denominator.       (11)

A past arc with 2^E_b<=3^K_b rejects the phase. In an ordinary source
intersect(11) with[131,U] from(7); its actual integer minimum remains
in this interval. At that minimum the incoming padding is at most 2
and the outgoing padding is at least 3: P_0,P_1,P_2 decrease values
at least 131, while P_a for a>=3 increases all positive values.
These local restrictions alone are much weaker than (9).

## A slope-only shortcut and its exact counterexample

**False at the rational calibration scope:** requiring only that every
proper past arc contract selects a unique phase.

Take three copies of `coprime_contents_61` and swap entries0 and 1 in
the first copy. The resulting complete word has

    N=183, K=1251, E=1983, gcd(C,D)=43,
    v43(D,C,(C+D)/258)=(1,1,0).

Its literal physical cycle has 2502 distinct positive odd values,
minimum floor 159, and reduced denominator of 1975 bits. Thus it is
a primitive missing-43 rational source with full forcing one, not an
ordinary integer countercycle. The past-slope filter leaves phases
57,118,179. The full inequalities(9) leave only 57, the actual minimum;
its integer window is159..160 (rational endpoints approximately
158.3150 and 160.7845).

The explicit 183-letter word refutes only the slope-only rule. Formula (10)
proves the complete rule, including repeated words with tied minima.

## Ordinary endpoints at the selected phase

**Proved.** Every ordinary canonical anchor is odd and 50 modulo 81.
Indeed each P_a output is1/128=50 modulo 81. For the next and previous
d-letter composites(k_f,e_f,c_f),(k_b,e_b,c_b), the same source obeys

    X_i=(2^e_f-c_f)3^(-k_f) modulo 2^(e_f+1),
    X_i=(c_b+50*3^k_b)2^(-e_b) modulo 3^(k_b+4).      (12)

The first row makes the remote future endpoint odd; the second makes
the remote past endpoint50 modulo 81. Combine the coprime moduli by
CRT and intersect with the selected interval(11),(7). Empty
intersection excludes an ordinary source. All rows, endpoints and
height bounds refer to the same actual word.

[The exact replay](evidence/main.py) constructs these sections directly from the word.
The rational closed anchors are used only as a separate calibration
check of the selected phase; no q>1 assumption is used in the test.

| Source | Selected phase | Integer window | Depth-one residue in (12) | Result |
| --- | ---: | --- | ---: | --- |
| coprime61 | 57 | 131..1285 | 79160783 | Empty section |
| square-free179 | 92 | 226..44207 | 201061247 | Empty section |
| grouped61 | 5 | 131..1285 | 32236511 | Empty section |
| late-defect61 | 0 | 131..1285 | 40199135 | Empty section |
| reset179 | 11 | 236..44207 | 228459983 | Empty section |
| negative-offset179 | 10 | 236..44207 | 228459983 | Empty section |
| primitive183 | 57 | 159..160 | 79160783 | Empty section |

The run-zeros39 source already fails the real minimum windows. All
displayed rows use just one canonical block in each direction after
global phase selection. In particular the 179 test now rejects at
depth one. This proves a stronger consumer and an exact phase
selector, not a uniform arbitrary-word nonmembership supplier.

## Exact remaining gap and controls

The uniform input is still missing: show that the section at an actual
selected minimum misses its height window, with depth selected from that
same source, or supply a different admitted strict recurrent component.
The original cross-divisor nonmembership and paid same-prefix image margin
remain an alternative; neither is asserted by this consumer.

There is a circularity boundary even for the weaker endpoint sections
modulo M=2^e_f 3^k_b. At a closed rational anchor n/q these are
q m=n modulo M. If q>1 and M>max(n,q floor (U)), any integral m in
[131,U] would force q m=n by size, which is impossible for reduced n/q.
Thus growing depth eventually detects a *known* nonintegral denominator.
Using q>1 to obtain that rejection does not prove that every source is
nonintegral. The stronger ordinary endpoints do not remove this logical gap.

The exact replay checks the complementary-pair formula on 234 positive
sample words, including tied minima. These are checks of the algebraic
argument, not evidence for extrapolating a uniform source theorem. It
freshly reconstructs 3x-1 through 5 and 17, 5x+1 through 13 and 17,
offset-five through 19,23,187, offset-59 through 133,217, offset-47 through
65, negative unit cycles through -1,-5,-17, the unit cycle through 1,
and the ordinary 27 transient. Positive-forcing positive controls survive
the generic selector and their native endpoint sections through one whole
period. Negative constants or negative source values are outside the
positive affine hypotheses. The grammar-specific residue 50 modulo 81 is
never imposed on a control outside that grammar.
