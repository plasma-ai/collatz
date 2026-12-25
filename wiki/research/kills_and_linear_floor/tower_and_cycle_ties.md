---
name: research/kills_and_linear_floor/tower_and_cycle_ties
title: "Counting tower entrances and testing cycles on a proper window"
desc: |
  A count of tower sums measures the least entrance. A proper window
  detects a nonintegral cycle word, and acyclicity on one sequence of
  rows is equivalent to L526. Repetitions, carries and quadratic sums
  at 9/8 still leave the prescribed integer entrance to be tested.
tags: []
sources: []
created: 2026-12-11T18:51:31Z
updated: 2026-12-24T10:51:36Z
---

# Counting tower entrances and testing cycles on a proper window

[[research/kills_and_linear_floor/_index|..]]

***

**On a tower, the mean number of masks giving the same sum measures the
size of the least integer entrance. On a cycle, one proper window can
certify that every filling of a given weight misses an integer return.
A graph made from such windows detects every possible second cycle on
one sequence of rows. A uniform exclusion of surviving integers remains open.
This page proves nothing about an orbit and moves no kill.**
[[research/kills_and_linear_floor/common_wall|The common wall gives the orbit statements]].
[[research/kills_and_linear_floor/critical_rate_tie|The critical-rate page gives the count at 9/8 and its test at the prescribed entrance]].

**Standing words.** *Proved* refers to a claim card, cited with its tier.
*Derived here* means that the author derived the argument from the
definitions with a working text at hand. *Reported* identifies an input
or a conclusion read there and says how far the derivation went. The
working texts and this page were written by models of the GPT-6 family.
A second reader of that family checked the single-ray equivalence line
by line and with an independent program. Two readers of the Claude
family went through this page line by line and recomputed its finite
figures with programs of their own; they compared the *Reported*
statements with the working texts and did not derive them again. These
research arguments have no verification tier. The finite comparisons and witnesses given below
were recomputed in exact arithmetic with programs the repository does
not hold.

## Towers

### Which depths have to be excluded

*Derived here.* In the shortcut map write `y=x+1`. An odd step
multiplies y by `3/2` and an even step sends it to `(y+1)/2`. Run i
reads `1^(a_i)0`. Its entrance `Y_i=2^(a_i)m_i` has positive odd bank
`m_i`, and

    2Y_(i+1) = 3^(a_i)m_i + 1.

No pure tower (NPT) excludes an infinite positive integer entrance with
`a_i -> infinity`. After dropping a prefix we may take all depths at
least two. Then `Y_(i+1) >= (9/8)Y_i` and the orbit tends to infinity.
With r odd steps left in the run, the present and the next entrance
give `max(3r,3a_(i+1)-2r-2) >= (9a_(i+1)-6)/5` for the maximum
future score `max_k (3v_2(x_(t+k)+1)-2k)`. Consequently the depth at
every late time attaining its own maximum tends to infinity. L527
would exclude this orbit. Its even frequency also tends to zero,
so L984 or any positive uniform linear floor would exclude it.
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 states the tower kill (open, no tier)]].
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984 excludes odd density one (open, no tier)]].

An eventually periodic list of depths at least two has no positive
integer follower. A period sends `QY' = PY+G` with `P>Q`, `G>0`,
P odd and Q a power of two. Its repeated congruences require
`(P-Q)Y+G` to be divisible by arbitrarily high powers of two. Its only
possible zero is negative. *Proved* for eventual increasing affine
depths with fixed gap, and, conditional on the finite-place Subspace
Theorem, for depths with eventual ratio at least a fixed `r>1`.
The free ramp `a_j=D+j+eps_j`, `D>=2`, independent `eps_j` in
`{0,1}`, and the single staircase `a_j=2+floor(sqrt(j))` remain open.
Two kinds of bits on the free ramp are excluded for positive integers.
[[theory/g1_tower/L15006_free_ramp_constant_windows/_index|L15006(4) (tier 0) excludes bits with infinitely many long constant windows]]:
bits constant on the integers of `[s,Rs]` for infinitely many s, for
any fixed `R>2.5698...`.
[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539(e) (tier 0) excludes bits that eventually alternate]].
The exclusion for arbitrary depths in `{2,3}` is a separate question.
Excluding all depths at least two would give both it and NPT.
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432 (tier 0) excludes the affine schedule]].
[[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755(a1) (tier 0) gives the geometric-depth exclusion with its premise]].

Two particular schedules show what remains. On the staircase, depth d
lasts `2d-3` runs. Setting `D_d=3^d-2^(d+1)` and `u_d=2^d/D_d`
makes `Y+u_d` multiply by `3^d/2^(d+1)` throughout a plateau. The
change in origin is exactly `u_(d+1)-u_d=-6^d/(D_d D_(d+1))`.
The jumps have one sign and grow in number. On the paired subfamily of
the free ramp, take depths `D+2i+b_i,D+2i+2-b_i`. The pair's total
depth is fixed. Reversing a run by `Y=(2/3)^a(2Y'-1)` shows that
flipping just `b_i` from zero to one adds
`2^(E_i+2i)/3^(E_i+1)` to the odd-denominator rational specifying
the entrance class modulo its power of two, where `E_i=2i(i+D)+D+2i`.
Adding the two complementary orientations removes that choice and with
it the information about which individual entrance is small.

*Proved, conditional on Evertse's Theorem 2.* With `theta=log2(3)`,
let h be the logarithmic entrance height and d the run depth.
For every `0<eta<1` and `zeta>0`, suitable D,B bound the sum of d in
completed runs with `d>=D` and `d>=eta h` by
`(1-1/theta+zeta)` times the odd count plus B times the initial bit
length. On the depth hypothesis of L527, the complementary completed
present-dominated runs with `D<=d<eta h` take a lower limiting share
at their exits of at least `1/theta-3/5>1/40`. An upper bound of
`t/40+B b(x_0)` on the latter depth range over **all** runs completed by
time t, up to the first repeat, would give L527 and a positive linear
floor. The quantifiers in that upper bound are uniform in the starting
integer. [[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_index|L13772 (tier 0) gives these implications and states (U)]].

### Counting all odd-time state sums

*Derived here.* Take n complete runs of depths at least two, with no
prescribed terminal depth. Let J be their total odd count, `N=J+n`, `P=3^J`, `Q=2^N` and
`Lambda=P/Q`. The word fixes one shifted entrance class modulo Q.
Reversing an even step gives `2y'-1`, and reversing an odd step gives
`2y'/3` in the dyadic integers. The first run fixes the exact valuation
of the entrance, so its least positive representative Y is less than Q.
Choose `c_t` independently in `{0,1,2}` at every odd time. There are
P masks. Let K count the distinct **integer** values of `sum c_t y_t`
on this least follower. Then

    Y / (1968 (log2 Y + 2)) <= K/Lambda <= 40(Y+4) + 1.             (1)

The critical mean multiplicity is **exactly** `P/Lambda=2^(J+n)`.
The observed mean over occupied sums is `P/K`. Their ratio, critical
divided by observed, is `K/Lambda`.

