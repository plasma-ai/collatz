---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape
title: Paid evaluated rows and the remaining literal line
desc: |
  Odd content supplies a nonzero evaluated row for every DIV* word
  with a limiting growth rate, including all logarithmic-depth
  choices. Two-column selection fails on an admissible family.
  A higher-derivative shortcut fails on an actual orbit prefix;
  the correct certificate uses all lower denominator jets, and
  weight-lattice saturation preserves its price and can strengthen it.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T02:58:03Z
---

# Paid evaluated rows and the remaining literal line

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/evidence/_index|evidence/]]: Exact cancellation, signed-fiber and repeated-jet controls,
with a finite logarithmic-depth parsing witness and a paid
constant-choice positive control. Infinite claims have proofs.

***

This is author-recorded work by Plasma AI toward
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|chronological
interface]] gives, for any hypothetical fixed positive integer
literal seed n, an integer

```text
I=P(2)+nQ(2)=2^u sum_(b=1)^u W_b y_b,
2^N divides I,     |I|<=n B_u(W),
B_u(W)=2^u sum_(b=1)^u |W_b|X_b.
```

The target construction is a cofinal supply with
`N-log_2 B_u(W)` tending to infinity and I nonzero. It would exclude
the realizer. A nonzero formal row, a nonzero evaluated pair and a
nonzero literal form are three different requirements.

## 1. Proof map and the link that is held

For an integer point t in a box 0<=t_b<=H_b, define

```text
A(t)=sum_b 3^(O_b)2^(u-b)S_b t_b,
B(t)=sum_b 3^(O_b)2^(u-b)t_b.
```

These are integers. If Vt=Vs, the difference W=t-s is a contact
row with evaluated pair (A(t)-A(s),B(t)-B(s)) and price at most
`2^u sum_b H_b X_b`. If the two images are coordinatewise comparable
and distinct, choose their order so that both differences are
nonnegative. Their sum with positive weights 1,n is strictly positive.
This proves the signed collision implication in the map below.

| Construction | Held conclusion | Deciding obligation |
| --- | --- | --- |
| Signed collision in an integer box | Equal contact images give integral rows; two distinct coordinatewise comparable evaluated images give I nonzero for every n>0. | Force such images with a paid weighted norm. Neither box volume nor distinct evaluated images implies comparability. |
| Common-root removal | L850 pays a nonzero evaluated pair for DIV* words with a limiting growth rate. | Escape the line P(2)+nQ(2)=0; extend evaluated-pair supply beyond a limiting growth rate. |
| Two rows and a divisor | Section 4 gives an exact certificate using the lower Taylor coefficients of both denominators. | Supply an affordable pair with a useful certificate. A higher determinant derivative alone is insufficient. |

All these implications are at author standing. The all-word height
supplier [[theory/g1_tower/L849_chronological_height_supplier/_index|L849]]
remains available without the limiting-growth hypothesis. Its rows
can still have a zero evaluated pair. Neither result proves L527.

## 2. Odd content closes evaluated-pair supply at limiting growth

Use O_b and X_b from the chronological interface. If a row of width u
has a common factor (z-2)^g, put

```text
v=u-g,    m_g=min_(0<=t<=v)(O_(t+g)-O_t),
(P*,Q*)=(P,Q)/[3^(m_g)(z-2)^g].
```

The [[theory/g1_tower/L850_limiting_growth_evaluated_rows/_proof|complete
proof]] shows that this remains an integral chronological row of
order N, with coefficient height no larger than before, and

```text
B_v(W*) <= binom(u-1,g) B_u(W)/(2^g 3^(m_g)).        (1)
```

The factor of three is justified by the coefficient divisibilities,
not by declaring a long aggregate a unit. No 2-adic precision is
lost. The root division changes a zero evaluation into a derivative
evaluation, so the new literal value must be tested afresh.

If `log_2 X_N/N -> d`, then
`alpha O_N=(1+d)N+o(N)`, alpha=log_2(3). A chronological cube at
width N/2+o(N) supplies weights of logarithmic size o(N), and
`alpha m_g>=(1+d)g-o(N)` uniformly over all possible g. Summing
the binomial bound pays every multiplicity and gives

```text
log_2 B_v(W*) <= [log_2(2^(1+d)+1/2)/2]N+o(N)
              <11N/12
```

