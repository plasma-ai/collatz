---
name: theory/g1_tower/L3889_pd_prefix_lift_counterexample/_proof
desc: A genuine depth-six present-dominated renewal of the positive source twenty-seven adds no bit to the least original-source residue.
tags: []
sources: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:33:20Z
---

# theory/g1_tower/L3889_pd_prefix_lift_counterexample/_proof

This is an author attack on L527 outside the determinant construction.
It rejects a specific real-shadow charging rule, then retains the exact
binary-lift repair and its finite ordinary-source countercontrol.
It supplies no H1 exclusion or independent standing. The complete-word identities needed here are derived below.

The target is one fixed ordinary positive integer under the shortcut map
T(x)=(3x+1)/2 for odd x and x/2 for even x. H1 means that every sufficiently
late present-dominated depth exceeds each fixed bound. Shallow non-pd runs
remain in every word below.

## Attempt: charge deep renewals to real shadow order

Use y=x+1, with O(y)=3y/2 and E(y)=(y+1)/2. For a complete original
prefix of length t write

    2^t y_t = 3^s_t Y + A_t,
    q_t = A_t/3^s_t,                 Y=x_0+1 >= 2.

Here q_t is independent of the numerical source, once the word is given.
At O it is unchanged. At an E in position t it increases by
2^t/3^s_t. Thus the negative first-hit sources -q_t at prefixes ending
in E move monotonically to the left. This retains the original clock;
there is no moving-bank restart.

After the first E, q_t>0. One available source-sensitive decreasing
quantity is

    V_Y(q) = log_2(1+Y/q).

Its entire later decrease is at most its initial value. For delta>0,

    V_Y(q)-V_Y(q+delta)
      = log_2(1 + Y delta/[q(Y+q+delta)])
      <= delta/(q ln 2).                           (1)

The proposed link was a positive charge, comparable to deep depth mass,
against this finite real budget. It would have forced a contradiction
without a growing-dimensional Diophantine constant.

The first test rejects that link locally. Suppose an E is followed by
d odd letters and the next E. If the first E contributes delta_0 to q,
the next E contributes

    delta_1 = 2(2/3)^d delta_0.

Since q before that next deposit is at least delta_0, (1) gives the
source-uniform bound

    next decrease of V_Y <= 2(2/3)^d/ln 2.          (2)

The long odd run has zero charge while it occurs, and its following
renewal has exponentially small charge. No lower charge c*d-C, or
fixed positive charge at every sufficiently deep renewal, follows for
this quantity. This is not the full-prefix primitive-toll price; it is
the opposite failure, that the monotone real quantity sees too little.

The individual complete word E O^d E makes the geometry explicit:

    G=d+2, o=d, A=3^d+2^(d+1), v_3(A)=0,
    y_shadow=-1-2(2/3)^d.

Its first E reaches -(2/3)^d, its d odd steps reach -1, and its last E
first reaches zero. For d>=2 the initial shadows all lie between -2
and -1. Arbitrarily long legal rational-conductor excursions therefore
fit into the same fixed negative unit interval.

The same test can retain a whole formal H1 word. Start with E and then
use O^d_i E, where d_i=i+4 for i>=0. At the successive E endpoints,

    q_j = 1 + sum_(r=1..j) 2^r(2/3)^(d_0+...+d_(r-1)),
    1 <= q_j < 1/(1-2(2/3)^4) = 81/49 < 2.

The deep-anchor scores decrease by 2d_i-1. At offset k in deep run i,
the point is pd precisely when 5k<=2d_i-1, so its remaining depth is
at least (3d_i+1)/5. Even gaps are dominated by the next deep anchor.
This is positional H1 with an attained future maximum, while all the
original-prefix negative shadows stay in that one unit interval.

It is a formal-word control, not an ordinary positive integer orbit.
Each finite prefix has positive integer realizers, but those sources
may vary. Nothing here identifies its infinite dyadic source with a
positive integer. The control defeats real-order separation and the
proposed local real charge; it does not defeat L527.

## Repair test: the exact high-source-bit recurrence

For any prescribed word let a_t be the unique legal starting y-residue
in [0,2^t), and put

    u_t = (3^s_t a_t+A_t)/2^t.

These are integers, starting from a_0=u_0=A_0=s_0=0. Set e_t=0 for O
and e_t=1 for E. Let epsilon_t be the unique member of {0,1} satisfying

    epsilon_t = e_t-u_t modulo 2.

Then the full recurrence is

    a_(t+1) = a_t + 2^t epsilon_t,
    z_t = u_t + 3^s_t epsilon_t,

    O: u_(t+1)=3z_t/2, s_(t+1)=s_t+1, A_(t+1)=3A_t;
    E: u_(t+1)=(z_t+1)/2, s_(t+1)=s_t,
       A_(t+1)=A_t+2^t.                            (3)

To prove it, a lift a_t+2^t epsilon changes the state after the old
prefix by 3^s_t epsilon. This coefficient is odd, so exactly one lift
has the next required y-parity e_t. Applying that branch gives (3).
In particular a_t is a nondecreasing integer, and epsilon_t records
the actual newly required bit of the original source.