To see both sides of (1), put `mu_t=3^(o_t)/2^t` with `o_t` the number
of earlier odd steps. Set `r_N=0` and run backward with
`r_t=2r_(t+1)/3` at odd steps and `r_t=1+2r_(t+1)` at even steps.
Then `y_t+r_t=mu_t(Y+r_0)`. At successive entrances the backwards
rule divides `r_next+1/2` by the run multiplier, at least `9/8`.
Thus `r<=4` at entrances, `r<=6` at odd observations and
`Y_n<=Lambda(Y+4)`. A run's odd weights sum to
`4Y_(i+1)-2Y_i-2`. Summing and using `sum_(0<i<k) Y_i<=8Y_k` bounds
their sum through entrance k by `20Y_k`. A partial run adds
`2(y_s-Y_k)`. The head's ternary sums therefore have width at most
`40y_s` at an odd cut s, and the whole support has at most `40Y_n+1`
integer slots. This proves the upper bound.

Two different homogeneous sums `sum c_t mu_t` on a head of s steps
differ by at least `2^(-s)`. Clear `2^s` and reduce at the first
different ternary digit. An actual tie there would require
`Y<=12s 2^s` by the shadow bound. For a separated head there are
`3^(o_s)` different integer values. The binary subset sums of the
remaining odd weights have gaps at most `y_s`. Each weight is at most
twice the preceding weight, hence at most `y_s` plus the preceding sum.
Their range reaches `Y_n` because the last odd weight is
`(4Y_n-2)/3`. Greedily taking sums more than `40y_s` apart gives at
least `Y_n/(41y_s)` disjoint translates of the head. Positive deposits
give `Y_n/y_s>=Lambda/mu_s`, hence `K/Lambda>=2^s/41`. Take the largest
ell with `12(ell+1)2^ell<=Y`, or zero if there is none. It is less
than N. Cut at ell if its step is odd, and at ell minus one if its
step is even. This head is separated, and maximality gives
`2^s>=Y/[48(log2 Y+2)]`. The empty head covers small Y as well.

On each **fixed** schedule of depths at least two tending to infinite
depth, NPT asks for
`P/K=o(Q)`. Indeed the least representatives of successive prefixes
are nested and nondecreasing. Bounded ones stabilize at a positive
integer following the entire schedule, while (1) makes escape
equivalent to `K/Lambda -> infinity`. A minimum over every finite
prefix extendible to such a schedule would include arbitrarily long
constant prefixes. At 9/8 the sums of k states among d+1 consecutive
states of a follower entering at M take at most `1+kM((9/8)^d-1)`
integer values. Each count is thus bounded by the number of integers in
an interval whose length is a constant times the entrance times the
real growth.
If a cell contains `N_i` masks realizing `b_i` values on one follower,
Cauchy's inequality gives at least `sum_i N_i^2/b_i` ordered ties.
For towers, fixed-width bins on the homogeneous sums occupy
`O(Lambda)` bins by the zero-deposit version of the width bound. An
unbounded gain must distinguish sums inside those bins on the same
integer. [[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775 (tier 0) gives the 9/8 packing bound and its obstruction at linear mass]].

A growing-depth control realizes the critical scale when the deposit
can vary. Take `a_i=i+2`, `m_0=1`, and choose the least positive odd
`delta_i` making `3^(a_i)m_i+delta_i` an odd multiple of
`2^(a_(i+1)+1)`. Then `delta_i<2^(i+5)` and
`Y_n/Lambda_n=4+(1/2)sum_(i<n) delta_i/Lambda_(i+1)` stays bounded
because successive run multipliers tend to infinity. The run sum
ends in `-2delta_i` in place of `-2`, giving `K=O(Lambda)` on this
single growing word. The construction chooses each deposit from the
current bank.

Even an exact cancellation over a shorter window leaves a size bound
to prove. Start eight native runs of depth two at `Y=8^8-4` and
take the odd observations in the first four runs with signs `+,+,+,+,-,-,-,-`.
Reverse each window from just after its seventh odd observation with
terminal value zero. The reversed values cancel because they depend
only on which of the two odd positions begins the window. Yet the sum
of the eight absolute weights is 201,932,760, exceeding
`6(Y+1)(9/8)^4=330225883479/2048`. So the estimate
`sum |b_t| y_t <= 6(Y+1)(3/2)^O 2^(-E)`, for coefficients `|b_t|<=2` on
O odd observations spanning E even steps, is false, and no threshold
derived from it stands.

### Recovering the entrance at a cut

*Derived here.* Write a complete block as `QY'=PY+G`. Appending a run
of depth a sends `(P,Q,G)` to `(3^a P,2^(a+1)Q,3^a G+2^a Q)`,
starting at `(1,1,0)`. The future fixes `Y_h=-G/P mod Q` in its
dyadic modulus. If the initial Y is at most B, then
`Y_h<=(B+4)Lambda_h` by the shadow estimate on the head. Whenever the
future modulus exceeds this bound, its least representative is the only
possible middle integer. Every entrance after the first has
`2Y_i=1 mod 3`. Thus `a_i=v_3(2Y_(i+1)-1)` and
`Y_i=2^(a_i)(2Y_(i+1)-1)/3^(a_i)` recover each interior run. At the
very first run test divisibility for each permitted depth. Its bank can
have an extra factor of three.

For the 86-run free ramp at `D=2`, cut after 54 runs. The head has at
most 1,593 odd steps and the future has at least 2,320 physical steps.
With cap `2^2314`, exactly 6,657 of the `2^32` suffixes supply a middle
integer at or below the cap. The largest `v_3(2Y_h-1)` is 7. The
preceding depth must be 55 or 56. This already excludes `x<=2^1436`.

Here is how to reproduce the stronger bound **`x>2^1594`**. Split the
suffix into two lists of sixteen free bits. A first half with least
entrance r and exit z has lifts `(r+Q_A u,z+P_A u)`. A second half with
entrance s modulo `Q_B` requires `u=(s-z)/P_A mod Q_B`. Group both
lists by odd mass, sort `s/P_A mod Q_B`, and find the first point of
each cyclic interval. To impose the preceding two runs C, first restrict
`2Q_C Y_h=2G_C+P_C mod 3P_C` by the incoming ternary mark. This
replaces the first lift spacing by `3P_C Q_A` and its exit spacing by
`3P_C P_A`. For the four ordered choices

    preceding depths        (54,55)  (54,56)  (55,55)  (55,56)
    floor(log2 least Y_h)      2474     2476     2472     2477

the smallest actual middle representative, multiplied by `2^1647`,
exceeds `3^1593(2^1594+5)`. Since `Y_0=x+1`, the head bound excludes
every smaller start through that height. This calculation fixes neither
the final depth nor any of the 86 bits. It gives no cofinal estimate
for arbitrary B.

### What the unit deposit does at a change of depth

