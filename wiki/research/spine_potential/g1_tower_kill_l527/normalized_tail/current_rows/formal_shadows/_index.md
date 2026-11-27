---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/formal_shadows
desc: "Full-source rational shadows, direct congruences, analytic countermodels and the pointwise word-arithmetic gap."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T18:17:06Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/formal_shadows

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/formal_shadows/evidence/_index|evidence/]]: Reproducible exact shadow and root-specific direction comparisons.

***

## Scope and full source

These are author-recorded mathematical repairs and finite tests of the
source route to L527. Let a>=3 be odd, eta in {1,-1}, q0=2/a and
Y=(a-2)x_0+eta. For the full word source retain
f_m=eta*2^J_(m-1)*(2^e_m-1), J_-1=0, S_n=sum_(m<=n)f_m*q0^m.
The compatible dyadic bank is Y2=-f(q0). At degree n and contact N,

    K_(n,N)={P:deg P<=n,[Pf]_k=0 for n<k<N},
    C=[Pf]_(<=n), w=a^n(P(q0),C(q0)),
    D_n(P)=sum_l |P_l|*2^l*a^(n-l),
    M=N+J_(N-n-1).

[[theory/g1_tower/L3353_rectangular_odd_filters/_index|Rectangular source precision]]
supplies these M bits from the full word coefficients. This hypothesis
is needed below in addition to the identities for arbitrary integer sources.

Lambda is the complete odd saturation of the integer image. The
full real price is Y+S_n in the positive chart, and
|Y|+sum|f_m*q0^m| for signed controls. The statements here about
Lambda are specific to that image. They do not impose its membership
costs on the larger independently certified congruence family of
[[theory/g1_tower/L3360_direct_source_congruence/_index|L3360]].

## Bank-free image and the exact value ideal


Let R be integral of degree at most n-1, and P=(2-aq)R. Write F_k=[Rf]_k.
Then [Pf]_k=2F_k-aF_(k-1), and exactly

    [Pf]_(<=n)=(2-aq) sum_(k<n)F_k q^k + 2F_n q^n.

Consequently the image of P is (0,2^(n+1)F_n). The contact equations say
F_k=(a/2)^(k-n)F_n for n<=k<N. Conversely every integral polynomial with
P(q0)=0 is (2-aq)R with integral R, by division by the primitive linear
polynomial. This proves the bank-free row statement for any integer source.

The integral division can also be seen directly: for P(2/a)=0,
reduction of a^deg(P)*P(2/a) modulo a shows that a divides the
leading coefficient. Subtract its integral multiple of 2-aq and
repeat at lower degree.

The gcd of these integer values is the RAW second Hermite diagonal h2.
After complete odd saturation the diagonal is c2=2^v2(h2). These two stages must not be identified numerically. In rank two h2 is
nonzero. In rank-one or zero-image cases a second nonzero row is not asserted.

For a word source, its coefficient valuations give the additional divisibility
2^M | c2. This valuation assertion uses the word-source hypothesis, not just
the polynomial identity for an arbitrary sequence of integers. A nonzero
bank-free vector cannot have positive paid margin: its nonzero intercept is
divisible by 2^M, and its real absolute value is at most D_n(P) S_n in the
positive-source case. This remains true for odd-denominator lifts and their
fibre infimum.

For Lambda with Hermite rows (a2,b2),(0,c2), fix an integer test bank Y and put
g=gcd(a2Y+b2,c2). Since a2Y2+b2=0 modulo 2^M and 2^M divides c2,

    g<2^M  iff  v2(Y-Y2)<M-v2(a2).

A strictly positive guarded paid margin implies g<2^M, hence proves a
finite incompatibility of that bank. The converse is false: a small value
ideal does not provide a short lift. For example n=1, f_0=0, f_1=3 gives
Lambda=< (1,2),(0,4) >, M=2. At Y=16 the value ideal is 2Z, while the
guarded Euclidean minimum is sqrt(5) and the price is 18. There is no positive
margin. The prefix 100 produces this source data and meets the real envelope
at Y=16. A positive-margin implication cannot be read as a characterization
of all possible failure modes of the supplier.


## Slope-adjusted rational shadows


