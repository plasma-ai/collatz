---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/moving_windows
desc: Moving reciprocal supports retain the original clock; paid small images exist but their immediate source polynomial captures the original root.
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/moving_windows

Keep one original integer bank \(M>0\) and all complete prefix identities
\[
2^{N_i}m_i=3^{S_i}M+B_i,\qquad Q_i=B_i/3^{S_i}.
\]
For a selected support \(a=i_0<\cdots<i_k=b\), put
\[
t_a=2^{N_a}/3^{S_a},\quad
q_j=(Q_{i_j}-Q_a)/t_a,\quad n_j=N_{i_j}-N_a.
\]
Then \(M+Q_{i_j}=t_a(m_a+q_j)\) and
\[
R(M)=\sum_j\frac{c_j}{M+Q_{i_j}}
=\frac{3^{S_a}}{2^{N_a}}\sum_j\frac{c_j}{m_a+q_j}.       \tag{1}
\]
Translation and scaling preserve every prescribed moment-vanishing space
and its primitive integral residue directions. The local bank is a
coordinate of this same orbit, not a freely chosen source.

## Scope of the minimum-sign bound

If the residues kill \(r\) moments and have exactly \(r\) sign changes,
the sign-switch interpolation bound becomes
\[
|R(M)|\ge
\frac{3^{S_a}}{2^{N_a}m_a}
2^{\sum_{j=1}^{r-1}n_j}
\left(\frac{q_1}{m_a+q_1}\right)^r.                       \tag{2}
\]
The \(n_j\) refer to surviving support, including when it is sparse.
The first-pole bound follows from
\(v_2(c_0)\ge\sum_{j=1}^{r-1}n_j\); the sign-switch interpolation
uses a positive factor for every change. Neither the prefactor
\(1/(M+Q_a)\) nor the displayed ratio stays fixed as \(a\) moves.
Thus the fixed-earliest obstruction does not give a uniform moving bound.

At maximal moment order the primitive barycentric image has
\[
v_2(R(M))=-N_b,
\]
not the restarted order \(-(N_b-N_a)\). In integer pole coordinates
the change from local to original poles multiplies every pole difference
by \(2^{N_a}\), and every \(k\)-fold product and its LCM by
\(2^{kN_a}\). The primitive residue vector is unchanged; (1) restores
the original clock.

For arbitrary residues, put
\[
w_j=v_3(m_{i_j}),\quad z_j=m_{i_j}/3^{w_j},\quad
e_j=S_{i_j}-w_j,\quad e_*=\min_j e_j,
\]
\[
L=\operatorname{lcm}_j z_j,\quad
\ell=3^{e_*}/2^{N_b},\quad
Z_j=2^{N_b-N_{i_j}}3^{e_j-e_*}L/z_j.
\]
Then
\[
R(M)=\ell(Z\cdot c)/L,\qquad
D_{\rm out}(c)=L/\gcd(L,Z\cdot c).
\]
The local normalization has the same \(L,Z\), with
\(\ell_{\rm local}=t_a\ell\). The reduced outside denominator is invariant.
This retains every prime outside two and three, not just a binary clearing.

## A formal H1 family with decreasing paid images

Take unit even gaps and \(d_0=6,\ d_{i+1}=\lfloor3d_i/2\rfloor\).
The complete rows have \(A_i=1,\ D_i=d_i,\ K_i=d_{i+1}+1\).
The formal word is \(O^{d_0}EO^{d_1}E\cdots\).

If \(c_i\) is anchor time, the next anchor's score minus the current
score is \(3d_{i+1}-5d_i-2<0\). Every anchor is therefore formally pd.
The greatest score after its even exit is the next anchor's score; exit
clearance is \(3d_{i+1}-2\). The least pd depth in that run is
\(\lceil(3d_{i+1}-2)/5\rceil\), which tends to infinity. This is the
full positional H1 condition on a formal schedule.

Whenever a finite prefix has an ordinary positive odd realization prime
to three, adjacent banks are prime to three and mutually coprime, since
\[
2^{d_{a+1}+1}m_{a+1}=3^{d_a}m_a+1.
\]
For primitive residues \((1,-1)\),
\[
R_a-R_{a+1}=\frac{3^{S_a}}{2^{N_{a+1}}m_am_{a+1}},\quad
D_{\rm out}=m_am_{a+1},\quad
J_a:=D_{\rm out}(R_a-R_{a+1})
=\frac{3^{S_a}}{2^{N_{a+1}}}>0.                          \tag{3}
\]
Their paid images satisfy
\[
\frac{J_{a+1}}{J_a}
=\frac{3^{d_a}}{2^{d_{a+2}+1}}
\le\tfrac12(3/4)^{d_a}<1
\]
and tend to zero, because \(d_{a+2}\ge2d_a\).