*Derived here.* Allow the signed offset `delta=+1` or `-1` and write
`U_a=2^(a+1)`, `W_a=3^a`, `D_a=W_a-U_a`. Consecutive depths a,b,c
with banks m,v,z satisfy `U_b v=W_a m+delta`, `U_c z=W_b v+delta`.
The two differences

    H = D_b v + delta = U_c z - U_b v = W_b v - W_a m

give coprime divisors `U_min(b,c)` and `W_min(a,b)`. Call their
product M and the integer quotient `q=H/M`. On the native tower q is
positive. There, multiplying through by `U_b` gives
`U_b H=D_b W_a m+W_b` (in general the last term is `delta W_b`). Since `U_b W_a m>=U_b(U_b-1)>W_b` for
`b>=2`, one gets `U_b U_min(b,c)<max(W_a,W_b)m`. The stationary
reflected tower of twos with all banks one gives `H=0`. At middle
depth at least three positivity alone holds for either sign.

There is also a distinction at arbitrarily large depths. On an
equal-depth stretch `U_b H_(i+1)=W_b H_i`. If j is its last entrance
and c is the first new depth, subtraction of two odd multiples gives

    v_2(H_i) = (j-i)(b+1) + 1 + min(b,c).

This divisibility stops **at the first change**. Across a unit change
`b -> c` the identity
`U_c D_b H_(i+1)-W_b D_c H_i=delta(U_c W_b-U_b W_c)` gives coprime
adjacent quotients after division by `U_min(b,c) W_min(b,c)`. At the
first b of an odd plateau `b>=3` entered from `f!=b`, suppose f has
an incoming hop, there are r equal hops, and the exit is to `c=b+-1`.
Put `alpha=(b+1)r+1+min(b,c)` and `nu=min(f,b)`. Both incoming banks
are units at three, so `v_3(H)=nu`. The unit `H/(2^alpha 3^nu)`
modulo `D_b` has square class `delta` on an up-change and `2delta` on
a down-change. Indeed `3` is the square of
`2^((b+1)/2)/3^((b-1)/2)` there, and `H=delta mod D_b`. Also
`D_b=3 mod 4`, so a prime factor congruent to three modulo four
distinguishes the two signs. This detects the literal deposit even
after its dyadic and ternary factors have been removed.

The sum of the undivided differences telescopes. The product of k
interior quotients has degree k in one entrance bank as it ranges over
the lifts of a fixed word. Nor must a change increase the *least*
entrance bank. In fact there are nondecreasing schedules tending to
infinite depth for which every up-change costs zero. Here cost means
the increment of the least positive initial bank on appending that hop
to the prefix. The increases occur on the constant-depth stretches.

To see this last assertion, use bank coordinates `Qv=Pm+G` for a past
ending `f,h` with an incoming hop to f and `f!=h`. Put `P=3^J`,
`U=U_h`, `W=W_h`, `D=W-U`, `C=Q+DG`, `g=3^min(f,h)` and `N=DP/g`.
The incoming valuation gives `gcd(C,DP)=g`. After r more h-hops the
least bank, for large r, and the last bank z satisfy

    m = (2Q U^r gk-C)/(DP),        Dz+1 = 2W^r gk,
    U^r k = (C/g)/(2Q) mod N,      1 <= k < N.

These follow by transporting `Dv+1` across the plateau. The least
representative k gives positive m below the spacing `2QU^r`. A
prescribed next up-change requires an odd class `z=s mod 2^e`, or
`W^r gk=T mod 2^(e-1)` for `T=(Ds+1)/2`, where `v_2(T)=h`.
Take `r=L i`, `L=2 ord_D(U)` (order one at `D=1`), and put
`tau=v_3(U^L-1)`, `zeta=v_2(W^L-1)`. Successive cubing, respectively
squaring, raises these valuations by one. Thus k runs through
`3^(J-min(f,h)-tau)` representatives of one class modulo `D 3^tau`.
Its dyadic condition fixes k modulo `2^min(e-1,h+zeta)` and then
fixes i modulo a power of two. The first condition on i has period
a power of three. The Chinese remainder theorem gives arbitrarily
large usable r when the displayed number of representatives is at
least `2^(h+zeta)`. Start with five threes and then a four. The least
bank 95,325 through the threes already takes that change. At four,
`J=15`, `g=27`, `L=42`, `tau=2` and `zeta=5` give `3^10>2^9`.
Each chosen plateau can make J large enough for the next up-change.
Its own least entrance can grow without bound by the formula for m.
Thus charging only depth changes can give a bounded total along a
sequence of escaping least entrances.

## Cycles

### A proper window that certifies nonintegrality

*Derived here.* Read a binary word w in chronological order, with 1 for
an odd step. Set `N=|w|`, `K=|w|_1>0`, `D=2^N-3^K` and

    S(w) = sum_(i with w_i=1) 2^i 3^(number of ones after i).

The rational periodic start is `S(w)/D`. Rotation sends the numerator
to `2S_(i+1)=3^(w_i) S_i+w_i D`, so it follows the indicated parity
and the reduced denominator `q=D/gcd(D,S)` is common to the lap when
`D>0`. At positive odd offset d the start becomes `dS/D`, integral
exactly when `q divides d`. Multiplication over the odd states u of
a native integer lap gives `2^N=product_u (3+1/u)`. A second cycle
must have `3^K<2^N<4^K`. [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 asks whether 1 and 2 are the only positive periodic points (open, no tier)]].

On every row in this strict strip with `N>=200` put `h=floor(11N/20)`
and `b=floor(N/100)`. At each rotation leave the first h bits U unread
and read V. Set `k=|V|_1`, `j=K-k`. A cut is eligible if
`b<=j<=h-b`. Form the least nonnegative residue and its allowed interval

    R = -2^h S(V) / 3^k mod D,
    l = 3^j-2^j,                  u = 2^(h-j) (3^j-2^j).

**The word has `q>1` exactly when some eligible cut has `R` outside
`[l,u]`.** The cut certifies all fillings of the missing weight,
at least `2^b` of them by independently exchanging b pairs of unlike
bits. Indeed `S(UV)=3^k S(U)+2^h S(V)`. Moving a one past a zero to
the right increases its contribution, giving the two extrema l,u.
An integral lap supplies `S(U)` at every cut.

Both directions use `D>5·3^h`; the direct one needs only `D>u`, so
that R equals `S(U)`. For `200<=N<2048` it suffices
to check integer powers at the largest admissible K for each N. Above
that range Rhin's lower bound for `N ln 2-K ln 3` gives
`D>=2^N/(2N^14)`. Use `3^5<2^8` and `2^(3N/25)>10N^14`, the latter
by `3·2^s/25>4+14(s+1)` on dyadic intervals starting at `s=11`.
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin (1987), Proposition, display (7), supplies the linear-form bound]].
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) records the effective measure]].

