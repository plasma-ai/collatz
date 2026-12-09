---
name: theory/models_computation/source_elimination/L10016_haar_affine_absorption/_proof
desc: "Finite accessibility, a weighted event-clock Lyapunov function, and exact periodic parameter densities prove the stated Haar result."
tags: []
sources: []
created: "2026-10-28T20:15:00Z"
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10016_haar_affine_absorption/_proof

***

## Statement and process

Let T(x)=x/2 for even x and (3x+1)/2 for odd x, on Z_2. Fix integers e,c and
put u=3^max(-e,0), v=3^max(e,0). Choose x with Haar distribution and set
z=(v*x+c)/u. Follow both native orbits synchronously, always retaining the
normalized affine relation

    u_t*z_t=v_t*x_t+c_t,
    u_t=3^max(-e_t,0), v_t=3^max(e_t,0).

Then with probability one a finite clock has (e_t,c_t)=(0,0).
Consequently the merger is formal: the two affine expressions in the original
x have the same coefficient and constant. No assertion is made for a specified
integer x. Conditioning on any finite source-parity prefix preserves the result.

The identical result holds with 3x-1 instead of 3x+1, by replacing c by -c.

The finite parity-vector bijection supplies a direct construction without any
assumption of randomness about an integer: for Haar x, the source parities p_t
are independent fair bits. Indeed, a fixed word of length m has exactly one
initial residue modulo 2^m: reconstruct it backwards using E inverse y->2y
or O inverse y->(2y-1)/3, the latter division being by a 2-adic unit.
On that cylinder T^m is an affine bijection onto Z_2 and sends conditioned
Haar measure to Haar measure. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) This also justifies fresh fair bits after a
finite stopping-time prefix. At a current state, donor parity is
q=p xor (c mod 2), and the exact uncancelled update is

    U=u*3^p, V=v*3^q,
    C=(3^(p+q)*c+u*3^p*q-v*3^q*p)/2.

Cancel the common power of 3. The result has e'=e+q-p. The transition is an
integer transition for every integer pair (e,c), including states not initially
drawn from the power bank. Future p's remain independent fair bits conditional
on the state and on every finite stopping-time prefix.

## 1. Every state has a finite control word leading to absorption

This is accessibility, not a permission to choose an actual original's bits.

First reduce |e|. While e is nonzero and c is even and nonzero, choose p=0;
this halves c and leaves e unchanged. If c=0 while e is nonzero, choose p=1
once, producing (3^max(-e,0)-3^max(e,0))/2, which is nonzero, and continue
halving. Once c is odd:

    e>0: choose p=1, giving e'=e-1, c'=(c-3^(e-1))/2;
    e<0: choose p=0, giving e'=e+1, c'=(c+3^(-e-1))/2.

Each such finite block reduces |e| by one, so eventually e=0.

At e=0, a nonzero even c can again be halved by p=0. For positive odd c,
choose p=0, giving e=1 and c_1=(3c+1)/2. Halve this positive integer with
p=0 until it is odd, then choose p=1. The return to e=0 has

    0 <= c_new <= (3c-1)/4 < c.

For negative odd c, choose p=1 to reach e=-1 and c_1=(3c-1)/2; halve until
odd and choose p=0. The return satisfies

    0 <= |c_new| <= (3|c|-1)/4 < |c|.

Thus a finite word reaches (0,0). The same argument applies to every state in
any finite set, so that finite set has a common finite upper bound on the word
length and a common strictly positive probability of absorption under fair bits.

## 2. A uniform square-root carry drift

Use the symmetric normalization

    w=c/(u+v), W=sqrt(abs(w)).

Cancellation of a common factor of 3 leaves w unchanged. The transition is
w'=A*w+B, where |B|<=1/2. If c is even, the two values of A are 1/2 and 3/2.
If c is odd, they are

    A_0=3(u+v)/(2(u+3v)),
    A_1=3(u+v)/(2(3u+v)).

For the odd case put s=(u+v)^2/((u+3v)(3u+v)). Then s<=1/3,
A_0+A_1=6s and A_0*A_1=9s/4. Hence

    (sqrt(A_0)+sqrt(A_1))^2=6s+3sqrt(s)<=2+sqrt(3).

