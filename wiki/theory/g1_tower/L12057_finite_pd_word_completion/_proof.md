---
name: theory/g1_tower/L12057_finite_pd_word_completion/_proof
desc: "Every finite complete word satisfying the local checkpoint inequalities has a positive convergent realization with those checkpoints globally pd."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L12057_finite_pd_word_completion/_proof

***

This is a complete elementary author argument. A pd anchor means a
pd time that begins a maximal consecutive odd run. Other pd times inside
that run are allowed. The statement concerns only finite words and never
identifies their different positive sources.

Write y=x+1. During an odd shortcut step y changes to 3y/2; during an
even step it changes to (y+1)/2. Therefore each prescribed gap has

    2^(G_i+d_(i+1)) m_(i+1)=3^(d_i+o_i) m_i+A_i,
    A_i=sum_(even positions t)2^t3^(later odd letters).

All A_i are positive and odd. Telescoping gives

    2^N m_j=3^S M+T,

with T positive and odd as defined in the statement.

For a>=1, 2 generates the units modulo 3^a. To see this directly,
v3(4^(3^b)-1)=b+1 follows by induction from the expansion of
(1+3^(b+1)u)^3 for 3 not dividing u. Thus 4 has order 3^(a-1), while
2 has order two modulo three, giving order 2*3^(a-1) modulo 3^a.

The number 3^d T-2^N is a unit modulo 3^(S+d). Choose k with

    2^(N+k) = 3^d T-2^N mod 3^(S+d).

Such k form one class modulo P=2*3^(S+d-1). Reduction modulo three
shows k is odd; reduction modulo 3^d gives 2^k=-1 modulo 3^d.
For any sufficiently large k in that class, put

    m_j=(2^k+1)/3^d,
    M=[2^N(2^k+1)-3^d T]/3^(S+d).

These are positive odd integers and satisfy the full endpoint identity.
Increasing k by P produces infinitely many distinct positive M.

It remains to check that endpoint arithmetic realizes the entire word,
not only its total coefficients. At every cut let N_i,S_i,T_i denote
the corresponding prefix quantities. Reducing the full identity modulo
2^N_i gives 3^S_i M+T_i=0 modulo 2^N_i. Thus each m_i is an integer.
The suffix identity

    2^(N-N_i)m_j=3^(S-S_i)m_i+T_suffix

has odd T_suffix for i<j, so m_i is odd. Positivity also follows from
m_i=(3^S_i M+T_i)/2^N_i.

Starting at x_i=2^d_i m_i-1, exactly d_i consecutive odd steps lead to
3^d_i m_i-1, an even integer. The ordinary shortcut parity word w_i
has affine numerator 3^o_i z+c_i with
c_i=A_i-2^G_i+3^o_i. Every length-G_i parity word has one input residue
modulo 2^G_i: induction removes its first letter, dividing by two and
inverting the odd coefficient three when needed. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The displayed gap
identity gives exactly that residue for z=3^d_i m_i-1. Hence its letters
are w_i, not merely a word with the same total counts. Its output is
2^d_(i+1)m_(i+1)-1. Since m_(i+1) is odd, the prescribed terminal depth
is exact. This checks every shallow letter and every joining bank.

At the last anchor x_j=2^d m_j-1, d odd steps yield 2^k, followed by
k halvings to 1. The last anchor dominates the score 3depth-2time at
all later times: it decreases by five per step in the odd run, has depth
zero throughout the halving tail before 1, and the subsequent 1,2 cycle
has still smaller scores.

Finally compare a preceding anchor with its successor. In time measured
from its exit, the successor's relative score is Q_i. Every point in its
gap has relative score strictly less than Q_i by hypothesis. The
anchor's score exceeds the successor's by 5d_i-Q_i>=0. Backward induction
therefore certifies every prescribed anchor as a global suffix maximum,
with no other maximal odd-run pd anchor between them. The exits have
relative score zero<Q_i, so they are non-pd. Inside the initial odd run,
the pd depths are precisely the integers at least ceil(Q_i/5).

The source has logarithmic size of order k, which can be enormous compared
with N. This construction gives no small-source estimate, no infinite
ordinary-integer realization, and no counterexample to an inequality
charging log2 M. The evidence finds k by ternary digit lifting without
expanding huge powers; a small instance is expanded and replayed.