If every eligible interval is occupied, put `t_i=R_i-S(U_i)` there.
Rotation gives `2t_(i+1)=3^(w_(i+h))t_i mod D`, and `|t_i|<3^h`
makes this equality over the integers at adjacent eligible cuts. Each
h-window contains more than b ones. Two ineligible starts at circular
distance v have union of size `h+min(v,N-h)` with fewer than `2b`
zeros. Hence their separation is at most `C=K-h+2b`, since
`K<12N/19` gives `C<N-h` and `C<N/3`. Lifting those starts relative
to one of them into `[-C,C]` puts them all on an arc of length C.
The opposite arc has at least `N-C-2>8h/5` consecutive eligible
edges. If every start is eligible one can use the whole lap. Dividing
along this arc forces a power of two larger than `3^h` to divide its
initial error, hence that error is zero and `D` divides `S`.
Universally finding an empty cut here would give L526. A putative
short second cycle could be repeated until the window theorem applies.
For example, all 200 cuts of `(11100)^40` are empty at the native
offset. At offset five all are occupied by the actual phases of the
integer lap through 19, using five times the carry and the endpoints.

### How many necklaces compete for the determinant

*Derived here.* The number of primitive necklaces on the row is

    P(N,K) = (1/N) sum_(d divides gcd(N,K)) mu(d) binom(N/d,K/d),

by removing powers and dividing by the length of a primitive orbit of
rotations. All rotations carry one residue multiplied by units modulo
D. With one representative per necklace the mean occupancy over all
residues is `P/D`. Write `alpha=K/N`, `rho=log_3(2)` and `H_2` for
binary entropy. The binomial type bounds put `log2 binom(N,K)` within
`log2(N+1)` of `N H_2(alpha)`. At most `N 2^(N/2)` words are powers,
and `H_2(alpha)>1/2` throughout the strict strip. The determinant
estimate above therefore gives

    log2(P/D) = N(H_2(alpha)-1) + O(log N).

At the critical slope `alpha -> rho` this is a deficit of about
0.050 bits per step. For example `0.94995<H_2(rho)<0.94996` by
bounding logarithms with the geometric remainder in the series for
`2 atanh((x-1)/(x+1))`. At `(485,306)` the primitive count has 448 bits,
the determinant 476 bits and `floor(D/P)=267348736`. A deficit in
average occupancy allows a single necklace at the specified zero.

### A single ray equivalent to L526

*Derived here.* For **each integer `t>=1`**, use

    N=5t+2,    K=3t+1,    D=2^N-3^K,    L=ceil(K log2 3),    g=N-L.

Take all binary vertices of length `L-1`. Each chronological L-bit
word V gives an edge from its prefix to its suffix if, with `k=|V|_1`
and `j=K-k`, **both** `0<=j<=g` and the following test hold. Some
integer s in `[3^j-2^j, 2^(g-j)(3^j-2^j)]` must satisfy
`3^k s+2^g S(V)=0 mod D`. Include every feasible weight, even zero.
Then the following three assertions are equivalent.

1. The only positive periodic points of the native shortcut map are
   1 and 2.
2. The graph is acyclic for unboundedly many t.
3. The graph is acyclic for every t.

A circuit may have **any period and weight**. The residue test only
uses the whole interval, which can contain integers outside the set of
carries of g-bit fillings. Write y,x for the entrance and exit of V.
A surviving edge gives positive integers by

    D x = 3^k s+2^g S(V),     2^L x = 3^k y+S(V),     2^g y = 3^j x+s.

The first division is exact by the test. Reducing it modulo `3^k`
makes the second exact, and the second forces every successive parity
in V. At a shared vertex W, an incoming edge eW induces carry
`3^e s+2^g e`, and an outgoing Wf induces `2s'+f 3^j'`, where
`j'` is the outgoing gap weight. Both are in the same residue class
and in the hull at gap `g+1`, by adjoining a bit at either end.
Here `3^(3t+1)>2^(4t+2)` gives `g<t`, and that hull has width less
than `3^(g+1)<=3^t<D` since `D=2^N[1-(3/4)(27/32)^t]>2^(N-2)`.
Thus both edges assign the same integer states to W. The low bit of
the common carry even determines f. A circuit consequently follows an
actual integer cycle. The alternating trivial orbit would need
`K<=L/2+g` on averaging over its phases, contrary to `g<t=2K-N`.

Conversely, fix a nontrivial native cycle of period p and odd count q.
Its odd minimum is at least seven since 1, 3 and 5 reach the trivial
cycle. The product and `(22/7)^3<32` give
`beta=3/5<alpha=q/p<rho`. At every phase `k=alpha L+O(p)`. Writing
`theta=log2 3`, we have
`j/g -> (beta-beta theta alpha)/(1-beta theta)` strictly between zero
and beta. Therefore `j -> infinity` and `3^j/2^g -> 0`. Its actual
integer `s=2^g y-3^j x` satisfies the congruence. Divided by `2^g`,
s tends to y at each phase, the lower endpoint tends to zero, and the
upper endpoint `(3/2)^j-1` tends to infinity. Every phase survives on
every sufficiently late row. This includes cycles whose primitive
totals have a common factor. For every reserve `r(K)=o(K)`, the
inequality `j>=r(K)` eventually holds at every phase. Counting only
circuits of the defining row's density `K/N<3/5` would discard the
very cycle being sought.

**The finite range and the classical product bound.** *Derived here.*
Every start `1<x<=H=35497481` descends below itself. For each residue
r modulo `2^12` compute `T^12(r)` and its twelve-step odd count k.
The identity `T^12(2^12 a+r)=3^k a+T^12(r)` then verifies descent for
all 17,748,740 odd starts from 3 through H by integer iteration. Even
starts descend in one step. A second cycle thus has minimum above H.
With `A=3+1/H`, its actual states on any retained edge obey

    3^j x/(2^g y) <= A^K/2^N = (A/4)(A^3/32)^t.

For `t>=9` this is less than `1/4` using `A<301/100` and `A^3<28`.
The upper endpoint would require `(3/2)^j-1>3H/4`, hence `j>=43`.
For `1<=t<9` the ratio is below `2/3` and `g<t`, already impossible
since `(3/2)^7-1<H/3`. Averaging the first bound gives
`Lq/p<=K-43` on a circuit, whereas the product gives `p/q<log2 A`.
For `K<=129H=4579175049`, `K ln(A/3)<43<43 ln A`, contradicting
these two inequalities at the specified L. This proves acyclicity
through that range of **auxiliary K**.

The same base constrains the actual cycle totals by
`log2 3<p/q<log2 A`. The determinant-one neighbors in

    1054/665 < log2 3 < 22619/14271 < log2 A < 21565/13606

have their mediant inside the interval, as integer powers verify.
Every intervening vector is a positive integer combination of the
two neighbors. The product bound from this base is therefore **14,271
odd terms and 22,619 steps**. Nothing identifies those lengths with
the auxiliary K. For example a hypothetical cycle with totals
`(24727,15601)` would have mean reserve
`K-L·15601/24727 < 5` throughout the certified range. It could miss
every row there and still be detected eventually.