For a fixed ordinary source Y, a_t=Y once 2^t>Y. Conversely, if a_t
is bounded, it stabilizes at an ordinary nonnegative integer Y which
realizes every prefix. The possible limits Y=0 and Y=1 give respectively
the all-O fixed y=0 word and the all-E fixed y=1 word; they are not
finite-depth H1 words. Here the formal H1 domain consists of infinite finite-depth words with
cofinal attained pd times and depths tending along them. Thus on this
domain,

    infinitely many epsilon_t=1 for every such word       (HB)

is exactly target-equivalent to L527. It is not a proved weakening or
a new exclusion criterion of lower mathematical strength. Its concrete
operation is integer binary lifting, not a new source or an unspecified
arithmetic guard.

The negative-shadow information enters a block test as follows. At an
original clock t, take a complete gap W of length G, odd count o and
toll A, followed by the next d odd letters. Set K=G+d. The exact lift
over these K positions is

    a_(t+K) = a_t + 2^t J,
    J = -(3^o u_t+A) * (3^(s_t+o))^(-1) modulo 2^K,
    0 <= J < 2^K.                                  (4)

The inverse is modulo 2^K. Integrality after all d odd letters gives
the congruence; the prescribed word supplies the unique legal prefix
residue. The following E, when included, is one additional parity bit
and confirms that the odd run has exactly depth d. Equivalently, with
the gap shadow y_*=-A/3^o,

    J = (y_*-u_t)3^(-s_t) modulo 2^K.

So a useful operation would prove J>0 on infinitely many disjoint H1
blocks. The original odd clock s_t is still present. Positivity of
3^o u_t+A only says that the integer is positive; it does not say its
residue modulo 2^K is nonzero.

## Explicit ordinary-source test of the local high-bit charge

Take the single original positive source x_0=27, hence Y=28. Its
prefix reaches x_32=638 and x_33=319. In particular a_t=28 for every
t>=5. At t=32 the complete gap is W=E, with

    u_32=639, G=1, o=0, A=1, d=6, K=7,
    3^o u_32+A=640=2^7*5.

Formula (4) gives J=0 exactly, independently of the value of s_32.
The six odd steps are

    319 -> 479 -> 719 -> 1079 -> 1619 -> 2429 -> 3644.

The original source has acquired no new bits anywhere in this block.
The depth-six anchor is genuinely pd, not merely a long odd run.
Its score at clock 33 is 18-66=-48; within its run the score decreases
by five per step. From clock 39 onward every depth is at most four.
For completeness the remaining finite trajectory is

    3644,1822,911,1367,2051,3077,4616,2308,1154,577,866,
    433,650,325,488,244,122,61,92,46,23,35,53,80,40,20,10,
    5,8,4,2,1,2,1,... .

Every later score is therefore at most 12-2*39=-66, below -48.
The exact integer replay checks all 74 prefix lifts through the final
cycle, including s_32=23, the full block congruence and the pd score
comparison. It is author evidence for this finite control, not an
infinite-H1 conclusion.

It rejects a local rule demanding a new source bit at each positive
pd reset simply from the legal negative first hit, positivity and depth.
It does not reject an eventual rule under H1, an orbit-dependent
threshold, or (HB): this source eventually has bounded pd depths.

## Sign, multiplier, and root controls

All displayed source values use Y=x_0+1 and retain x_0>=1. The formal
H1 control is never assigned an ordinary positive root. No auxiliary
polynomial or nonzero polynomial evaluation is constructed, and there
is no claimed repair of the seed-seven zero-root control.

For 3x-1 the coordinate y=x-1 makes the even carry negative, so the
positive-q monotonicity used in (1) is unavailable in that form. The
cycle 5 -> 7 -> 10 -> 5 has a fixed positive source and no new high
source bits; its depths remain bounded. It is not excluded.

For 5x+1, y=3x+1 gives O(y)=5y/2 and E(y)=(y+1)/2. The real-order
test and the binary-lift recurrence transport with 3 replaced by 5
(the integer source also lies in the required congruence class modulo
three). The cycle 1 -> 3 -> 8 -> 4 -> 2 -> 1 has fixed y-source 4 and
bounded depths. Thus these operations alone contain no multiplier-three
closing margin and do not exclude that cycle or assert a quinary H1
theorem.

## Post-mortem and next operation

The following tests supply no closing implication for L527. The monotone real-shadow
budget fails its intended local charge: the exact word structure makes
deep renewals exponentially cheap in that budget. The discrete repair
does retain the one original integer, but the missing assertion is now
exactly (HB), not a certified simpler theorem.

The concrete next operation, if pursuing this repair, is to substitute
the actual complete-word A_i into (4) on several disjoint selected
short good windows, then prove that their simultaneous J_i=0 conditions
are incompatible with a bounded original a_t. Every intervening shallow
letter must remain in each A_i, and the full factors 3^s_t must remain
in the least residues. That is a specified congruence problem on the
original source; no noncancellation estimate for it is supplied here.

The first test argues against further investment in real shadow order
alone. A retry should target those joint least residues directly, or
return to a paid nonlocal source construction. Reweighting (2), invoking
the common negative endpoint, or observing that a_t is monotone does
not itself provide the missing high-bit charge.

## Verification record

The argument is author-recorded. The finite exact controls are reproducible
through the shared evidence entry point named on the claim card. They
supply no independent review and no estimate on an infinite H1 source.