This is not an infinite integer realization. It shows that positional H1
and depth mass alone cannot force a paid-image lower bound. Arithmetic
information from one ordinary source remains available; in particular,
concentrated schedules already meet the separate fixed-term obstruction.
The paid image has negative valuation \(-N_{a+1}\), so it is not an
integer with high positive dyadic precision.

## One exact finite witness

Depths \((6,9,13,19)\), three gaps \(E\), and
\[
M=28772546942615
\]
give the exact prefix data
\[
\begin{aligned}
N&=(0,10,24,44),\quad S=(0,6,15,28),\\
B&=(0,1,20707,33030423577),\\
m&=(28772546942615,\ 20483580782389,\\
&\qquad24608051790757,\ 37415678935237).
\end{aligned}
\]
All 50 ordinary letters, including the final odd run, have the required
parity. The successive pairs have
\[
\begin{array}{c|r|c}
\text{pair}&D_{\rm out}&J\\ \hline
0,1&589364789614133991585607235&1/1024\\
1,2&504061016753183302578578473&729/16777216\\
2,3&920726965024647820878204409&14348907/17592186044416.
\end{array}
\]
The actual future of this integer is not asserted to continue the formal
schedule, or to make these anchors globally pd. Different finite realizers
cannot be assembled into one ordinary infinite orbit.

## The original source root and its failed positive repair

Write \(m_i(X)=(3^{S_i}X+B_i)/2^{N_i}\). On each adjacent unit row,
\[
m_{a+1}m_a(X)-m_am_{a+1}(X)=J_a(X-M).                    \tag{4}
\]
After full clearing and content division its primitive polynomial is
\(X-M\). Making \(J_a\) small changes neither this root nor its
inadmissibility in the nonzero polynomial consumer.

For a local primitive polynomial \(G\) of degree \(d>0\), the polynomial
whose original-source cost must be measured is
\[
\widetilde G_a(X)=
2^{dN_a}G\!\left(\frac{3^{S_a}X+B_a}{2^{N_a}}\right),\quad
h_a=\operatorname{cont}(\widetilde G_a),\quad
G_a=\widetilde G_a/h_a.
\]
If \(G(m_a)\ne0\), then exactly
\[
\frac{v_2(G_a(M))-\log_2\|G_a\|_1}{d}
=\frac{dN_a+v_2(G(m_a))-\log_2\|\widetilde G_a\|_1
              +\log_2\operatorname{out}_2(h_a)}d.        \tag{5}
\]
The full residue multiplier remains additional when using a reciprocal
consumer, as in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights|positive weighted prefix powers]].

The local guard \(G(Y)=(Y-m_a)^2+1\) gives
\[
\widetilde G_a(X)=3^{2S_a}(X-M)^2+2^{2N_a}.
\]
It is primitive: no odd prime divides the leading coefficient and constant
term together, and the leading coefficient is odd. Its source value is
\(2^{2N_a}\), while its norm is
\(3^{2S_a}(M+1)^2+2^{2N_a}\). Its precision-to-norm ratio is at most
one. Thus moving the support and then adding a centered positive guard
does not repair (4).

## Controls and remaining gap

The source-seven guard remains \(9(u-7)/4096=9(M-1)/512\), zero at
its actual bank \(M=1\). In local coordinates its factor becomes
\(t_a(Y-m_a)\), not \(Y-1\).

The signed ternary cycle has bank \(-1\), clocks \(N_a=3a,S_a=2a\),
and \(Q_a=1-(8/9)^a\). The algebraic normalization holds; the
positive-bank inequality does not. Negation gives the positive \(3x-1\)
cycle \(5\to7\to10\to5\), where the \(x-1\) chart has negative tolls.

For \(5x+1\), the cycle \(1\to3\to8\to4\to2\to1\) has bank one in
the affine coordinate \(z=3x+1\), reset \(32=25+7\), and reciprocal image
\(R_a=(25/32)^a\). Its outside-cleared adjacent differences are
\((7/32)(25/32)^a\to0\). Its depths are bounded, so it is not H1;
it confirms that a small moving reciprocal image alone is no
all-orbits contradiction.

The useful next operation is a moving nonroot numerator with the exact
pullback (5), full content and full residue lift assessed together.
Moving itself survives its first test; bare affine cancellation and
centered positive padding fail exactly. No whole-H1 source estimate or
strictly weaker keystone is asserted.