For offset d multiply the two hull endpoints and the term `2^g S(V)`
in the test by d. At `+5` the actual cycles through 19 and 23, and at
`+25` their multiples through 95 and 115, first pass at **`t=31`**
and persist. Each has five phases and three odd steps. Checking the
five actual carries `2^g y-3^j x` gives a failure at each earlier t
and acceptance at all phases at 31. The gaps at 30 and 31 are seven
and eight. The vertex width is zero at t=1 and is less than
`25·3^t<2^(5t)<D` for t at least two, so the same uniqueness argument
applies to these controls. At fixed gap, advancing t adds one whole lap
to the read word and preserves the test. Enlarging the gap preserves an actual
passing edge by adjoining its end bit to the hull, and `g(t)` is
nondecreasing. These are integer circuits at the altered offsets.

### Why strict inequalities can pass at the wrong integer

*Derived here.* In odd-to-odd notation let a be a halving count and
set `G_a(n)=floor(3n/2^a)+1` and `H_a(v)=floor((2^a v-1)/3)`.
On a native integer cycle based at its minimum m, every split into
successive pieces P,Q passes `G_P(n)>H_Q(n)` for every integer
`0<=n<m`. Indeed `G_a(u-z)=v-floor(3z/2^a)` at a genuine edge
`2^a v=3u+1`. The returning gap is at most `(3^K/2^N)(m-n)<m-n`.
The backward floor is the right adjoint of the forward step on
integers. At an odd offset `d>=3` the integers `b_i=(u_i+1)/2`
satisfy `2^a b_(i+1)-3b_i=(d+2^a-3)/2>=1` and reverse the bound at
`n=(m+1)/2`. At 19 with gaps `1,1,3` the comparison reads `25>26`.

On a positive rational lap of slope `lambda<1` with minimum
`m-1<mu<m`, the rounded full return dominates
`lambda n+(1-lambda)mu>n` for every integer n below m. Thus all the
strict split tests pass at m even though the return is nonintegral.

For an explicit false candidate take m=31. Let P be its first 55
actual bits. Construct V by taking 1,149 shortcut steps backward from
31 and reading them chronologically. At each backward odd state v
choose the least `2<=a<=5` for which `(2^a v-1)/3` is an integer
prime to three. Reverse the individual steps of `1 0^(a-1)`, stopping
at the specified length. The word

    P 1^1015 (110)^12 (10)^135 V

has totals `(2525,1593)`. Iterating its numerator over D gives the
unique minimum strictly between 30.503 and 30.504 at the displayed
start. The 68 cuts from -12 through 55 are eligible and occupied at
the positions of the actual integer path through 31. All 31 probes
below 31 pass at every one of the 1,594 odd-edge splits. After 55
steps the candidate is 46 and the next prescribed bit is one.

*Reported* for the general placement of the occupied windows. For each odd
`m>1` prime to three and each finite native forward prefix from m
staying at least m, primitive rational minima can approach m from
below with a linear number of consecutive eligible cuts occupied by
one genuine integer path through m. There are also pairs of words with
minima straddling m and a common linear stretch of such cuts. The
backward construction chooses raising predecessors `(2^a v-1)/3`
prime to three, so the chosen suffix really is integral. Long strings
of ones and of `10` set the slope, and interchanging `110` and `101`
changes the intercept at the same slope. The floor argument and these
local moves were derived here. The simultaneous choice of lengths,
true minima and two-sided cut bounds was read in the working proofs.
The stronger two-sided assertion was supplied by one of them.

### Noncoprime totals and cancellation before taking absolute values

*Derived here.* Let `g=gcd(N,K)>1`, `n=N/g`, `k=K/g`,
`U=2^n`, `V=3^k`, `F=U-V>0` and `H=D/F`. Some length-n window
P has weight k because its cyclic weights average k and change by at
most one. Write the word as PA. At every such cut,

    Delta = S(A)-S(P^(g-1)),       S(PA) = H S(P)+U Delta,
    Delta/H = x_i-x_(i+n),         H/gcd(H,Delta) = q/gcd(q,F).

Concatenation and `Ux_(i+n)=Vx_i+S(P)` prove the identities. For a
primitive word `Delta!=0` since equal carries at the same length and
weight give the same dyadic entrance class and hence the same bits.
The unit `U/V` has exact order g modulo H and D, since
`0<U^i-V^i<H` for `0<i<g`. In particular if H divides the carry, the
word closes at offset F. For fixed n,k such primitive cycles form a
finite test. Their minimum is at most `F/(2^(n/k)-3)` by the product,
and sorting their distinct odd phases gives
`(U/V)^g<=binom(gk+F,F)`, an exponential bounded by a polynomial.

At slope `7/4`, `F=47` leaves the 65 odd starts through 129. Each
reaches a repeat. The sole primitive lap on this slope with `g>1`
and H dividing its carry has `g=4` and native minimum `25/47`.
At `(49,28)` the determinant is `47·113^2·617·1458521`. Some
denominators omit 113, for example the 49-step lap through `383/617`,
checked by following 383 at offset 617. The cut still owes a missing
prime power for **every** candidate to native integrality. The
mantissa correction intervals supply an independent restriction.
*Proved.* For an integer lap with at least two odd states, all above
one, the number
of ordered strict containments is at least `g-1` and is congruent to
`g-1` modulo two.
[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774 (tier 0) gives the rank and nesting conditions with their exact hypotheses]].

*Reported* for the lower bound on grouped signed Fourier sums. At
length j keep the words whose positive rational periodic states lie
between 3 and `max(3,floor(log2(j+2)))`. In the signed character sum
which weights integral roots by the character `(0,-1,1)` modulo three,
group by the bits on a circular interval, average over all intervals
of lengths `ceil(j/3)` through `floor(j/2)`, and group consecutive
frequencies in bands of width at most `2^(j/100)`. Summing absolute
real parts after those groupings, normalized by `2^j`, costs at least
a constant times `2^(j/200)/j` for all large multiples of 40. The
obstructing family uses the blocks `11100` and `11010` with maps
`(27x+19)/32` and `(27x+23)/32`. Both preserve `[19/5,23/5]` at
block entrances, and all their intermediate states lie in `[3,18]`.
These controls and the exponential budget were checked here. The
Fourier localization that separates their contributions before the
absolute value was read in one working proof. Cancellation in the
full signed sum over words, frequencies and lengths remains possible.

*Derived here* for one whole weight row. To specify the character sum,
let `Q=2^j`, `e(z)=exp(2 pi i z)`, and for a reduced root `u/s` put
`X=(Q^(-1)u mod 3s)/(3s)`. The frequency at index ell is
`c e(3 ell X)`, where `c=(tau/3)(e(X)-e(2X))` and
`tau=sum_(a mod 3) chi(a)e(-Q^(-1)a/3)`. At `j=5t,K=3t` every
frequency has order dividing `D=32^t-27^t`. Average the first D
indices in each class modulo five before taking absolute real parts.
Geometric summation retains exactly the orders dividing five. Scaling
by five makes these integer laps of `3x+5` with minimum at most
`5/(2^(5/3)-3)<29`. Following the odd starts through 27 leaves just
the two laps through 19 and 23 after imposing the height interval and
dividing by five. Both laps lie in the height interval once
`floor(log2(j+2))>=16`. On their ten numerators the five-class mean of the
absolute real parts, in thousandths, lies respectively between a and
`a+1` for `a=1822,967,2365,765` at `j=5,10,15,0 mod 20`. These
bounds use only cosines of integer multiples of `2 pi/15` in the
displayed character formula. Since `D/Q -> 1`, this row alone gives
at least `5919/20000>1/7` in the limiting time average of that
absolute cost.
Moving the absolute value past the sum over different weights would
require cancellation between them.