eventually. The coefficient height is at most 2^(5N/6), and the
maximally cancelled pair is nonzero at 2. This is L850.

For all arbitrary choices in

```text
d_j=floor(log_2(j+1))+6,
g_j=floor((alpha-1)d_j)-epsilon_j,  epsilon_j in {1,2},             (2)
```

the growth rate is zero. The same rows have price at most 2^(2N/3)
eventually. Under a fixed rational literal seed a/c, they must then
satisfy `-P*(2)/Q*(2)=a/c`, with Q*(2) nonzero. The unpaid step has
been narrowed to escape from this nonzero rational line. It is not
an irrationality result for (2).

Two tempting shortcuts remain unavailable.

First, cancellation is not monotone in the actual price, even after
one available factor of three is removed. For the all-one word take
m=64, u=m+2 and

```text
R_m(z)=sum_(j=0)^(m-1)2^(m-1-j)z^j,
P=3^u(z-2)R_m,    Q=(3-z)P.
```

This has contact beyond degree u. Division by 3(z-2) gives integral
chronological polynomials of width u-1, but the ratio of new to old
weighted price is

```text
57228063671541874744297484821350 /
44637889663765768812404619057421 >1.
```

This disproves a universal algebraic monotonicity claim. The all-one
word is not a TENDING witness; it is not a counterexample to the
intended all-word selector. Formula (1), rather than free cancellation,
is what the proof uses.

Second, affordable representatives need not have o(N) common roots.
For any word (2), start with the maximally cancelled L850 row of width
v<=N/2+o(N) and put g=floor(N/100). Multiplication by
`3^g(z-2)^g` gives integral chronological weights at width v+g:
a coefficient shifted by k places needs at most g-k extra factors
of three. The accumulated positive series S_b is at most 2, since
run j contributes at most 2^(-j). The exact price
`sum_j |Q_j|2^j(1+S_(v-j))` therefore grows by at most `3*12^g`.
Indeed a term shifted by k contributes a factor
`3^g binom(g,k)2^(g-k)2^k`, and the S-ratio is at most 3;
summing over k gives the bound. Coefficient height grows by at most
9^g. Thus the padded row has price below 2^(3N/4), coefficient
height below 2^N, and exactly g common roots, for all large N.
This concerns representatives; it does not refute the existence of
a cheaper primitive choice or place the rows in a prescribed box.

## 3. A two-column selector fails within the logarithmic family

The simplest signed collision uses two equal columns of the contact
matrix V. Except for zero columns, two columns are proportional if
and only if their length-r parity factors coincide, and in that case
the columns are equal. Indeed their supports give all r parity
letters, and equality of those letters gives every accumulated odd
count in the columns. A nonzero proportionality factor must then be 1.
Under a hypothetical positive integer realizer, two different orbit
positions cannot have the same value: repetition would make the
deterministic orbit periodic, contradicting divergence. Thus the
weights 1,-1 would give a nonzero literal form if their price were
affordable. It is this height supplier that fails below.

There exist choices in (2) for which no such two-column construction
has unbounded positive margin, even though the word is DIV*/TENDING.
Here is a first-principles existence proof of the required choices.
Choose a binary sequence e_j with the property

```text
for every k>=4, the blocks of length 4k starting at indices
0<=i<2^k are pairwise distinct.                                  (3)
```

For independent fair bits, equality of two length-L blocks has
probability exactly 2^(-L), including overlapping blocks: on their
union, the equalities join positions in chains and have rank L.
At scale k the union bound for all pairs is less than
`2^(2k-1)2^(-4k)`. The sum over k>=4 is less than 1. Thus every
finite collection of these constraints has a satisfying finite word.
The finitely branching tree of satisfying prefixes has an infinite
path: successively choose a child with extensions of arbitrarily
large length. This proves existence of one fixed infinite sequence
satisfying every constraint (3). Set epsilon_j=1+e_j in (2).

Membership does not depend on (3). The homogeneous excess per run
lies in [1,3), hence the anchor height is at least 2^j and DIV* holds
at every parity position. Successive depths differ by at most one,
so the anchor scores `3d_j-2r_j` strictly decrease. At the exit of
run j the next anchor is the suffix maximum and has clearance

```text
Q_j=3d_(j+1)-2g_j >=(3-2(alpha-1))d_j+2 -> infinity.
```

