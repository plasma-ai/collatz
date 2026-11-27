---
name: theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_proof
desc: "Integral sandwich transfer, complete-map decoupling, and a last-floor rate argument."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_proof

***

Write C(n)=n/2 for even n and (3n+1)/2 for odd n. Let L(n)=floor(log2 n),
and let b(n) be the binary word below its actual leading 1. Read words from
left to right. Fix finite d and p(1)>=0. For b=0,1 set

    H_b(x)_i = op_bi {x_j+w_bij : 0<=j<d},
    G_b(x)_i = max(0,H_b(x)_i),
    p(2n+b)=G_b(p(n)),                 W(n)=L(n)+p_0(n),

where each op is min or max, every argument is present, and every weight
is finite and real. Write [d]={0,...,d-1}. Take B>=1 bounding all absolute
weights.

**Claim.** Some actual n>=2 satisfies W(n)<W(C(n)). Thus this class cannot
supply a weak proper value, in any dimension or row pattern. In particular
it cannot supply L5346's invariant sets for any complete pattern.

## 1. The arithmetic sandwich input

We first prove an arithmetic sandwich implication.
Suppose, on odd canonical numerals only,

    -A+L(n)+max(0,F^-(b(n))) <= W(n) <= A+L(n)+F^+(b(n)),

where F^+ is subadditive, F^- superadditive, and |F^+(w)|,|F^-(w)|<=B'|w|.
Let their expected fair-word rates be gamma^+, gamma^-. If

    1+gamma^+ < q0 (1+max(gamma^-,0)),
    q0=2 log2(3)/(1+log2(3))>1,

then W cannot be weak. Constants such as max p(1) belong in A, rather
than in F^+ when its empty-word and linear-bound conventions are used.

Here is the arithmetic, including the single-integer requirement.
Fix t, q=3^t, K large, and even a with a2^(K+1)=1 modulo q. Put

    n=a2^K-1,  c=(2n+1)/q,  x=2^t c-1,  y=a3^K-1.

There are t odd steps from x to 2n, an even step to n, and K odd steps
to y. All values exceed 1 if a,K are large. Choose a in one residue class
modulo 2q in a dyadic interval of exponent
M=K log2(3)+t log2(3)+O(1). Write a=qQ+rho. Then

    c=Q2^(K+1)+d,       d=(rho2^(K+1)-1)/q,
    b(x)=b(Q) beta_(K+1)(d-1) 1^t.

The middle is a truncation of a period of rho/q, except its final digit.
Multiplication by 2 permutes all units modulo 3^t in one cycle, of length
2*3^(t-1). For each fixed block size J the relative block-frequency error
in this period is O(2^J/q). Choose t first to make it small, then K large.

The Q block has bounded density relative to uniform words of its length.
For y, its low M bits have bounded density because multiplication by odd
3^K is a permutation modulo 2^M and the permitted a are distinct there.
Its high block h=floor(y/2^M) lies in [3^K-1,2*3^K); every h has at most

    2^M/(2q3^K)+O(1)

preimages a. This is a bounded multiple of the mean because M-K log2(3)
is fixed after t is fixed. Thus both blocks of y are fair with probability
tending to one. These are bounded-density estimates, not independence
between the blocks or between x and y.

For every fixed J and delta>0 there are therefore such x,y whose sliding
J-block frequencies are within delta relative error of fair frequencies,
with L(y)/L(x)->q0. Uniform fairness on every interval of length at least
eta L follows too, for fixed eta>0: use an exponential counting bound and
a union bound on the random blocks, and the bounded period on the middle.