## Routes that stop on the two-block problem at 9/8

Write `lambda=9/8` and `r=8/9`. A binary follower of length L starts
at an integer `M=M_0>=2` and obeys `8M_(i+1)=9M_i-e_i` with the
actual digits `e_i=M_i mod 8` in `{0,1}` for L steps. W0 asks whether
the least such entrance `E(L)` tends to infinity. In `x=2M-7` the two
digits read the shortcut triples 101 and 110 respectively. The ordinary
orbit `O_0=8` of `f(x)=x+floor(x/8)`, using all eight digits, supplies
the reference sums below.
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773 (tier 0) gives the coordinate change and a sufficient block-collision condition]].
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 states the infinite two-block exclusion (open, no tier)]].

### Which arcs force a repetition

*Derived here.* Assume the signed nearest-integer errors `y_i` of
`alpha lambda^i` lie on a tail in `[-a,b]`, with `0<=a,b<=1/9` and
`alpha!=0`. Write `H_i=alpha lambda^i-y_i`. The integer
`9y_i-8y_(i+1)` is zero or a unit. A nonzero correction switches
sign, and zero preserves sign. An error of zero propagates and would
make `8^n` divide `H_i` for every n. Setting `e_i=1` for positive
error and zero for negative error gives the binary recurrence for
`M_i=8H_i+e_i`. Its bounded shadow is

    D(w) = (1-r) sum_(j>=0) w_j r^j,        y_i = (e_i-D(w_(i:)))/8.

Thus all zero-starting suffixes must have `D<=A=8a` and all
one-starting suffixes `D>=B=1-8b`. An equal length-n window at
`i<j` implies `8^n divides M_j-M_i`. For complementary windows the
divisible integer is `M_j+M_i-1`. On an expanding integer orbit the
nonzero difference or sum is `O_alpha(lambda^j)` after a fixed
initial segment. Thus repeats with `j<=10n` at arbitrarily large n
suffice, since `9^10<8^11`. Eventual periodicity gives such repeats
as well. [[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|L13776 (tier 0) gives quantitative descent under prescribed copied stretches]].

Start with tiles `(U,V)=(0,1)` and allow the three replacements

    L: (U,VU),        M: (UV,VU),        R: (UV,V).

At each finite node put `x=D(U^infty)`, `d=D(V^infty)-x`,
`mu=r^|U|` and `nu=r^|V|`. In coordinates `(D-x)/d` prepending U
multiplies by mu and prepending V acts by `z -> 1-nu+nu z`. The two
endpoint pairs and the region they specify are

    (A_-,B_-) = (x+d mu(1-nu), x+d(1-nu)),
    (A_+,B_+) = (x+d mu,       x+d(1-nu+mu nu)),
    R_arc = closure of the union of [0,A_s/8] x [0,(1-B_s)/8]
            over all finite nodes and both signs s.