At remaining one-depth h the actual present-dominated condition is
`5h>=Q_j`; no zero position is present-dominated. Thus the full
TENDING implication in [[theory/g1_tower/L601_tape_infinitude_form/_index|L601's
definition]] holds, without replacing it by an immediate-gap test
on an arbitrary word.

Now let c be the larger index of two supported columns, and let j
be the run containing c. Take k=max(5,ceil(log_2(j+3))). Each
of the next 4k+2 runs has total length at most 2(k+7), because its
index is below 2^(k+1). If two parity factors beginning at distinct
positions b,c agree for

```text
r>=2(k+7)(4k+3),                                                    (4)
```

their first following 0-to-1 transitions align. The next 4k complete
runs then have the same depths and gaps. Their first run indices
are distinct and below 2^k. Formula (2) recovers e from each depth
and gap, contradicting (3). This also covers starts inside a run:
the first following 0-to-1 transition is within 2(k+7) positions.
Equal starts inside the same run cannot have distinct offsets once
that transition is included. A zero column similarly requires
r no larger than a single zero-run.

Every nonzero integral weight on column c costs at least X_c>=2^j.
Therefore any row supported on at most two columns satisfies

```text
N-log_2 B_u(W) <= r-j
              <2(k+7)(4k+3)-j -> -infinity
```

as its last supported run tends to infinity. For bounded j there
are only finitely many possible support positions and a bounded r,
so the margin remains bounded above. This rules out a cofinal
two-column supplier on this fixed admissible word.

This is the same height-versus-repetition obstruction that motivates
the [[research/spine_potential/g1_tower_kill_l527/leads/collision_firing_boundary/_index|collision
boundary]], specialized directly to chronological columns. It does
not refute multi-column signed collisions. Reopening this angle
requires an actual multi-column relation whose contact and evaluated
gain are proved at the weighted price; a longer repetition census
does not meet that obligation.

## 4. Repeated determinant roots require denominator jets

Let two integral contact rows have

```text
Delta(z)=P_1(z)Q_2(z)-P_2(z)Q_1(z)
        =z^N(z-2)^mu S(z),   mu>=1, S(2)!=0.
```

For an integer polynomial H, write `H^[j](2)` for the coefficient
of t^j in H(2+t); these Taylor coefficients are integers. Define

```text
G_mu=gcd(Q_i^[j](2): i=1,2 and 0<=j<mu)>0,
D_mu=Delta^[mu](2)=2^N S(2),
C_mu=G_mu/gcd(G_mu,S(2)).                            (5)
```

If both rows equal a fixed rational literal seed a/c, c>0 odd, then
C_mu divides c. First set L_i=cP_i+aQ_i. Since L_i(2)=0,
the coefficient of t^mu in
`c Delta=L_1Q_2-L_2Q_1` uses only denominator Taylor coefficients
of orders 0 through mu-1, each divisible by G_mu. Thus
`G_mu | cD_mu`. This already proves the desired divisibility at
every odd prime. The literal tail removes the apparent loss of N
bits at the prime 2, as follows.

For any K>=N extend the chronological series to F_K and set
`E_i=(Q_i F_K-P_i)/z^N`. These polynomials have only odd
coefficient denominators. Literal equality gives

```text
cE_i(2)=2^(K-N)Q_i(2)(cy_K)/3^(O_K),
Delta/z^N=E_2 Q_1-E_1 Q_2.
```

Here cy_K is an integer. Choose K-N>=v_2(G_mu). In the Taylor
coefficient of order mu of the second identity, a term with a
positive-order E_i coefficient uses a denominator jet of order
less than mu, divisible by G_mu. A term with E_i(2) uses the
displayed literal-tail divisibility. Thus
`v_2(cS(2))>=v_2(G_mu)`. Combining this with the odd-prime
divisibility proves `G_mu | cS(2)` and hence (5).

This strengthens the derivative consumer even for mu=1. For positive
integer seeds, C_mu>1 is impossible; for a fixed rational seed,
unbounded certificates suffice for exclusion.

The larger quantity gcd(Q_1(2),Q_2(2)) cannot replace G_mu when
mu>1. The retained control uses the actual first 18 parity letters
of seed 27, `110111110101101110`. It constructs two integral rows
of width 14 and contact order 18, both evaluating to the literal
seed 27. Their determinant has multiplicity three at 2, while

