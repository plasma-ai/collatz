---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers
title: Evaluation fibers, complete blocks and changing directions
desc: |
  Exact integer-image updates and global cone minima expose the cost of
  retaining a direction. Whole-block and shallow-cell tests leave an open
  H1 estimate; triangular tails refute a blanket residue-ceiling obstruction.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:03:44Z
---

# Evaluation fibers, complete blocks and changing directions

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/evidence/_index|evidence/]]: Reconstruct full kernels and image lattices, all 156 block operations,
all 48 shallow fillers, finite Smith jets, triangular auxiliaries and
signed cyclic controls with exact arithmetic and no search-cache premise.

***

The target remains
[[theory/spine_potential/L527_g1_tower_kill/_index|L527's exclusion of a positive divergent orbit with tending pd depths]].
The mathematical issue is a cofinal estimate, not the ability to construct
finite integer kernels. All results here are author-recorded, tier 0 where
filed as claims. None settles L527 or the strict Thue-Morse calibration.

## Whole-target chain

Keep one positive integer N=x_0+1. With the word series
f(q)=sum_k 2^k q^(o_k), its orbit supplies N+f(2/3)=0 in Z_2. The
[[theory/g1_tower/L3480_nonlinear_orbit_certificate/_index|finite orbit certificate]]
constructs P=sum A_j f^j, B=[P]_(<=L), a zero window L<n<=M, and
an integer C_N divisible by 2^T. Its finite orbit bound needs no infinite
real convergence. In the quadratic section A_2(2/3)=0, put

    a=3^L A_1(2/3), b=3^L B(2/3),
    T=M+1+sigma_2(M-L), C_N=-aN-b.

A nonzero same-sign pair, or more generally a pair whose linear form has
no positive integer root, ensures C_N!=0. Its full primitive bound is

    N >= Q_T(a,b)=2^T gcd(a,b)_odd/(|a|+|b|).             (1)

The exact construction, divisibility, and this implication are proved.
**Open:** derive from every hypothetical H1 realizer a cofinal sequence
with (1) tending to infinity. Such a sequence would contradict the same N.
When quantified only over hypothetical H1 integer realizers, this supplier
statement is equivalent to L527: its converse is vacuous if L527 holds.
No claim that it is a strictly weaker keystone is made.

The strict calibration retains its original M_bank and N=8M_bank-1,
with K(2/3)=-N. A changed finite residue or an unrelated tail value is
not a replacement bank.

## The exact operation

Let K be the complete integer coefficient kernel, E its evaluation map,
Gamma=E(K), and F=ker E. For a block of additional coefficient equations
ell:K->Z^r choose lifts k_i of a basis gamma_i of Gamma and put
C=ell(F), R_i=ell(k_i). Then

    Gamma'={sum_i a_i gamma_i: sum_i a_i R_i belongs to C}.       (2)

The least multiplier of a selected direction is the order of its residual
class in Z^r/C, or no multiplier exists if that class is nontorsion. For
one equation C=g Z this is g/gcd(g,sum a_i R_i), when g>0. Equation (2),
its Smith-coordinate cost, and the exact positive-cone optimization are
proved in
[[theory/g1_tower/L3483_evaluation_fiber_quotient/_index|L3483, which retains the shared fiber rather than only the image]].

Two information losses have exact counterexamples. For the same image
E(x,y,z)=(x,y), the equations x+z=0 and x+2z=0 give different next images.
For E:Z^4->Z^2 and residual (x+z,y+z+2w), each separate fiber gcd is one,
but the simultaneous equations require x-y even. One cannot independently
reuse the same fiber correction for all equations.

Odd saturation preserves the optimized statistic in (1). For
Lambda_v(alpha)={(a,b):a alpha+b=0 mod 2^v}, let

    B_v(alpha)=2^v/min{a+b:(a,b) in Lambda_v(alpha),
                               a,b>=0, (a,b)!=(0,0)}.

If Gamma is contained in Lambda_v and delta=v2(det Gamma)-v, then

    2^(T-v-delta) B_v(alpha) <= Q_T(Gamma) <= 2^(T-v) B_v(alpha).

The cone minimum is found by exact floor sums, not a bounded coordinate
search. The odd index is recorded and paid in integer lifts; it cancels
only after taking the primitive quotient. A determinant bound alone leaves
the direction in B_v uncontrolled.

## Exact finite images

The shallow-burst word has blocks 1^(4s)0(10)^(3s-ceil(sqrt(s))), s>=1.
The other word is the strict Thue-Morse gap ramp used in the phase note.
Every row below is the global cone optimum of a full saturated kernel.
The column v is the least valuation of the image linear forms at the same
word's alpha=-f(2/3), and delta=v2(det Gamma)-v. Values in bits are displays
of exact rational bounds.

|Word|L|M|T|v|delta|Odd index|Optimal bits|
|---|---:|---:|---:|---:|---:|---:|---:|
|Shallow burst|20|57|69|75|0|5|32.674173|
|Shallow burst|40|113|138|149|0|1|60.511888|
|Shallow burst|60|169|205|224|0|1|93.423066|
|Strict TM|60|175|188|195|5|1|87.582145|
|Strict TM|90|262|278|287|6|1|131.377346|
|Strict TM|120|349|367|377|6|1|174.779104|

The three shallow-burst odd saturations are Lambda_75, Lambda_149 and
Lambda_224. Their endpoint ratios are exactly
2^-5 B_149/B_75 and 2^-8 B_224/B_149. The TM images are
2^5 Lambda_190, 2^6 Lambda_281 and 2^6 Lambda_371. Their common dyadic
factors are retained, not removed while keeping the old order.

The single-equation extensions (20,57)->(20,58),
(40,113)->(40,114), and (60,169)->(60,170) all have image index two
and precision gain one. Their selected optimum's dyadic costs are 1,0,1.
The middle case gives a genuine free transport and one-bit gain, which
paying the full index would miss. Each predicted image agrees with a
fresh full endpoint kernel.

For the finite prefix of 670617279 up to its first visit to 1, followed by
the shallow-burst tail, the same N=670617280 is explicit. At (40,113) and
(60,169) the images are Lambda_156(N) and Lambda_254(N), with optima
13.320914 and -6.679086 bits at their warranted precisions 140 and 218.
At (20,57) the image has odd index three, v=80 and delta=5, and contains
the persistent vector 32(1,-N); its optimum is 20.320913 bits at T=71.
These are finite-prefix controls, not cofinal counterexamples or positive
integer realizations of the spliced word.

## Whole blocks and direction changes

The degree rule is L=ceil((M+7)/3); a degree is added before extending the
window whenever necessary. Blocks 5,6,7 have odd-index endpoints
63->83->95, 95->119->134, and 134->162->180, with the middle endpoint
marking the end of the long run. All 156 operation states have full kernel
rank 3L-M+1, zero common dyadic content and delta=0.

At each operation let y be the previous cone optimizer, k its least
multiplier into the new image, and Q_new the new optimum. The exact
transport exponent is Delta T-v2(k). The remaining gain is
log2(Q_new/Q_transported), from choosing another direction. This is
nonnegative; at a window step the other direction may already have existed
in the old image and need not represent new coefficient freedom.

|Block part|Delta T|Selected cost|Transport gain|Direction-change gain|Total gain|
|---|---:|---:|---:|---:|---:|
|5 long run|25|15|10|4.018271|14.018271|
|5 burst|14|14|0|2.879889|2.879889|
|6 long run|30|32|-2|15.389262|13.389262|
|6 burst|19|17|2|6.962820|8.962820|
|7 long run|32|30|2|12.192836|14.192836|
|7 burst|26|29|-3|14.309094|11.309094|

The optimum grows from 34.597409 bits at (24,63) to 99.349581 bits at
(63,180). The initial ray, scaled optimally into every later image, ends
at only 22.597409 bits. Complete-block transport sums are 10,0,-1; the
other gains are 6.898161,22.352082,26.501930. Thus a pointwise positive
gain from transport savings alone is false in this walk. These three
blocks do not refute an eventual or averaged H1 estimate.

At fixed look-ahead degree the shared block quotient was separately
compared with fresh endpoint kernels:

|L|Window|Equations|Fiber rank|Index valuation|Selected cost|Delta T|Transport gain|
|---:|---|---:|---:|---:|---:|---:|---:|
|34|63->95|32|32|51|51|42|-9|
|47|95->134|39|39|61|61|51|-10|

Both indices have odd part one. The old/new optima are
35.674173/51.495569 and 54.098209/73.847651 bits. Favorable endpoints do
not establish favorable transport of their previous optimizer.

## Arbitrary shallow choices in a formal H1 test family

Keep the long run d_s=4s and filler length ell_s=2(3s-ceil(sqrt(s))).
Independently replace each complete six-letter filler cell by either
101010 or 110110, finishing any remainder with 10 pairs. Each filler ends
in zero and has depth at most two. This entire formal family satisfies H1.

Indeed comparison of a long-run point of depth a with the next run start
gives, whenever it is pd,

    5a >= 3d_(s+1)-2ell_s-2=10+4ceil(sqrt(s)).

No filler point is pd, since its depth is at most two and
3d_(s+1)-2ell_s-6=6+4ceil(sqrt(s))>0. The intervening zero is dominated
too. Scores tend to minus infinity, so the relevant future suprema are
attained; the necessary pd depth tends to infinity. This is not a positive
integer realization assertion or an automatic-occurrence premise.

With the common preceding prefix and baseline later tail retained, all
16 fillings of block 5 and all 32 fillings of block 6 were checked at
their actual odd-index endpoints. Complete-block gains range from
16.044281 to 20.359947 bits for block 5 and from 21.797915 to 28.061130
for block 6. Choice 4 gives both minima; choices 9 and 31 give the maxima.
These finite first tests survive changed shallow coefficients. They do not
connect future clearance to asymptotic direction costs.

## The residue ceiling does not close the route

For every alpha in Z_2, (1) is at most its least positive residue N_0(T).
All finite prefixes can be extended to formal H1 words. Those facts can
defeat a uniform-in-the-word rate at a prescribed finite precision; they
do not defeat a word-dependent cofinal supplier. A prefix's apparent pd
positions also need not remain pd after changing its tail.

The distinction has a constructive test:
[[theory/g1_tower/L3484_triangular_tail_value/_index|every finite prefix followed by the triangular tail has growing original-seed certificates]].
This H1 family meets every finite parity cylinder and still excludes all
positive rational seeds. The exact test uses the 616-step trajectory of
670617279 to its first visit to 1, with N=670617280 and 370 odd letters.
For r=3k,m=2k its transported primitive floors at k=4,6,10,20 are
37.441067,63.277862,108.522216,270.723501 bits. The triangular theorem
does not apply to a shallow-burst tail attached to that same prefix.

The integer-root sieve is a separate option: reject precisely those
pairs with a!=0, a dividing -b and -b/a>=1. For example alpha=12/7 has
cone bounds at most 12, whereas (7,-12) is root-free over positive
integers and supplies 2^T/19 at every precision. That rational example
is not asserted to be an H1 orbit.

A search over coordinates -4 through 4 in a reduced odd-saturated basis
gives root-free witnessed floors of 65.529746 bits at shallow-burst
(40,113) and 175.397205 bits at strict TM (120,349). These are lower
bounds, not global root-free optima. The integer-prefix controls reject
their exact persistent integer-root direction.

## Post-mortem and the remaining input

Using Gamma alone lost the fiber; independent scalar corrections lost
their shared constraint; paying total indices lost selected-direction
savings; retaining finitely many rays meets L3483's finite ceiling. These
failures are repaired by (2) and by allowing direction changes, not by
extrapolating the endpoint table. Excess exact cancellation is relaxed in
the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/weighted_windows|valuation-weighted construction, which certifies an optimum at each tested degree]].

The next substantive input is an estimate using the same word's future
clearance and dyadic carry data to control residual action on near-minimal
directions across pd-selected blocks, with degree allowed to grow. It must
force enough direction changes, or rule out their persistent integer-root
alternative, to make the primitive bounds unbounded. This is unknown.
Increasing precision alone, another endpoint table, or changing N cannot
replace that input. The surviving complete-block and shallow-cell tests
make this a live construction, not a theorem or a blanket impossibility.