*Reported* for the identification of this closed region with the reach
of forced repetitions, including its boundary. The working proofs use
the lexicographic classification of Komornik, Steiner and Zou (2024),
Theorem 2.5 and Lemmas 3.5–3.6. Finite-node survivors are eventually
periodic. On the remaining zero-entropy boundary, even aperiodic tapes
have equal windows with `j<=10n` for unbounded n. Outside the closure,
two distinct equal-length tiles can be chosen freely. A random choice
then permits a tape avoiding both equal and complementary early windows
with `j<=n^2` for all large n. For tiles of fixed length h, one
comparison costs at most `2^(-n/h+O(1))` by exposing successive whole
tiles at the later start, even for overlapping windows. The sum over
the polynomially many pairs converges. Realizing such a symbolic tape
by an ordinary integer is a further condition. The cutoff dictionary,
tile evaluations and free-tile obstruction were derived here. The
classification was used as a published input in two working arguments.
The bound on the initial segments discarded at successive substitutions,
needed for the factor ten on every boundary tape, was supplied by one.
[Komornik, Steiner and Zou, Theorem 2.5 and Lemmas 3.5–3.6](https://arxiv.org/html/2209.02373v4).

*Derived here.* The node gap `B_s-A_s=d(1-mu)(1-nu)` stays fixed under L,R and is
multiplied by `1-mu nu` under M. The width is `(1-(B_s-A_s))/8`.
The ith middle substitution produces a tile of length at least `2^i`.
Thus the largest finite width through depth k occurs at the all-middle
node and equals

    W_k = (9-product_(j=0)^k (1-r^(2^j)))/72.

The limiting widest placement is unique and symmetric, with
`a=b=(9-product_(j>=0)(1-r^(2^j)))/144<1/9`. Any finite departure
from the all-middle directive enlarges a factor in the limiting gap,
and the two all-middle corners converge to the same point by
complementation. Every placement of width less than `10/81` forces a
repetition directly. After both letters have occurred the shadow
lies in `[1-9b,9a]`, of length less than `1-r`. The images of the
allowed zero and one pieces there are disjoint. At most one of the
disjoint cylinder images of a given order can split at the next
step, giving at most `n+1` words of length n on this tail. Width
exactly `10/81` is covered only by the reported closed-region
statement.

### What a finite block certificate proves

*Derived here.* For either finite corner, the comparison tapes are
`UVU^infty,VU^infty` or `UV^infty,VUV^infty`, with repetition on the
last tile only. Their suffix shadows can be checked by finite geometric
sums. When `A<B`, first disagreement between confined tapes orders
their shadows by at least `r^i(B-A)` at position i. Thus every
zero-starting suffix must stay lexicographically below or equal to
the zero reference and every one-starting suffix above or equal to
the one reference. Start a comparison at each position, drop it on a
strict permitted inequality, and reject a forbidden inequality. A
state consists of the positions still tied to a reference, advanced
cyclically on its periodic tail. If each recurrent component has
just one internal outgoing label per vertex, an infinite path becomes
periodic. Divisibility on its repeated windows excludes an expanding
integer.

At the minus corner after ten middle substitutions the finite graph
has 6,145 reachable states and 14 cyclic components, all simple
cycles. Up to rotation their labels give 12 distinct periodic orbits.
Their 2,048 phases are distinguished by 513 digits. Extending the
occurring factors one bit at a time gives 56 minimal missing blocks
whose proper prefix and suffix both occur. These disappear after a
transient. From each periodic orbit also forbid one 513-digit marker
(the prefix of its least rotation repeated). Such a marker would force
that period indefinitely after the transient. The graph avoiding all
68 blocks is acyclic and its longest word has 1,535 digits, by
deleting vertices in order of zero indegree. This last length starts
after the transient exclusions take effect. The widths `W_k` have
a supremum beyond every finite certificate.

### Reflection and the negative base

*Derived here.* For digits in `[0,R]` keep `M_i` at even times and
replace it by `R-M_i` at odd times to obtain `N_i`. Then
`8N_(i+1)=-9N_i+8R+b_i`, with `b_i=e_i` at even times and
`b_i=R-e_i` at odd times. Alternation cancels the negative sign in
the centered digit series term by term. The identity holds also at
`R=7` on the orbit of 8.

*Reported* input: for every nonzero real xi, the fractional parts of
`xi(-9/8)^n` have upper limit minus lower limit at least
`(1+r-r^2)/9=89/729`. This page does not derive that bound.
[Lu and Zheng (2026), Theorem 1.1, states the bound for powers of negative rationals](https://arxiv.org/abs/2603.16794).

*Derived here.* Even if aligned pairs are restricted to `01,10`, this
negative-base bound gives exactly the square-base bound. Write `d_i=e_(2i)` and
`U_i=M_(2i)`. Then `64U_(i+1)=81U_i-(8+d_i)`, and its bounded
shadow is `Y_i=8/17+G_i/81` with `G_i=sum_(j>=0) d_(i+j)r^(2j)`.
Reflection on this rung doubles each steering digit. The even and odd
negative series for the doubled word are `(1-r)G_i` and
`d_i-r(1-r)G_(i+1)`. Across a zero the next G increases, across a
one it decreases. On an aperiodic tape the upper and lower limiting
values are therefore approached after zeros and ones respectively.
Taking the two odd extrema, and dividing the series by nine, gives
the limiting widths

    w_negative = 1/9 + (8/9) w_square,       w_square = osc(G)/81.

The phases fit inside an arc of length less than one half, so these
are also their shortest circular covering widths. On an aperiodic
binary tape `osc(G)>=1`. At every length some recurrent word has two
different preceding letters, or the finite recurrent factor graph
consists of cycles. The two resulting series differ in their first
digit and have an arbitrarily long common continuation. Thus the
lower bound `89/729` at the negative base supplies precisely `1/81`
at the square. The admissible interval for Y has width `1/17`.
Simply reflecting a positive arc into its union with its negative
requires radius at most `89/1458` about zero or one half for that
union to fit the negative bound. This also falls inside the positive
bound about zero given above.

### A quadratic observation at the same entrance

*Derived here.* Put `Q(x)=x(x-1)`, `Y=9x-8x'` and `k=x'-x`. Substitute
`x=8k+Y` and `x'=9k+Y` to obtain the polynomial identity

    81 Q(x) - 64 Q(x') - 72 (2Y-1)(x'-x) = 17 Y(Y-1).

For a binary digit the right side vanishes. At the octal step
`10 -> 11` it equals 34, with 250 and 216 on the two sides of the
putative binary equality. On an infinite binary follower the
telescope of the signed increments is `Q(M)-r^(2n)Q(M_n)`.
In the real numbers `r^n M_n -> xi=M-(1/9)sum_i e_i r^i`. In the
2-adic integers `r^n M_n -> 0`. The discrepancy between the two
evaluations is exactly `xi^2`. The linear telescope already has
discrepancy xi.

Here is the scope of the resulting height bound. A least follower is
primitive in the sense `M mod 9` is outside `{0,1}`. Otherwise its
smaller legal predecessor follows an extra digit. On each of the
sites `0<=j<=d` read an h-digit window and let `R_j mod B` be its
entrance residue, `B=8^h`. On the binary path `M_(j+1)=e_j mod 9`.
If `3` does not divide `c_0` and `sum c_j Q(R_j)=0 mod B`, then
`M^2 A_2>B` for `A_2=sum |c_j| lambda^(2j)`. The sum on actual
states is nonzero modulo nine and divisible by B.

For each site on the support choose, independently, the least
`S_j>=2` in its class modulo B, primitive at zero and congruent to
`e_(j-1) mod 9` at later sites. Let `b=max_j S_j/lambda^j` there.
Since `S_j<=M_j<=M lambda^j`, the linear coordinates give `M>=b`.
The independent representatives have the same nonvanishing mark, so

    B <= |sum c_j Q(S_j)| < b^2 A_2.

Thus a single coordinate on the same support already exceeds the
height threshold of every such quadratic row. The comparison imposes
no cap on linear coefficients and makes no assertion about other
nonlinear tests. The compact certificate has its own domain of
applicability. [[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_index|L13777 (tier 0) relates its optimum to the least exterior rational follower]].

Quadratic sums can distinguish rows tied in their sums of states.
On the binary segment `57,64,72,81` the signed row `(5,-6,-2,3)`
has state sum zero and quadratic sum 984. On the octal orbit from
8 one already has `8+11=9+10` with quadratic difference four.
The separation also holds at exponential sample sizes. Take n sites
in blocks of `b=10000`, with `b dividing n`. Independently choose a
row of mass 300 per block, each entry from zero to eight. Write
`S=[z^300](1+z+...+z^8)^b`, `eta=log2(S)/b`, `h=log2(lambda)`.
The integer coefficient, by inclusion and exclusion, satisfies
`lambda^b<S<lambda^(2b)`.

*Reported* input for this count is Shmerkin's interval estimate.
For an equally weighted homogeneous self-similar measure on the line with
exponential separation, interval mass is `O_alpha(|I|^alpha)` for
every positive alpha below both one and the similarity dimension.
Its application and separation hypotheses are derived here. The
theorem statement was checked against the text of the paper's third
arXiv version.
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin (2019), Theorem 6.2, gives the required estimate]].

*Derived here.* Set `rho=lambda^2`. In the reversed normalized sums of `u_j rho^j`
the blocks have contraction `rho^(-b)` and S equal weights. Distinct
length-m translations are separated by at least `81^(-m)` by clearing
denominators at the last differing digit modulo 81. The interval
estimate with `alpha<eta/log2(rho)` allows at most `2^(epsilon m)`
rows in any fixed-width interval of the unnormalized length-m sum,
for sufficiently large block multiples m at each fixed epsilon.
The omitted normalized tail has width `O(rho^(-m))`. On the native
path and on the octal reference write `M_j=xi lambda^j+s_j` with
`xi>=1` and `0<=s_j<=7` by backward iteration of the digit equation.
For a fixed quadratic value, read chunks from the high end down.
After division by `xi^2 rho^i` at the start i of a chunk, lower sites
contribute `O(1)` and the error of its homogeneous approximation is
`O(lambda^(m-i)+m rho^(-i))` for `i>=m`. This leaves a fixed-width
interval. Fewer than 2m bottom sites can be left free. Letting epsilon
decrease proves a uniform bound `2^o(n)` on the size of a quadratic
fiber. A reference state sum has only `O(n lambda^n)` possible values
among `2^(eta n)` rows. Cauchy's inequality then shows that adding the
quadratic sum leaves at most an exponentially small fraction of the
ordered ties even on the orbit from 8. At that entrance every scalar reference
tie still holds. Counting the pairs with one more equal coordinate
does not thin the scalar ties at their prescribed entrance.

