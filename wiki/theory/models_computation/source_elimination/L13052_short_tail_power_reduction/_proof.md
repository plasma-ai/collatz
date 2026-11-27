---
name: theory/models_computation/source_elimination/L13052_short_tail_power_reduction/_proof
title: "Short original-bank mergers reduce to pure powers — proof"
desc: "Short native tails force every affordable odd donor into an effective pure-power burst, with equal tail clocks and a strict exponent interval."
tags: []
sources: []
created: "2026-10-30T04:28:42Z"
updated: 2026-10-30T04:31:44Z
---

# Short original-bank mergers reduce to pure powers — proof

***

Verification record: author-recorded, tier 0. The displayed argument and
executable obligations have no independent review or formal verification.

Let n,N be positive integers with n<2^N. Let q<n be positive odd and write
its unique maximal initial odd burst as

    q=2^b*c-1, b>=1, c positive odd,
    Y=3^b*c-1 after b O letters.

Suppose native words F,G give F(S_N)=G(Y), where S_N=3^N-1, their lengths
are r,s, and L=max(r,s) satisfies 5L<=N. Then L cannot be zero, c=3^e
for some integer e>=0, r=s, and

    N-3L < B=b+e < N.

The cheaper pure-power original q'=2^B-1<=q has the same burst exit Y,
so it supplies exactly the same merger and its full original price. Thus an
extra nonpower cofactor cannot repair this short-tail language, even if the
cofactor was selected from the actual source rather than fixed in advance.

Proof. Positivity gives, for every native positive orbit,

    (x+1)/2 <= T(x)+1 <= (3/2)*(x+1).

Since 2^b*c=q+1<=n<2^N, equality at the meeting implies

    3^N/2^r <= F(S_N)+1 = G(Y)+1 <= (3/2)^s*3^b*c,
    (3/2)^(N-b) < 2^r*(3/2)^s <= 3^L.

If L=0 this is impossible. If N-b>=3L, then the left side is at least
(27/8)^L>3^L, also impossible. Therefore b>N-3L>=2L.

Write F(x)=(3^a*x+A_F)/2^r and G(x)=(3^d*x+A_G)/2^s. An E extension leaves the affine constant unchanged, and an O extension
at length r replaces A by 3A+2^r. Induction therefore gives 0<=A_F<=3^r-2^r and the analogous bound for G;
hence |A_F-3^a|<=3^r and |A_G-3^d|<=3^s. Clearing the merger gives

    3^b*(2^s*3^(N+a-b)-2^r*c*3^d)
      =2^r*(A_G-3^d)-2^s*(A_F-3^a).

The absolute value on the right is at most 2*6^L. If the integer bracket
were nonzero, the left side would have absolute value at least
3^b>=3*9^L>2*6^L. Thus the bracket is zero. Oddness of c gives r=s by
2-adic valuations, and then c=3^(N+a-b-d). Since c is a positive integer,
the exponent e is nonnegative. Finally

    2^B <= 2^b*3^e = q+1 <= n < 2^N,

so B<N. Also B>=b>N-3L. The new original q' reaches 3^B-1=Y after B
native O letters. This completes the reduction.

There is a separate possible loophole: a donor could meet before completing
its initial odd burst. It is excluded at the short source cuts relevant here.
For 0<=j<b, its state has shifted value

    T^j(q)+1=3^j*2^(b-j)*c < (3/2)^j*2^N.

For a native source word of length r>0 from S_N, let
D_F=A_F+2^r-3^a. The first letter is E, so 0<D_F<3^r, and

    F(S_N)+1=(3^(N+a)+D_F)/2^r.

An equality with the mid-burst donor forces 3^j|D_F because j<b<N,
so j<r. The size inequality forces (3/2)^(N-j)<2^r. If 3r<=N, then
N-j>2r and (3/2)^(N-j)>(9/4)^r>2^r, a contradiction. At r=0 the
source is even while each pre-exit donor is odd. Thus no mid-burst donor
pays a source cut r<=N/3. Even originals can first be reduced to their
smaller odd part; at r<=N/5 the source exceeds n, so their initial halvings
cannot meet it either.


The proof uses the whole ordinary inequality q+1<=n<2^N and the unique
maximal initial burst of a positive odd integer. It is not a theorem about
arbitrary words, rational sources or all positive source cuts. The native
3x-1 and 5x+1 control cycles are not excluded: their shifted odd rules do
not give the 3x+1 bulk identity used here. No convergence conclusion follows.

The short evidence group checks every binary word through length nine,
all 131043 odd originals in the declared N=5,...,17 panels, their initial
bursts and ten short mergers. The infinite theorem is the argument above.