```text
gcd(Q_1(2),Q_2(2)) /
gcd(Q_1(2),Q_2(2),Delta^[3](2)) =7.
```

The false replacement would demand that 7 divide the literal
denominator 1. The correct normalized certificate (5) equals 1. The exact
base rows and their polynomial construction are retained in the
evidence; this is a finite algebraic counterexample, not a divergent
orbit or an admissible infinite counterexample to L527.

The normalization in (5) can matter. A second pair of order 18 and
width 13 on that same finite word evaluates to the candidate 29.
Its simple determinant root has
`G_1=393216` and `S(2)=20013470403264`. The test with 2^N S(2)
returns 1, but (5) returns 2048. Hence 29 cannot be the literal
integer seed of an extension of this word, as direct parity
iteration also confirms. This is a finite strictness control,
not a universal supplier of nontrivial certificates.

The useful successor is to supply two rows with a nontrivial gcd of
all the required denominator jets, while retaining their contact and
weighted price. Formal independence, a bound on the multiplicity,
or a nonzero higher derivative does not supply that gcd.

### Saturation in the chronological weight lattice

The bounded-parallelogram argument of
[[theory/g1_tower/L771_literal_denominator_transport/_proof|L771]]
can be applied in weight coordinates. This choice of lattice matters:
integral polynomial coefficients alone do not ensure integral
chronological weights.

Fix one word, order N and width u. Suppose two integer weight vectors
W_1,W_2 give contact rows with nonzero polynomial determinant. Put

```text
Lambda=(span_Q{W_1,W_2}) intersect Z^u,
J=[Lambda:Z W_1+Z W_2].
```

There is a basis W_1*,W_2* of Lambda for which the maximum weighted
price B_u, the maximum weight infinity norm, and the maximum joint
polynomial coefficient height do not increase. Contact order N and
the common width bound are preserved simultaneously.

Indeed, if the current index exceeds one, choose a lattice point
outside the current integer span and subtract integer multiples of
its two generators. The resulting vector has the form
`t W_1+s W_2`, with |t|,|s|<=1/2. It lies in the integer contact
kernel because that kernel is defined by homogeneous rational linear
conditions. Reconstruction of P,Q is linear. Each of the three
stated norms is therefore at most the larger current norm. Replacing
a generator whose coefficient is nonzero reduces the positive integer
index by at least a factor two. Iteration terminates in a basis of
Lambda. This is an existence and norm argument, not a bound on the
computational cost of finding a lattice point.

Write the old rows as T times the new rows, with T a constant integer
matrix and |det T|=J. Then Delta=det(T) Delta*. In particular,
the contact bound N is preserved and every root multiplicity mu
of a nonzero determinant is unchanged. Suppose the lower-jet gcd
in (5) is positive. The
normalized certificates obey the stronger pair of divisibilities

```text
C_mu divides C_mu*,       C_mu* divides J C_mu.                 (5a)
```

To check this at any prime l, let g,g* be the valuations of the old
and new lower-jet gcds, t=v_l(J), and s*=v_l(S*(2)). The matrix T
acts on the denominator jets of each order. Its integral adjugate
therefore gives `g*<=g<=g*+t`, while S=det(T)S*. Thus

```text
max(g*-s*-t,0) <= v_l(C_mu) <= max(g*-s*,0)=v_l(C_mu*).
```

This proves (5a), including l=2 and l=3. The normalized literal-tail
consumer, rather than an unmodified substitution into L771's
outside-{2,3} statement, supplies the certificate used here.
An invertible constant matrix preserves whether the lower-jet
vector is zero, so positivity of its gcd is retained.

Rows of different widths must first be embedded in a common width.
Replacing a width-u_i row by z^(u-u_i) times that row multiplies
its weighted price by 2^(u-u_i); its jets and certificate must be
recomputed. No free width embedding or polynomial-factor division
is part of (5a).

The retained -19/11 cycle control makes both distinctions concrete.
At order 12 and width 10 its two weight vectors are
`(-17,3,1,14,0,0,0,0,0,0)` and `(-1,0,0,0,1,0,0,0,0,0)`.
Their coordinates three and five form a unit minor, so this basis
is saturated. Starting with eleven times the first vector and the
second has index 11. Saturation changes the normalized certificate
from 1 to 11 and does not increase the maximum weighted price.
The result divides the true literal denominator 11. On the other
hand, dividing the second polynomial row by 3 leaves integral
polynomial coefficients and contact, but its chronological weights
are not integral. These are finite interface controls, not an
admissible divergent word or a growing-certificate supplier.