### Carries of linear mass on the orbit from 8

*Derived here.* For two sampled rows let `c=u-v`. At shift t their
scalar difference and their digit difference satisfy
`8Z_(t+1)=9Z_t-D_t`, where `D_t=sum_i c_i e_(i+t)`. A test of one jump
inspects a signed digit total. The reported count below says that at
linear mass a growing number of such totals on overlapping positions
can be inspected while the octal answers are still reproduced.

*Reported* for the following simultaneous count. Use the block
sampler above, `d=n-1`, `L=19d+24`, and condition an ordered pair on
`sum c_i O_i=0`. For `q log(2q)=o(log n)`, in particular
`q=floor(sqrt(log2 n))`, a fraction `1-o(1)` of these pairs has the
following three properties. Its reduced mass `sum max(c_i,0)` is at
least `n/10000`. Its final excursion has span at least `n/20` (from
the last zero partial sum before the last difference). And for
**every** list of at most q shifts `0<=t<L-d`, one assignment of bits
to the physical positions solves simultaneously

    sum_i c_i b_(i+t) = sum_i c_i (O_(i+t) mod 8)

at the listed shifts. The assignment can depend on the pair and the
list. The working proof bounds the conditioned totals by `n^(2/3)`
with probability tending to one. It counts exceptional differences
modulo primes up to `q! 8^q` to ensure that the frequent column types
`(c_(s-t))_t` span the integer lattice. Assigning half the sites of
each type and correcting the residual with integer combinations then
gives the displayed equations. The carry identity and the lattice
correction were derived here. The conditional concentration and the
exceptional-pair estimates were read in one working proof. The
assigned bits need not be the digits of one integer at the given
entrance.

### The vanishing ideal and the limit of the dimension count

*Derived here.* Use variables `X_0,...,X_n`, deposits
`Y_i=9X_i-8X_(i+1)` and `T=Delta^n X_0` with Delta the forward
difference. These are unimodular coordinates over the integers.
Indeed `Delta^j X_0=Delta^j Y_0+8 Delta^(j+1) X_0` successively
recovers every difference and hence every state. Increasing T by one
adds the primitive vector `(8^n,8^(n-1)9,...,9^n)`. The full
vanishing ideal of the positive binary integer orbits is

    ( Y_i (Y_i-1) for 0<=i<n ).

After reducing `Y_i^2=Y_i`, the Boolean indicators
`delta_w=product_(w_i=1) Y_i product_(w_i=0)(1-Y_i)` split the
quotient into one copy of `Z[T]` per word. Each line has infinitely
many positive integer points by translation along the displayed
vector. A polynomial vanishing on those points vanishes on every
line. In degree at most D the basis is `T^a product_(i in S) Y_i`
with `a+|S|<=D`, and its dimension is

    sum_(s=0)^min(n,D) binom(n,s)(D-s+1).

Take `n=16k`, `D=k` and `H=floor(lambda^n)`. Then `H<8^k` by
`9^16<8^17`. Each initial k-word fixes one residue modulo `8^k`,
hence at most one entrance in `[2,H]`. There are at most `2^k`
points, whereas the space has at least `binom(16k,k)>=16^k`
independent functions. In fact, on these points the evaluation rank
is exactly their number, by their distinct prefix indicators. Let
`r_k(u)` be the least nonnegative entrance for prefix u. The polynomial
`X_0-sum_u r_k(u)delta_u` has degree at most k, is monic in the entrance
coordinate on each line and vanishes at every low point.

On any l occupied lines the coefficient of `T^D` is common. The
restriction space therefore has dimension at most `Dl+1`. To force a
nonzero restriction through N points by dimension alone needs
`N<Dl+1`. To contradict the total root bound for a polynomial nonzero
on each line needs `N>Dl`. These ranges are disjoint for integer N.
An identically zero component gives no root bound there.

The unread digits do supply a finite test. For each nonconstant
k-prefix start at `r_k(u)` and sum `e_j(e_j-1)` over `k<=j<n` on
its ordinary octal continuation. On each face of the binary cube
fix the initial bit and the position of its first change. Expand this
sum in the Walsh characters of the free bits. If the constant coefficient
exceeds the sum of the absolute values of the others on every face, all
these continuations encounter a forbidden digit. The two constant
prefixes have representatives zero and one. If the test held at some
`n(k)` for unbounded k it would prove W0. At `n=256` the signed
averages on the faces pass for `2<=k<=10`. The least margin is
`15825/32` at `k=10` and is already `-44487/64` at `k=11`. Growing
dimension by itself gives no sign for the next margin.

## What the three counts have in common

*Derived here.* A gain of a fixed positive exponential rate on every
sufficiently long word in the proposed language would force its least
positive entrance to be at least `2^(c n)` up to subexponential
factors. Followers of unbounded lengths n in that language with starts
`2^o(n)` would refute such an estimate. For towers n here can be
taken as physical length `J+#runs` in (1). On the two-block language
the scalar interval has width at most `kM(lambda^d-1)`, and the
horizon is linear in d. A uniform exponential saving in the initial
ties would imply an exponential entrance bound. Unbounded growth
slower than exponential is consistent with both qualitative
exclusions. [[research/kills_and_linear_floor/critical_rate_tie|The 9/8 equivalence counts the ties on the reference and native starts together]].

For cycles the corresponding language must retain the return
condition. Fix a positive periodic root `u/q` in lowest terms and a
lap of length p. The least positive integer m following k repetitions
satisfies `qm=u mod 2^(kp)`. If `q>1` and `2^(kp)>u`, then
`qm>=u+2^(kp)`, so its bit rate per step tends to one. If `q=1`
the least start eventually equals u. Thus a second integer cycle would
produce bounded starts on all its repetitions. A low prefix of an
unclosed word provides no such return. The necklace deficit, window
test and single-ray equivalence still allow the zero residue of an
actual cycle. None of these counts on file excludes the corresponding
sequence of low native followers.

## What this page does not give

The tower calculation ends at one finite height, and charging changes
of depth can miss the entire increase of the least entrance. The cycle
criterion still requires acyclicity on unboundedly many auxiliary
rows. At 9/8 the closed region of forced repetitions stays short of
the full arc, and the extra observable can split ties even when their
scalar entrances agree. NPT, the free ramp, the square-root staircase,
L526 and L9960 remain open. No proof standing changes.

On 2026-12-11 the ledger, theory and research pages, and library
Markdown were searched for pure towers, unit gaps, free or jittered
ramps, `3^J`, overlap graphs, the single-ray totals, necklace counts,
noncoprime totals, proper windows, forced repetitions, finite block
certificates, negative bases, quadratic sums and identities, vanishing
ideals, octal controls and least followers. The searches located
particular depth schedules, tests of cycle windows, and the earlier
packing, copied-stretch and rational-follower results. The cited cards
and the two neighboring research pages were checked for their scope.
Within this search no result supplied the unrestricted missing
integer-entrance or integer-return estimate.
[[research/kills_and_linear_floor/common_wall|The common wall states the remaining orbit questions]].
