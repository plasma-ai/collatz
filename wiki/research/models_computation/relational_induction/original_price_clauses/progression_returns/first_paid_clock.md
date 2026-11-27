---
name: research/models_computation/relational_induction/original_price_clauses/progression_returns/first_paid_clock
desc: "The window sibling identity, an exact finite first-paid census, and the distinction between endpoint classification and eventual closure."
created: 2026-10-29T13:27:12Z
updated: 2026-10-29T13:27:12Z
---

# research/models_computation/relational_induction/original_price_clauses/progression_returns/first_paid_clock

Let b=floor(log2 n), h=n-2^b, and K_n be the union of the full
trajectories of all integers 0<m<n. Call an odd n hard when
T^i(n)>=n for 1<=i<=b. The first paid source clock is the least
nonnegative i with T^i(n) in K_n. In particular it can be zero.
For example, n=11 is hard but T(7)=11.

## Exact window sibling lemma

For i<=b, the genuine pair has difference
T^i(n)-T^i(h)=2^(b-i)*3^k_i, where k_i counts the first i odd
letters. Let an incoming word P have length L, j odd letters and
data (3^j,C_P,2^L). If j<=k_i, then

    pred_P(T^i(n))=pred_P(T^i(h))+2^(L+b-i)*3^(k_i-j).

The shift is integral and divisible by 2^L. Thus either both
predecessors are integral or neither is. When integral, the predecessor
w of T^i(h) is positive and native: an integral O inverse is
(2v-1)/3>=1 at a positive integer endpoint, while an inverse step
introducing a ternary denominator cannot have that denominator removed
by subsequent inverse steps. The two starts have the same P guard.

Consequently a supplied original has the form
m=w+2^(L+b-i)*3^(k_i-j). Payment is still the exact inequality
m<n. The inequality L-i+(k_i-j)log2(3)<1 is only necessary.
When L=i and j=k_i, payment is equivalent to w<h.

If j>k_i, put Q=(2^L*T^i(h)-C_P)/3^k_i. If Q is not integral
there is no supplier. Otherwise integrality is exactly

    2^(L+b-i)=-Q modulo 3^(j-k_i).

The right side must be a unit. If it is, the exponent condition has
period 2*3^(j-k_i-1). This describes the needed ternary precision;
it does not assert a supplier exists. The affine identity also holds
for the altered maps, so it cannot alone establish complete coverage.

## Exact finite domain and search limits

The retained checker builds K_n in increasing original order for all
n<65536. Each smaller trajectory is followed to its first repeat and
checked to contain 1. For each reached value it stores incoming paths
of minimum length, minimum odd count and minimum even count. Repeating
the terminal cycle cannot improve these counts. No inverse-height or
inverse-depth cap defines this bank.

At the first paid endpoint, W0 means a window word with j<=k_i;
W1 means a window endpoint for which every word has j>k_i.
For a post-window endpoint, R means some b<=i0<i and some state y
of the complete genuine head trajectory satisfy
T^i0(n)=y modulo 2^(i-i0), with an incoming odd count at most the
source odd count from i0 to i. A means no such recharge but an
incoming word with at most one E; X means neither condition. Minimum
odd and even counts make those tests exhaustive at this endpoint.

| Class | Hard originals |
| --- | ---: |
| W0 | 557 |
| W1 | 1481 |
| R | 718 |
| A | 138 |
| X | 9 |
| Total | 2903 |

Exactly 1352 are already paid at clock zero. A search starting at
clock one and excluding the source predecessor before testing n can
miss them. A separate bounded comparison, with reverse height cap
64*max(T^i(n),n) and depth cap 3b+12, misses the following native
certificates at the exact earliest paid endpoint.

| n | Source clock | Smaller m | Incoming length | Endpoint |
| ---: | ---: | ---: | ---: | ---: |
| 1567 | 7 | 1055 | 73 | 8930 |
| 46015 | 0 | 44783 | 38 | 46015 |
| 54399 | 1 | 44671 | 34 | 81599 |
| 64287 | 7 | 45055 | 100 | 366140 |