Both parity cases therefore have

    E[W' | e,c] <= lambda W+b,
    lambda=(sqrt(1/2)+sqrt(3/2))/2 < 31/32,
    b=1/sqrt(2) < 1.                                      (1)

The bound uses sqrt(|a+b|)<=sqrt(|a|)+sqrt(|b|).
For the stated rational comparison, lambda^2=(2+sqrt(3))/4<15/16<961/1024.

This drift alone does not justify simultaneous visits of small e and small W.
The next two steps address that missing stopping-time issue.

## 3. Holding times before a parity disagreement

An event is a clock with c odd, equivalently p!=q. Between events e is fixed.
For a fixed e!=0 let

    s_e=v2(v-u)=v2(3^|e|-1).

At a fresh starting state, the first n source and donor parities agree iff
x=z modulo 2^n, by the finite parity-vector bijection. This is the congruence

    (v-u)*x+c=0 modulo 2^n.

The fraction of the 2^n source residues solving it is either zero or
2^(min(s_e,n)-n). If tau is the first clock with c odd, this yields

    P(tau>=n)<=min(1,2^(s_e-n)),
    E tau<=s_e+1.                                         (2)

In particular tau is finite almost surely. The bound is uniform in c.
Here s_e=1 for odd e and s_e=2+v2(e) for nonzero even e.

For e=0 and c!=0, c changes at each even-c step to c/2 or 3c/2, so the
holding time is exactly v2(c). During that holding period W has no additive
term: its expected value at the end is lambda^v2(c) times its starting value.
Thus it does not increase in expectation. The remaining case (0,0) is absorbed.

These statements apply after a stopping time, since the unused source parity
bits are again independent fair bits. They establish infinitely many event
clocks off absorption. They also establish that the event-clock exponent e is
an ordinary simple symmetric random walk, stopped if absorption occurs.

## 4. Carry drift for the event-clock chain

Observe a nonabsorbed state immediately before an event, so c is odd. Take its
one event step, then wait to the next event or absorption. The next exponent is
e+1 or e-1, each with probability 1/2. Write W_next for W at that next
observation, setting it to zero at absorption.

For a fixed nonzero exponent during a holding period, (1) also gives
E[W_{k+1}|past]<=W_k+b. Applying this at the bounded stopping time tau wedge m
and then Fatou's lemma, using (2), gives

    E W_tau <= W_start+b E tau <= W_start+b(s_e+1).

The zero-exponent holding period has no expected increase, as proved above.
Combining with the initial event step, and bounding s_(e+1) and s_(e-1), gives

    E[W_next | e,c] <= lambda W+log2(|e|+2)+4
                    <= lambda W+|e|+5.                    (3)

This is a conditional bound. No independence between the return clock and the
carry, or between the new e and W_next, is used.

## 5. A proper Lyapunov function gives joint recurrence

For the event-clock chain set L=256, n=|e| and

    V(e,c)=log(L+n)+W/(L+n)^4.

Every sublevel set of V is finite: it first bounds |e| and then |c|.
Let

    r=((L+1)/L)^4 < 2,
    delta=1-(31/32)*r
         =2202371041/137438953472 > 0.

For adjacent e values, the weight (L+|e|)^(-4) increases by at most the
factor r. Thus (3), without a conditional-independence assumption, implies

    E[ W_next/(L+|e_next|)^4 ]-W/(L+n)^4
        <= -delta*W/(L+n)^4 + r*(n+5)/(L+n)^4.             (4)

For n>=1, the exact simple-random-walk calculation is

    E[log(L+|e_next|)]-log(L+n)
       = (1/2)log(1-(L+n)^(-2))
       <= -1/(2(L+n)^2).

Since n+5<=L+n and r<2, (4) yields

    E[V_next]-V <= -1/(4(L+n)^2)-delta*W/(L+n)^4 < 0

for every n>=1. At n=0, use log(1+1/L)<=1/L to obtain

    E[V_next]-V <= 1/L+(10-delta*W)/L^4.

Consequently V is a supermartingale outside the finite set

    K={(e,c): e=0, W<=(L^3+10)/delta},

with the absorbing state adjoined. K need not be enumerated.

For completeness, the recurrence consequence does not assume irreducibility.
Stop the nonnegative supermartingale on first hitting K. If K were avoided
forever, supermartingale convergence would make V bounded along that path.
The path would then stay eventually in one finite sublevel set. But Step 1
gives, from every state in that finite set, a finite positive-probability word
to absorption in K. Taking a common finite length and probability shows that
the probability of staying in that finite set forever while avoiding K is
zero. A countable union over finite sublevels proves that K is hit almost
surely from every state.

After every failed absorption attempt from K, the same argument returns to K
almost surely. Step 1 and finiteness of K give a common positive probability
of absorption in a bounded number of original clocks from K. Repeated trials
using the Markov property prove eventual absorption with probability one.
This proves the theorem. Only the proof, not the finite tests, warrants its
unbounded conclusion.

## 6. Application to the priced L5511 family

For a fixed offset d, the initial state for source Y-10 and donor 3^d Y-1 is

    e=d,
    c=10*3^d-1 if d>=0, and c=10-3^(-d) if d<0.

On Y in 9+16Z_2, the first four source parities are OOOO. Thereafter the
source parity bits are independent fair bits. For d=1 the state after those
four fixed steps is (-2,46), so the theorem applies in particular to that
single donor. Merger by clock t depends on Y modulo 2^t, without any extra
precision depending on d.

For A_j=121033243190+125524238436*j, the map j -> 3^A_j maps Z_2
bijectively, with scaled isometry, onto 9+16Z_2. At each t>=4 the merger
event is periodic in j with period 2^(t-4), and its natural density equals
its relative Haar measure. The densities of these increasing finite-clock
events tend to one. Their union therefore has natural density one.

For every j>=0, B=A_j+1 satisfies 1<=B<N_j-1, where N_j=3(A_j-2)/2.
The positive donor head 2^B-1 has rank 2^B<R_j. Every formal merger is an
actual merger of this prescribed original with this same originally priced
donor, at the source and donor's respective head clocks. Thus a natural-density
one set of parameters j has an unconditional finite affordable-merger
certificate. Under the original induction hypothesis H(R_j), those originals
terminate. No reset of R and no future-bit choice enters this application.

The exceptional set can still contain a specified nonnegative integer j.
The proof does not produce a rate in j, a finite bound on all witness clocks,
or pointwise exclusion of positive originals from that exceptional set.

## Controls and verification scope

The square-root drift also holds for 3x-1, whose distinct positive cycles
show why Haar absorption does not force a prescribed positive integer to
merge. For 5x+1 the same-parity factors are 1/2 and 5/2 and their mean
logarithm is positive; the contraction used here is unavailable.

The executable evidence tests the native transition, finite holding-word
counts, the accessibility controller and the rational drift constants.
The argument above, rather than those finite tests, supplies the unbounded
conclusion. There is no independently examined quantitative rate.
