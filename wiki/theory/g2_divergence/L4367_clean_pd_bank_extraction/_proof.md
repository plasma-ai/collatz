---
name: theory/g2_divergence/L4367_clean_pd_bank_extraction/_proof
title: "Proof: Clean banks and long descents at original pd times"
desc: "Bounded score drops give dense predecessor banks; finite-deposit exception packing gives clean banks, and deep-to-shallow excursions force long consecutive pd blocks."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Proof: Clean banks and long descents at original pd times

***

Use the shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x,
on one positive integer seed. Put z_t=x_t+1, d_t=v_2(z_t), and
B_t=3d_t-2t. A time t is present-dominated (pd) when B_t>=B_u for all
u>=t. H2 means that for some fixed integer V there are cofinally many
pd times of depth at most V. These are original times and depths.

Write P_t=3^O(t), 2^t z_t=P_t z_0+E_t, c_t=E_t/P_t. When c_infinity
is finite, set rho=log_3(2), beta=log_3(1+c_infinity),
xi=z_0+c_infinity, R=xi/(1+c_infinity), and
Obar_t=ceil(t rho-beta). The canonical quotient data of L4358 are
ell_t=floor(log_3((P_t+E_t)/2^t)), r_t=z_t mod 3^ell_t,
u_t=(z_t-r_t)/3^ell_t, O'_t=O(t)-ell_t.
L4361 supplies an exceptional set E of density zero outside which
O'_t=Obar_t and u_t=floor(xi 3^Obar_t/2^t). A clean window is one
with no exceptional time at any of its specified integer positions.
Finiteness of c_infinity is an explicit hypothesis, not inferred here
from a divergent orbit. Its application through L683 keeps that
claim's recorded qualifications.

## Score and predecessor count

Since z_t<=z_0(3/2)^t, we have
B_t<=3log_2(z_0)+(3log_2(3/2)-2)t, whose linear coefficient is negative.
Thus B_t tends to minus infinity, every suffix maximum is attained,
and pd times recur. Moreover

    d_(t+1) >= d_t-1,       B_(t+1) >= B_t-5.

For d_t>0 the depth drops by exactly one; for d_t=0 the inequality is
immediate. Let t<u be consecutive pd times. The maximum after t is B_u;
otherwise a first maximizer before u would be another pd time. Hence

    B_t >= B_u >= B_(t+1) >= B_t-5.                 (D)

If u>t+1, the middle inequality is strict, because t+1 is not pd. Thus the
integer drop belongs to {0,1,2,3,4,5}, with drop 5 requiring an adjacent pair.
(D) includes depths zero and one. The score mechanism also underlies
the pd ladder used in the complementary divergence analysis.

For consecutive pd times p_0<...<p_k, telescoping gives

    2(p_k-p_0) <= 5k+3(d_(p_k)-d_(p_0)).          (PD)

In particular, if d_(p_k)<=V, the last k pd gaps occupy at most
(5k+3V)/2 ordinary steps. All intermediate starts are ORIGINAL globally pd
times. They are not all asserted shallow. The elementary one-step consequence
is d_(p_(j-1))<=d_(p_j)+1, so these k predecessors have depth at most V+k.

Two useful forms of (PD):

- Along cofinal shallow pd endpoints T, # {pd times <=T} >= (2/5)T-O(1).
  Thus the upper density of the set of ALL pd times is at least 2/5.
- For a shallow endpoint T and a suffix length L after the first pd time,
  the number of pd times in (T-L,T] is at least (2L-3V)/5. Take the last
  pd time at or before T-L in (PD).

Neither conclusion gives positive density to the bounded-depth pd subset.
For an explicit formal warning, choose odd depths d_i=2i+7. Between the exit
of run 1^d_i and the next deep anchor place

    0(110)^((d_(i+1)-3)/2).

The gap length is G_i=(3d_(i+1)-7)/2, and the next deep score relative to the
previous exit is 7. The depth-two gap anchors have score at most 4 relative
to that exit, so none is pd. Deep-anchor scores decrease by 5d_i-7. Within
each deep run the pd depths are exactly d_i,d_i-1,...,2. Thus there is one
pd point of depth two per stage, at zero natural density, while H2 holds
positionally. A density-zero set can contain all these shallow points. This
is a word-level counterexample to that density inference, not an integer
realizer and not a claim about the actual shadow-event set.

## Unanchored clean banks

For a positive integer orbit, finite c_infinity forces divergence.
Otherwise some finite set is visited infinitely often, so a state repeats
and the orbit is eventually cyclic. A positive cycle has an even-x step;
the all-odd map z -> 3z/2 cannot cycle. Its cycle transport is z=M z+D
with D>0, hence M<1. Repeating the cycle makes the homogeneous multiplier
tend to zero while z stays positive, forcing c_t=z_t/alpha_t-z_0 to
infinity. Thus L4361's divergence premise holds here.

Assume finite c_infinity and let E be L4361's set of times at which either O'_t or u_t differs
from its ideal value. Its natural density is zero. For a fixed m define

    E_m = {t : some t+s belongs to E, 0<=s<=m}.

It also has density zero, by the finite union bound. Let G_m be the ORIGINAL
pd times outside E_m. By (PD), along shallow endpoints T,

    # (G_m intersect [0,T]) >= (2/5)T-o(T).

In particular its upper density is at least 2/5. Partition time into blocks
of length L=5m+5. If only finitely many blocks contained 2m+2 members of G_m,
its upper density would be at most

    (2m+1)/(5m+5) < 2/5,

a contradiction. Thus arbitrarily late such blocks exist.