Saturation preserves the evaluated line and determinant-root
multiplicity. It can improve a supplied certificate, but does not
create a second formal row, remove a determinant root, or force
unbounded certificates. Those remain the deciding supplier obligations.

## 5. A small residual gives a precise correction target

There is a useful further conditional interface at limiting growth.
Suppose two formally independent rows at the same order N have
width u=N/2+o(N), with logarithmic weight size B=o(N), before
common-root removal. Put
`h=max_(k<=N)|alpha O_k-(1+d)k|=o(N)` and lambda=1+d. Their
coefficients satisfy

```text
|Q_j|<=2^[lambda(u-j)+h+B],
|P_j|<=u 2^[lambda(u-j)+2h+B].
```

The first is the chronological coefficient formula. For the second,
each contributing product has exponent
`alpha O_(u-i)-alpha O_(j-i+1)+B`, at most
`lambda(u-j-1)+2h+B`, and there are at most u terms. Hence

```text
Delta=z^N R,    R!=0,    deg R<=2u-2-N=o(N),
||R||_infinity<=2u^3 2^[lambda(2u-N)+4h+2B]=2^[o(N)].              (6)
```

This is conditional on a short formal pair; L850 itself supplies
only one row. A nonzero R(2) already gives evaluated independence.
If R(2)=0, its multiplicity is o(N), and both its degree and
coefficient logarithm are o(N). The correction still needs payment.

For example, when both denominator values q_1,q_2 are nonzero and
the evaluated pairs are collinear, put g=gcd(q_1,q_2). The combination
`(q_2/g)(P_1,Q_1)-(q_1/g)(P_2,Q_2)` has a common root at 2,
and its price is at most
`(|q_2|B_1+|q_1|B_2)/g`. Formula (1) prices its subsequent
root removal. If its removed multiplicity is m, the determinant
with the retained first row loses m of its roots at 2. Further
steps must pay each combination and any embedding into a common
chronological width; no bound for that total is supplied here. If a nonzero
pair instead has denominator value zero, it already escapes every
finite literal seed. At d=0, the elementary bound
`|q_i|<=2^[u+o(N)]` can consume the entire original half-order
margin when g is small. Neither the small degree nor the small
height of R in (6) bounds these ratios. This is where the attempted
unrestricted correction stops; it is not a proof that a cheaper
binary correction is impossible.

The successor is concrete: for this actual chronological binary
matrix, obtain a paid correction of (6), or force a useful normalized
lower-jet certificate (5). A local construction evaluated at
2^a/3^d must prove this transfer to the integer point 2. Generic
rational-function conductor controls do not settle it.

## 6. Current gap and next discrimination

For the arbitrary logarithmic-depth class, the missing mathematical
object is now an affordable row off the nonzero line
`P(2)+nQ(2)=0`, or an affordable pair with C_mu>1 under a hypothetical
positive integer n. The word choices remain arbitrary. The positive
ordering of evaluated box images is one sufficient interface; the
jet certificate is another. Both require a supplier.

For all DIV*/TENDING words, nonlimiting growth profiles add another
obligation. The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/tending_controls|oscillating
profile control]] forbids silently replacing limsup growth by a limit.
Formula (1) gives the exact cost to test on such profiles, but L849's
margin N/400 alone does not absorb its binomial factor.

A real-place comparison of the formal tail also stops short. On
the initially counted cube row, at positive limiting growth d the
ordinary absolute bounds give tail
size on the scale `2^[u-dr+o(N)]`, with u near N/2 and r=N-u.
This exponent is positive throughout 0<d<=log_2(3)-1. For (2),
the tail series converges but the corresponding bound is
`2^[u+o(N)]`, again not below 1. Positivity of the real series
therefore does not turn a negative evaluated slope into a contradiction
by this estimate. Common-root removal does not itself supply a
stronger signed-tail bound. A sharper signed-tail or multi-column argument must
use more than the supplied absolute heights.

No full exclusion or source-theorem repair is claimed. The precise
new held link is evaluated-pair supply under limiting growth; the
post-mortems above remove free cancellation, two-column universality
and the unrestricted higher-derivative shortcut from its successors.