The incoming peak for 54399 is 5501708>64*81599, and the
clock-zero incoming peak for 46015 is 3490316. The literal words
are retained as mathematical inputs in `evidence/assets/paid_clauses.json`.
Finite capped classifications do not prove absence outside their limits.

The exact X originals are 1819,3175,15519,22687,28519,29935,
41919,42855,57391. Every one has a later permitted at-most-one-E
closure. For example 1819 first pays at clock 57 via m=1775 and
the incoming word OOOOEOOOOEE, but descends at clock 61 to 1067.
For 57391, a word with one E pays at the later clock 27.

Thus X at the first paid clock is not a counterexample to eventual
closure by a grammar that allows later clocks. Indeed unrestricted
native source advancement with the one incoming word O is already
C-equivalent: under C the source reaches 2 and T(1)=2, while
universal smaller-original closure proves C by induction. Merely adding
incoming words does not supply the missing finite source-clock theorem.
In this finite domain the shortest incoming word at every first paid
endpoint expands, unless the endpoint is itself smaller. This remains
a finite result, not a universal first-clock supplier theorem.

## Full-guard affine clauses

Suppose T_F(n0)=T_G(m0) with 0<m0<n0 and affine data
(A,C,D), (a,c,d). Put

    alpha=A*d/(a*D), beta=(C*d-c*D)/(a*D),
    M=2^|F|*3^max(0,#O(G)-#O(F)).

Then on n=n0+Mz, z>=0, the head m=m0+alpha*Mz is integral,
and its increment alpha*M is divisible by 2^|G|. Both native
guards persist and the endpoints agree. If 0<alpha<1, payment
persists on the entire progression. All nine X witnesses satisfy
these hypotheses; the evidence independently checks the literal words,
slopes and guard periods.

For example n=22687+2^22*z and m=(243n+19)/256 satisfy

    F=OOOOOEOOOOOOOEOEEEEOEO,
    G=OOOOOEOEOOOOEE.

Their endpoints meet for every z>=0. Retaining only the integral
cheaper head formula loses essential guard information: at n=159,
m=151, the convergence signatures s=2*kappa-tau1 are 0 and -6.
The affine slope ratio requires difference -2 for a functional merger
identity, by
[[theory/models_computation/relational_induction/L8275_affine_identity_signature/_index|L8275's necessity criterion]].
Thus no longer native functional identity can repair that specified
coarse pair at this input. Their actual eventual co-orbiting and other
paid heads are not excluded.

The other distinct retained coarse failures are (n,m)=(11367,9104),
(81055,73032),(103,98),(239,227),(529,495), with defects
-10,-19,-8,-4,8 respectively. Their head formulas, signatures and
required differences are exact inputs in the same asset, checked from
their complete finite trajectories. No universal conclusion is drawn
for supplier forms where a bounded counterexample search found none.

## A head-clock nonincrease counterexample

Take n=3175, genuine h=1127, and the paid replacement m=2543.
The exact paths give T^26(n)=6113=T^13(m). Their finite
certificates to first 1 have lengths

    tau1(h)=88, tau1(6113)=100, tau1(m)=113.

Every positive incoming word P to 6113 reaches it before 1, since
the trajectory after 1 stays in {1,2}. Hence its start v has
tau1(v)=|P|+100>88. This excludes every incoming head with a
certificate as short as the genuine head's, not just the selected
supplier. It does not invalidate m<n or the paid terminal.

The original price can decrease on an actual recursive call regardless
of certificate length. Between such calls, source-only transitions
can keep both price and remaining head time fixed; infinite stuttering
must be excluded separately. Using the unexamined source's stopping
time as the missing rank would assume the conclusion.

For controls, the top-bit pairs (5,1),(17,1) have disjoint forward
sets in both 3x-1 and 5x+1. The number 13 is not a valid
no-smaller-head control for 5x+1: the smaller 5 reaches it in one
odd step. All checks and the exact census are rerunnable through
the [evidence entry point](evidence/_index.md).