**Clean-bank theorem (proved, conditional on finite deposits).** For every
m>=1 there are arbitrarily late banks of 2m+2 original pd starts, lying in an
ordinary-time span at most 5m+4, whose clocks and quotients through shift m,
and internal transport steps 0,...,m-1, agree exactly with their ideal shadow. Every prefix
back to z_0 remains the actual prefix. This does not bound the time of the
first bank and does not say the rightmost start is shallow.

This addresses the actual all-H2 extraction obligation in a replacement
normal form, without asserting the 23/32 binary subgrammar. It also avoids the
false claim that a density-zero exception set is finite or misses the sparse
shallow-pd subset. For a desired larger finite number of rows, the same density
argument supplies a bank in a span proportional to that number.

The extraction is qualitative in onset, but quantitative in the bank's span.
Neither an infinite tape with refreshed realizers nor a density statement about
random starts is substituted for the one fixed positive integer orbit.

## Exception packing and anchored banks

The density-zero statement can be strengthened in a way relevant to an
individual shallow return. Put

    B_R = 1 + #{k in Z : R<k<3R} <= ceil(2R)+1.

Put Q_t=log_3(1+c_t) and f_t=(P_t/2^t)(c_infinity-c_t).
The shadow event set E approaches these B_R phase boundaries: the clock
wrap at zero and the value boundaries log_3(k/R). Indeed both
beta-Q_t and f_t/3^ell_t tend to zero. For every prescribed epsilon>0,
every sufficiently late event lies within epsilon of one of these fixed
circle points. This is stronger information than natural density zero.

**Fixed-window packing (proved).** For each fixed integer L, every
sufficiently late interval of L+1 consecutive times contains at most B_R
events. To prove it, choose epsilon with

    2 epsilon < min_(1<=d<=L) ||d log_3 2||.

The minimum is positive. Two phases in such a window cannot lie in the
same epsilon-neighborhood of a boundary. The onset may depend on L and R;
there is no claim of a uniform onset while L grows.

**Anchored extraction (proved, conditional on finite deposits).** For
each m>=1 put n=2m+2 and

    L = ceil((5(B_R+2)(m+1)+3V)/2).

Every sufficiently late original pd time T of depth at most V has at least
n original pd starts in (T-L,T] that are clean through shift m. All their
original depths are at most V+L. The suffix count from (PD) gives at least
(2L-3V)/5 pd starts. The enlarged interval through T+m has at most B_R
events once it is late enough for its fixed length; each event spoils at
most m+1 starts. Subtracting B_R(m+1) leaves n. Finally
d_t<=d_T+(T-t) follows by iterating d_(t+1)>=d_t-1.

Thus clean banks can be located next to each sufficiently late shallow
return, with linear span and linear depth bound. The unanchored better span
5m+4 still applies when no anchoring is requested. Neither construction
asserts that the shallow endpoint itself is clean. Packing does not turn E
into a finite set.

## Deep-to-shallow excursions

The deep/shallow transition uses original pd geometry.
Let t<u be consecutive original pd times, d=d_t>=3, and u>t+1.
Then

    u-t>=d,              3 d_u >= 5d-4.             (TJ)

Indeed an internal point of the initial odd run has depth d-s and score
B_t-5s. A next pd point at 2<=s<d would contradict the score drop at most
five. Hence u-t>=d. The strict score drop below five at a nonadjacent
pair gives 2(u-t)-3(d_u-d)<=4, proving (TJ).

Now let T be a later pd point of depth <=V, and suppose a preceding pd
depth reaches D>V, D>=3. Take the last pd time t<T of depth >=D. Its next
pd point must be adjacent by (TJ), so d_t=D exactly. Before the first
nonadjacent pd gap, the depths decrease one by one. At such a gap, whose
starting depth is a, the next pd depth is <D; (TJ) therefore implies
5a<=3D+1. Consequently the ordinary times

    t,...,t+D-max(V,floor((3D+1)/5))

are all original pd times, with the corresponding consecutive depths.

**Deep/shallow extraction (proved).** If H2 holds and original pd depths
are unbounded, there are arbitrarily long consecutive blocks of original
pd times arbitrarily far out. If c_infinity is also finite, fixed-window
event packing removes at most
B_R points from any prescribed late subblock. By choosing a subblock of
length (B_R+1)(W+1), one obtains a clean consecutive pd block of length
W. Thus arbitrarily long CLEAN consecutive pd blocks exist as well.

For fixed m, a sufficiently long rotation segment visits the interior of
every cell of the aligned phase rows in L4368, uniformly in its initial phase. A clean pd block long
enough for those starts and their m following steps therefore realizes
every phase column. In this unbounded-depth H2 case, every phase column is thus realized
on original pd starts with their actual fixed-seed prefixes.
This is an actual extraction theorem, not a refreshed-lift argument.

The complementary case has all original depths bounded: if a time had
depth greater than every pd depth, a later point attaining its suffix
score maximum would be pd of still greater depth, a contradiction.
Thus the remaining coverage problem can be stated in terms of a fixed
bound on all odd-run lengths. Such a bound is not assumed to imply
periodicity or contraction; depths two and above allow positive formal
drift. The theorem does not settle that case.

## Scope and controls

The construction keeps actual prefixes at one integer seed. A formal word
can have the same score geometry without being an integer orbit. No
coefficient or primitive-height bound follows from extraction. The signed
cycle controls fail the unbounded-depth alternative; the quinary map has
a different logarithmic growth and score geometry. The finite evidence
uses only completed positive orbits when assigning global pd labels.