For a subadditive F with |F(w)|<=B'|w|, average its aligned J-block upper
bound over the J possible offsets. The fitting windows are counted once.
The *total* uncovered length across all offsets is J(J-1), giving

    F(w) <= (E F(U_J)/J + delta B')|w| + 2JB'.

The reverse inequality holds for superadditive F. The stated 2JB' follows from this total uncovered length. Expected sub/superadditive rates are the
infimum/supremum of the block rates. Choosing J, delta and K in that order
gives W(y)>W(x). Some actual edge on the displayed segment increases W.

These consequences apply to the stated W>=L sandwich. They do not assert
that every class-free proper weak value has a positive linear word rate.

## 2. Domain envelopes and their rates

Every H_b is monotone, additively homogeneous and nonexpansive in sup norm.
G_b is monotone and satisfies, for x>=0 and a>=0,

    G_b(x+a1)<=G_b(x)+a1.

Hence max G_w(0) is a nonnegative subadditive upper envelope for p_0,
up to max p(1). Since H_b<=G_b on nonnegative inputs, induction gives
H_w(0)<=G_w(p(1)); min H_w(0) is a superadditive lower envelope. Its
possibly negative coordinates cause no problem: use monotonicity of H
on the whole real space when comparing the two trajectories.

When both row types occur for both bits, put

    R_b={i:op_bi=max},       S_b={i:op_bi=min}.

Define A by retaining only transitions from the previous R set into the
next R set, with max. Define D similarly on the S sets, with min. At the
first letter allow any one of the three incoming domains [d], R_0,R_1
for A, or [d], S_0,S_1 for D, initialized to zero. D^+ is D with floors.

For any nonempty word, final coordinates in any one such run differ by
at most 2B. Changing the incoming domain changes the first-step vector
by at most 2B, and nonexpansiveness preserves that bound thereafter.
Thus the largest output over domains and final coordinates minus the
smallest is at most 4B, not necessarily B.

Let a^+,a^- be these largest and smallest outputs for A; define d^+,d^-
for D. Cutting at a word boundary and comparing a vector with its minimum
and maximum constant vectors proves

    a^+(uv)<=a^+(u)+a^+(v),     a^-(uv)>=a^-(u)+a^-(v),
    a^+-a^-<=4B,

and the same statements for d. The maximum-domain envelope for D^+ is
subadditive by the upper translation inequality. This proves the
domain-choice assertions, including at cuts with different last bits.

Under independent fair input, A and D have deterministic common
coordinate rates lambda_M and lambda_m. No general nonlinear ergodic
claim is needed: apply the strong law to disjoint J-blocks in the upper
and lower inequalities, then let J grow. The expected upper and lower
rates agree because their gap is at most 4B. The same bounds show that
the scalar value of a substring from k+1 to N differs by at most 4B from
the difference of the scalar prefix values at N and k. In particular,

    A_[k+1,N] = lambda_M(N-k)+o(N),
    D_[k+1,N] = lambda_m(N-k)+o(N),

uniformly in k<=N along almost every fair random prefix. Uniformity uses
sup_(k<=N)|r_k|=o(N) when r_k=o(k), not a claim about every random window.

## 3. The floor lemma

Suppose H and G=max(0,H) on the matching domains have sublinear spreads,
and every coordinate of the H trajectory h_N has rate gamma. Then the
G trajectory g_N has rate max(gamma,0).

The lower bound follows from g>=h and g>=0. For the upper bound let k be
the last time before N with min g_k<=B. If k=N, the result follows from
the spread bound. Otherwise max g_(k+1)<=2B+spread(g_k), and every floor
after k+1 is inactive. Topical comparison with h_(k+1) gives

    max g_N <= 2B+spread(g_k)+max h_N-min h_(k+1)
            = gamma(N-k-1)+o(N)
            <= max(gamma,0)N+o(N).

If there is no such k, all floors are inactive from the fixed initial
state, and the same conclusion follows directly. Applied to D,D^+,
whose spreads are bounded, this gives the D^+ rate max(lambda_m,0).

## 4. Reset and large-spread lemmas

A min row of H(x) lies in [min x-B,min x+B], and a max row lies in
[max x-B,max x+B]. Every one-step spread increases by at most 2B.
If one bit has only one row type, its output spread is at most 2B;
the same holds after flooring. On fair random prefixes the longest run
without that bit is O(log N) almost surely, so both H and G have
sublinear spreads. Their H upper/lower expected rates agree, by bounded
convergence and the spread estimate. The block strong-law argument in
section 2 gives a common H prefix rate gamma. Section 3 gives the G rate
max(gamma,0), and section 1 excludes the value.

Now suppose both row types occur for every bit. If a state u is an
output of one complete step and spread(u)>4B, its minimum occurs in a
former min row and maximum in a former max row. Every former max row is
at least max u-2B, and every former min row is at most min u+2B.
Consequently a subsequent minimum is attained among former min rows:
the candidate using a coordinate equal to min u costs at most min u+B,
whereas every former max-row candidate costs at least max u-3B. The
analogous statement holds for maxima. This is the reason 4B suffices;
it is not true that *every* weighted min-row value is <=min u+2B.

The same reasoning holds for floored states. During a large-spread
excursion, the maximum is >4B, so the maximum-row update is positive
and its floor is inactive. The minimum-row update may retain its floor.

The local evidence checks these implications on a fixed finite sample:
7,574 applicable image states, and 13,500 domain-envelope comparisons.
Those tests are interface checks, not the proof of their quantifiers.

## 5. Separated rates: lambda_M>lambda_m

For all inputs, max-row coordinates of H and G dominate A. Min-row
coordinates of H are bounded above by D, and those of G by D^+.
These assertions follow by induction, since maximum over all arguments
dominates maximum over a subset, with the reverse direction for minimum.

Thus the H spread is at least
(lambda_M-lambda_m)N-o(N). It eventually exceeds 4B permanently.
Section 4 then makes its min rows exactly a D run from a fixed finite
state, so min H_N/N ->lambda_m.

If the readout on digit 1 is a min row, its upper envelope is the
maximum-domain envelope of D^+, of rate max(lambda_m,0). The lower
envelope min H has rate lambda_m. The sandwich is therefore impossible.

If the readout on digit 1 is a max row, its lower envelope a^- has rate
lambda_M. It remains to bound the whole floored maximum from above.
Let P_N and Q_N be the maxima over current max and min rows of G.
The preceding domination gives

    Q_N <= max(lambda_m,0)N+o(N).

The max rows evolve by A, with additional inputs at time s bounded by
max(0,Q_(s-1)+B). Expanding a max-plus recurrence by its last injected
input, and using the bounded-defect prefix differences of A, gives

    P_N <= max_(0<=s<=N)
             {max(lambda_m,0)s+lambda_M(N-s)} + o(N)
         <= max(lambda_M,0)N+o(N).

All prefix errors here are uniformly o(N), as in section 2. The initial
input contributes just another term with fixed size. The lower bound
P_N>=A_N and nonnegativity give the reverse asymptotic bound. Therefore
max G_N/N ->max(lambda_M,0), and the sandwich again excludes W.

## 6. Nonseparated rates: lambda_M<=lambda_m

Consider H or G at time N. If its spread is <=4B, there is nothing to
prove. Otherwise let k be the last time its spread was <=4B. At k+1 the
spread is <=6B. If no such k exists, use the fixed initial spread in
place of this constant.

Throughout the remaining large-spread excursion, the high cluster is
an unfloored A run, by section 4. The low cluster is D for H and D^+
for G. **For G it suffices that D^+ dominates D**; no delicate difference
of reflected random walks is needed. Subtracting the low lower bound
from the high upper bound yields, for both systems,

    spread_N <= 6B+8B
                 +(lambda_M-lambda_m)(N-k-1)+o(N) = o(N).

The constants can be enlarged for the initial-state case. The error is
uniform in k by bounded defect. Since the coefficient is nonpositive,
the conclusion is valid even when the floor activates repeatedly.

For H, sublinear spread, bounded increments, expected sub/superadditivity
and the disjoint-block strong law give one common prefix rate gamma,
exactly as in the reset case. Section 3 gives the G rate max(gamma,0).
The sandwich excludes W in this final case. This proves the claim.

## 7. Scope and controls

Missing counter arguments and constants inside minimum rows are outside the
stated theorem. Its arithmetic witnesses are separate finite trajectories
of actual positive integers, with their actual leading digits; they do not
form a proved divergent orbit. No typical-Collatz-orbit assertion is used.

Weak proper values can be constant on bounded cycles. The native cycles
5->7->10->5 for 3x-1 and 1->3->8->4->2->1 for 5x+1 are therefore allowed.
The expanding-segment identity here uses the exact +1 term in 3x+1; it
does not establish an exclusion for a generalized map or divergence from
any finite growing prefix.