Let w=(u,v) be any integral image in Lambda. If u!=0, its chart root is
B=-v/u and its orbit seed is

    x_B=(B-eta)/(a-2),

not B itself. If h=M-v2(u)>0, then B and x_B are dyadic integers and
v2(B-Y2)>=h. Since a-2 is odd, the two seed values agree modulo 2^h.
For odd a and eta, each matching shortcut step divides their difference by
two and multiplies it by an odd unit. Thus their parity agreement length is
exactly their initial 2-adic difference valuation, unless it is infinite.
The certified bound is h, not M. If u=0 there is no rational root, and if
h<=0 this congruence alone guarantees no matching parity bit.

The loss can be essential even for the globally shortest vector. On the prefix
1^n 0 1^n, n>=2, the source modulo q^(2n) is q^n and

    K_n=Z*1+Z*q^n,
    image(c0+cn q^n)=(3^n c0+2^n cn,2^n c0),
    E_n^2=3^(2n)c0^2+4^n cn^2.

The image determinant has absolute value 2^(2n), so this is already the full
odd saturation. Its shortest vector is (2^n,0), from P=q^n, with norm 2^n.
It is unguarded. M=2n, but its chart root 0 is seed -1, which follows ones
forever; agreement with the displayed word is exactly n=M-v2(u).
This is a finite counterexample to an unadjusted M-bit shortest-vector shadow
claim, not a cofinal counterexample at one fixed real bank: the initial run
forces Y>=2^n. The exact cases n=2,4,8,16,32 were checked.

The retained critical source was tested at full normal and 8n/5 cuts. It does
not furnish a new counterexample to the corrected congruence theorem. Selected
rows are below; all coordinates, rational seeds and exit states are in
the reproducible evidence output `output/shadows.jsonl`.

| source, cut | M | v2(u), shortest full vector | certified agreement | actual agreement |
| --- | ---: | ---: | ---: | ---: |
| critical seed 11, n=80,N=128 | 160 | 0 | 160 | 160 |
| critical seed 11, n=80,N=160 | 192 | 0 | 192 | 213 |
| critical seed 11, n=200,N=400 | 516 | 4 | 512 | 602 |
| retained seed 3 support, n=181,N=289 | 353 | 13 | 340 | 400 |

At the last retained support, the shortest full vector is unguarded. The guarded
minimum has v2(u)=15, agreement 400, and the existing positive paid margin
15.353987... . Changing to eta=-1 reflects the second image coordinate and
preserves the norm and agreement. At a=5 the same support still has agreement
400 but its guarded paid margin is -77.68419... . The actual chart conversion
is x=(B-eta)/(a-2). This five-row comparison is only a formal shadow:
the displayed test bank 2^89 is not an admissible positive-integer
five-chart bank. The actual five controls below instead use seed 7,
chart Y=22=1 modulo three, and retain the original-bank root test.

Some full cuts have rank one; they were reported as such, not treated as normal
cuts. For every rank-two comparison the full source, 2-saturated kernel, image
congruence and metric were checked exactly. Floating logarithms are displays
of rational quantities, not proof of an asymptotic inequality.


## Root-specific finite direction tests


A nonzero image with uv>=0 has no positive chart root, so for the positive
offset it can be used without a prime guard. More generally one can use any
image with uY+v!=0 at the one fixed integer bank. Complete odd reconstruction
still has to pay its lift and full source price. These alternatives do not
permit discarding an admissible positive root.

At each tested full cut, reduce the complete lattice and test the first vector
and all primitive combinations i*b1+j*b2 with -3<=i,j<=3. Their exact real
fibre lifts, image equations, source prices and root conditions are checked.
This is a finite candidate search, not a proof of a cone minimum or a uniform
selection theorem. At seed-11 n=200,N=400 a negative-root candidate improves
the paid margin from 118.748987... to 120.517570... . At n=80,N=160 the
improvement is only from -6.854264... to -6.716492... .

On actual 3x+1 controls 27,97,871 at all eight displayed rank-two cuts, the
shortest full vector has exactly the original positive chart root. Its
apparently cheap direction is therefore unusable. Every tested nonzero-value
candidate obeys the integer ceiling. The a=5 seed-7 and eta=-1 seed-17 controls
also obey it. This refutes automatic root escape by the shortest direction,
but not an H1-specific cofinal choice among changing directions.


## Root support and backward-prefix payment


The root-support test uses the unique lift of (1,-Y) only at full rank-two
normal cuts. Many actual 3x+1 controls have support n+1; the exact counts are
in the reproducible evidence output `output/directions.jsonl`. Clearing denominators does not
change that support. A low real fibre norm cannot be converted to a low-degree
integral recurrence without a coefficient separation bound. The tests provide
no such bound. The zero-image fibre is not silently identified with this root.

For the least-realizer/backward-tree suggestion, take the even predecessor of
one bank. Its source is f'=eta+2f and its chart is Y'=2Y-eta. On the matching
odd cutoff the image map is (u,v)->(u,eta u+2v). The complete odd gcd is
unchanged, source price doubles in the positive chart, and precision rises
by one. Thus the positive paid margin is exactly invariant. This was checked
on the actual pair x=27,54 at cutoffs 8,16,24,32,40. It defeats a strict gain
from this predecessor operation; it does not disprove all possible monotone
observables on every backward branch.


## Repairs carried to complete deductions

[[theory/g1_tower/L3359_formal_h1_source_price/_index|Formal H1 and the whole real envelope imply subexponential source price]].
The positive convergent-integer shadow corollary has that exact scope;
bounded rational shadows need not contract. In particular
[[theory/g1_tower/L3363_full_prefix_repetition_certificates/_index|bounded negative cycles expand and give explicitly paid repetition forms]].
Eight repeats at every consecutive depth leave a negative quadratic
margin for that form, whereas exponentially many repeats pay the whole
prefix. This does not refute other certificates on the eight-repeat word.

[[theory/g1_tower/L3360_direct_source_congruence/_index|Independent parity congruence removes unnecessary old image factors and permits exact endpoint minimization]].
The retained finite certificate has over seventy bits at a formal
incompatible bank. At an actual bank the enlarged family's active
minimum still obeys its exact integer ceiling and its shortest vector
eventually pins to the bank root. No hidden primitive or integral lift
cost is left in this two-coordinate optimization.

[[theory/g1_tower/L3361_sparse_source_value_countermodels/_index|The two sparse analytic countermodels]]
show that positive coefficients, long zero strings, bounded real sum,
nonrational generating series and even two rational dyadic values do
not force mismatch. Imposing the word prefix condition at density one
still fails. The surviving constraint is its exact pure-power identity
at every ordinal, in order.

[[theory/g1_tower/L3362_formal_word_continuations/_index|The full-word continuation criterion]]
retains that constraint and every original prefix. It proves that a
uniform certificate cutoff depending only on the positive bank is
equivalent to convergence at that bank. The pointwise H1 supplier may
have word-dependent cutoffs. Signed and five controls delay mismatch
arbitrarily far at fixed admissible banks; none is an actual H1 orbit.

## Open link and next test

The exact unresolved step is to extract a short, nonzero-value direction
from one positive-integer H1 word, with complete primitive content,
source precision and the original-bank price paid. Equivalently in the
larger formal class, the word arithmetic would need to force
Y2!=Y pointwise. The mismatch-conditioned square-grid construction of
L3360 cannot prove that premise. It is not a weaker keystone.

A live source-specific construction chooses and mixes directions across
current/contact rows while paying their full primitive source costs. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/_index|ordered-block argument]]
gives complete endpoint optimization, the exact gap metric and signed update,
primitive run content, two-run completion to Gamma_e, and coupled contact/degree
evolution. Its actual deep-block counterexample rules out a universal
nonnegative ratio gain, while its paid release tests leave the H1-specific
cofinal estimate open. Restricted rank, row count and the mismatch equivalence
alone do not settle that estimate.

The original three-phase moments and the normalized affine neighbors
remain distinct families. L3050 is a lower divisor; the root-specific
p=29 defect and C_7=2059 remain the calibration boundaries. Keep
Delta(s)=9(s-7)/4096, reset M=1 and chart Y=8 at s=7. No negative
finite margin refutes L1467, and L527 remains open.
