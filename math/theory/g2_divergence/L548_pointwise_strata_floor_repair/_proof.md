---
name: theory/g2_divergence/L548_pointwise_strata_floor_repair/_proof
desc: |
  Proof of L548: the signed affine fold and suffix pin, NPT and the
  realized-cycle exception theorem, BTF, expanding K-TAIL transport,
  the DIV run-fraction fence, and the F1 coset-segment identity.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T00:00:00Z
---

# theory/g2_divergence/L548_pointwise_strata_floor_repair/_proof

[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|..]]

***

The proof is algebraic except for the explicitly finite
\(2{,}000{,}000\)-census.  All congruences with rational denominators are in
\(\mathbb Z_3\); every denominator displayed below is a 3-adic unit.

## 1. The signed fold and the suffix pin

Fix \(\sigma\in\{+1,-1\}\).  For
\(w=(a_1,\ldots,a_\tau)\), let \(A_i=\sum_{h\le i}a_h\), with
\(A_0=0\).  Iterating the formal steps gives
\[
 \Phi_w^\sigma(x)
 =\frac{3^\tau x+c_w^\sigma}{2^{A_\tau}},
 \qquad
 c_w^\sigma
 =\sigma\sum_{i=1}^{\tau}3^{\tau-i}2^{A_{i-1}}.                    \tag{1}
\]
For words \(u,s\) in time order, direct composition yields
\[
 A_{us}=A_u+A_s,\qquad
 c_{us}^\sigma=3^{|s|}c_u^\sigma+2^{A_u}c_s^\sigma.                \tag{2}
\]
Since \(\gamma_w^\sigma=\Phi_w^\sigma(0)=c_w^\sigma2^{-A_w}\) in
\(\mathbb Z_3\), (2) implies the suffix pin
\[
 \gamma_{us}^\sigma
 =3^{|s|}c_u^\sigma2^{-A_u-A_s}+c_s^\sigma2^{-A_s}
 \equiv\gamma_s^\sigma\pmod {3^{|s|}}.                             \tag{3}
\]
No restriction on the exponent alphabet was used.

## 2. NPT

Let \(P\) have length \(p\), budget \(A_P\), carry \(c_P^\sigma\), and
\[
 D_P=2^{A_P}-3^p,\qquad x_P^*=\frac{c_P^\sigma}{D_P}.
\]
The denominator \(D_P\) is nonzero and prime to \(3\), so
\(x_P^*\in\mathbb Z_3\).  The affine map \(\Phi_P^\sigma\) has fixed
point \(x_P^*\) and multiplier \(3^p2^{-A_P}\).  Therefore
\[
\begin{aligned}
 \gamma_{P^m}^\sigma-x_P^*
 &=\Phi_{P^m}^\sigma(0)-\Phi_{P^m}^\sigma(x_P^*)\\
 &=-\bigl(3^p2^{-A_P}\bigr)^m x_P^*
 \equiv0\pmod {3^{pm}}.                                           \tag{4}
\end{aligned}
\]
If \(w\) has suffix \(P^m\), (3)-(4) show that every integer
\(y\equiv\gamma_w^\sigma\pmod {3^{pm}}\) satisfies
\[
 D_Py-c_P^\sigma=k3^{pm}\qquad(k\in\mathbb Z).                    \tag{5}
\]
When \(k=0\), \(y=x_P^*\).  When \(k\ne0\), the triangle inequality
gives
\[
 |D_P|y=|D_Py|
 \ge |D_Py-c_P^\sigma|-|c_P^\sigma|
 \ge3^{pm}-|c_P^\sigma|,                                         \tag{6}
\]
which, together with \(y\ne x_P^*\), is alternative (F).  The alternatives
are disjoint and exhaustive.
For \(\sigma=+1\), \(c_P^\sigma>0\), so (6) is exactly the repaired
source formula with \(c_P\) in place of \(|c_P|\); the absolute value is what
makes the signed statement correct.

## 3. The exception is exactly a realized cycle

One implication is immediate: if a positive odd integer follows \(P\)
exactly and returns to itself, the affine formula says that it is
\(x_P^*\in\mathbb Z_{>0}\).

Conversely suppose \(x_P^*\in\mathbb Z_{>0}\), and write
\[
 x_0=x_P^*,\quad x_i=\Phi_{(a_1,\ldots,a_i)}^\sigma(x_0)
 \quad(1\le i\le p).
\]
Then \(x_p=x_0\).  Forward evaluation puts every \(x_i\) in
\(\mathbb Z[1/2]\).  Backward induction from the integer \(x_p\), using
\[
 x_{i-1}=\frac{2^{a_i}x_i-\sigma}{3},                              \tag{7}
\]
puts every \(x_i\) in \(\mathbb Z[1/3]\).  Hence
\[
 x_i\in\mathbb Z[1/2]\cap\mathbb Z[1/3]=\mathbb Z.                 \tag{8}
\]
All \(x_i\) are positive: after (8) they are integers, \(x_0>0\), and
\(3x+\sigma\ge2\) for every positive integer \(x\) and either sign, so
forward induction preserves positivity.

If some \(x_{i-1}\) were even, then \(3x_{i-1}+\sigma\) would be odd,
whereas
\[
 3x_{i-1}+\sigma=2^{a_i}x_i
\]
is even because \(a_i\ge1\); contradiction.  Thus every \(x_i\) is odd.
The last display then implies
\[
 a_i=v_2(3x_{i-1}+\sigma)
\]
because \(x_i\) is odd.  The formal word is therefore an exact positive
Syracuse cycle.  This proves the any-alphabet classification for both signs,
without a census hypothesis.

The two repaired-wording witnesses now have their correct places.  For
\(\sigma=-1\),
\[
 17\to25\to37\to55\to41\to61\to91\to17
\]
is an exact cycle with word \((1,1,1,2,1,1,4)\), so NPT must and does put it
in alternative (E).  For \(\sigma=+1\), the word \(P=(2)\) has
\(x_P^*=1\) and \(3^1-2^2<0\); \(1\) follows \(P^m\) for every \(m\), but
this is a contracting exception and is not in K-TAIL's expanding stratum.

## 4. Completeness of the bounded census

For each odd \(s<2{,}000{,}000\), `evidence/main.py` iterates the exact
signed odd map until either the value falls below \(s\), or a value repeats.
If \(s\) is the least member of a cycle, the first event is impossible, so
the second event finds that cycle.  Conversely every repetition returned by
the program is checked step-by-step and is a cycle.  Thus the enumeration is
complete for cycles whose least odd member is below the stated bound; it does
not assume that the other members stay below the bound.

The full run terminated for every candidate without reaching its 10,000-step
guard: the largest completed path lengths were \(141\) for \(3n+1\) and
\(150\) for \(3n-1\).  It returned
\[
\begin{array}{c|c}
\sigma&\text{cycles}\\ \hline
+1&(1),\\
-1&(1),\ (5,7),\ (17,25,37,55,41,61,91).
\end{array}
\]
The program separately reconstructs every exponent word.  Only the first
plus cycle and the first two minus cycles use the alphabet \(\{1,2\}\),
giving the scoped finite sets in the statement.  This is a finite
computer-assisted clause with Python exact integers as its assumed arithmetic
base; it is not used to prove the general classification in Section 3.

## 5. BTF

Fix a pivot \(k\).  Abbreviate \(D_k=D_{P_k}\),
\(c_k=c_{P_k}^\sigma\), and let the outer suffix after \(R_k\) have
length \(N_{k+1}\), budget \(F_k\), and carry \(c_{\rm out}\).  Then
\[
 W_k
 =\frac{3^{N_{k+1}}c_k+D_kc_{\rm out}}{D_k2^{F_k}}.                \tag{9}
\]
It follows immediately that
\[
 U_k=|D_k|2^{F_k}W_k
 =\operatorname{sgn}(D_k)
   \bigl(3^{N_{k+1}}c_k+D_kc_{\rm out}\bigr)\in\mathbb Z.          \tag{10}
\]

The repeated map \(\Phi_{P_k^{m_k}}^\sigma\) differs from its fixed point
\(x_{P_k}^*\) by multiplication by
\((3^{|P_k|}2^{-A_{P_k}})^{m_k}\).  Applying the outer affine map adds
another factor \(3^{N_{k+1}}2^{-F_k}\).  Therefore the end class of
the suffix beginning at \(R_k\) satisfies
\[
 \gamma_{R_k\cdots R_s}^\sigma-W_k\equiv0\pmod {3^{N_k}}.          \tag{11}
\]
The suffix pin (3) transfers (11) to every word with that suffix and every
\(y\equiv\gamma_w^\sigma\pmod {3^{N_k}}\).  Multiplying by the
3-adic unit \(V_k=|D_k|2^{F_k}\) gives
\[
 V_ky-U_k=h3^{N_k}\qquad(h\in\mathbb Z).                           \tag{12}
\]
If \(h=0\), \(V_ky=U_k\).  If \(h\ne0\), then
\[
 V_ky\ge |h|3^{N_k}-|U_k|\ge3^{N_k}-|U_k|,                        \tag{13}
\]
which is the BTF floor.

Suppose now that \(y\) is an actual follower's end value.  The outer affine
map is injective, so \(y=W_k\) holds exactly when the actual value just after
the \(k\)-th run equals \(x_{P_k}^*\).  The repeated period map is also
injective and fixes \(x_{P_k}^*\), so this is equivalent to entering the run
at \(x_{P_k}^*\).  An actual orbit value is a positive integer; Section 3
then identifies the exception as a realized cycle.  Finally, (9)-(10) contain
the one-period data \(D_k,c_k\) but not \(m_k\).  Repetition changes only the
depth \(N_k\), proving the stated repetition-free feature.

The numerical BTF floor is sign-blind.  Indeed (1) gives
\(c_w^-=-c_w^+\), and the signed maps satisfy
\(\Phi_w^-(x)=-\Phi_w^+(-x)\).  Hence \(x_{P_k}^{*,-}=-x_{P_k}^{*,+}\),
\(W_k^-=-W_k^+\), and \(U_k^-=-U_k^+\), while \(V_k\) is unchanged.
Thus \(|U_k|\) and the floor (13) agree across the two signs; only the
positive-integral equality cases separate them.

## 6. K-RUN and K-TAIL

Specialize to \(\sigma=+1\), and let \(P\) have length \(\ell\), budget
\(\alpha\), and carry \(c_P>0\).  Assume
\[
 v=3^\ell-2^\alpha>0.                                              \tag{14}
\]
Concatenation (2), followed by induction, gives the exact run identity
\[
 c_{P^k}=c_P\,\frac{3^{\ell k}-2^{\alpha k}}{v}.                   \tag{15}
\]
Consequently the end class of a \(P^k\)-suffix satisfies
\[
 v\gamma_{P^k}+c_P\equiv0\pmod {3^{\ell k}}.                       \tag{16}
\]
If \(x_{\rm mid}\) is an actual positive value after such a run, (16) and
the suffix pin imply
\[
 v x_{\rm mid}+c_P\equiv0\pmod {3^{\ell k}}.
\]
Both terms are positive by (14) and the \(+1\)-carry formula (1).  Hence
\[
 v x_{\rm mid}+c_P\ge3^{\ell k}.                                  \tag{17}
\]
This strict positivity is the sign-site.

Let the remaining tail \(u\) have length \(t\), budget \(A_u\), and carry
\(c_u\).  Since
\[
 2^{A_u}y=3^t x_{\rm mid}+c_u,
\]
direct substitution yields the transport identity
\[
\begin{aligned}
 W&=v2^{A_u}y+3^tc_P-vc_u\\
  &=3^t(vx_{\rm mid}+c_P).                                        \tag{18}
\end{aligned}
\]
By (17), (18) is a positive multiple of \(3^{\ell k+t}\), and
\[
 v2^{A_u}y\ge3^{\ell k+t}-3^tc_P+vc_u.                            \tag{19}
\]
Division by the positive \(v2^{A_u}\) proves K-TAIL.  If expansion were
removed, \(v\) could be negative and (17) would fail; \(P=(2)\), \(y=1\)
is the explicit regression witness.

## 7. Corollary DIV

For a plus-map word \(w=(a_1,\ldots,a_n)\), put \(A=A_w\), \(c=c_w\),
and
\[
 Q_w=c+2^A-3^n.
\]
Shifting \(x\) to \(x+1\) in each odd step gives the exact formula
\[
 Q_w
 =\sum_{i=1}^n3^{n-i}(2^{a_i}-2)2^{A_{i-1}}\ge0,                  \tag{20}
\]
and for every actual follower \(x_0\) with end value \(x_n\),
\[
 2^A(x_n+1)=3^n(x_0+1)+Q_w.                                      \tag{21}
\]
Taking logarithms and rearranging (21) gives the exact shifted slack
identity
\[
\begin{aligned}
 A+1-\log_2x_0
 &=n\log_23+1-\log_2(x_n+1)+\epsilon_w,\\
 \epsilon_w
 &=\log_2\left(1+\frac{Q_w}{3^n(x_0+1)}\right)
   +\log_2\left(1+\frac1{x_0}\right).                             \tag{22}
\end{aligned}
\]

For \(w=qP^ku\), write \(\Lambda=\ell k+t\).  If
\(3^{\ell k}>c_P\), (19), after discarding its nonnegative
\(vc_u\)-term, gives
\[
 \log_2x_n
 \ge\Lambda\log_23-A_u-\log_2v
    +\log_2(1-c_P3^{-\ell k}).                                    \tag{23}
\]
Since \(x_n+1>x_n\), substituting (23) into (22), using
\[
 A=A_q+\alpha k+A_u,\qquad n=|q|+\Lambda,
\]
and canceling \(A_u+1\) yields
\[
 A_q+\alpha k
 \le\log_2x_0+(\log_23)|q|+\log_2v+\epsilon_w+r_k,                 \tag{24}
\]
where \(r_k=-\log_2(1-c_P3^{-\ell k})\).  This is (DIV).  Notice that
the arbitrary tail budget cancels exactly.

For completeness, suppose \(A_i\le i\log_23+c_0\) for every prefix.
Dividing (20) by \(3^n\), each summand is at most
\[
 (2^{a_i}-2)2^{A_{i-1}}3^{-i}
 <2^{A_i}3^{-i}\le2^{c_0}.
\]
Thus \(Q_w/3^n\le n2^{c_0}\).  Since \(x_0+1\ge2\), (22) gives
\[
 \epsilon_w\le\log_2(1+n2^{c_0-1})+1.                             \tag{25}
\]
On the alphabet \(\{1,2\}\), only \(a_i=2\) contributes to (20), and
its normalized summand is
\[
 2\cdot2^{A_{i-1}}3^{-i}
 =2^{-1}\,2^{A_i}3^{-i}\le2^{c_0-1}.
\]
This sharpens (25) to
\[
 \epsilon_w\le\log_2(1+n2^{c_0-2})+1.                             \tag{26}
\]

Finally take \(u\) empty and fix \(P\).  Since \(A_q\ge|q|\), (24)
implies
\[
 \alpha k\le(\log_23-1)|q|+O(\log n).                             \tag{27}
\]
Here \(\log_2v\) is constant, \(\epsilon_w=O(\log n)\) by (25), and
\(r_k=o(1)\) when \(k\to\infty\); if \(k\) stays bounded, the desired
run fraction is already zero.  With \(n=|q|+\ell k\) and
\(\alpha\ge\ell\), division by \(n\) and passage to a limsup give
\[
 \limsup\frac{\ell k}{n}
 \le\frac{\log_23-1}{1+\log_23-1}
 =\frac{\log_23-1}{\log_23}.                                     \tag{28}
\]
If \(\alpha\ge3\ell/2\), the same calculation gives
\[
 \limsup\frac{\ell k}{n}
 \le
 \frac{\frac23(\log_23-1)}
      {1+\frac23(\log_23-1)}.                                    \tag{29}
\]
The fixed-period and uniform-subcriticality quantifiers are essential in
(27)-(29); no uniform statement over periods whose \(v\) grows with \(n\) is
claimed.

## 8. F1: the identity weld

Still on the plus map, put \(G=(1,2)\) and \(F=(2)\).  From (1)-(2), for
every word \(u\),
\[
 \gamma_{uG}+5=\frac98(\gamma_u+5),\qquad
 \gamma_{uF}+5=\frac34(\gamma_u+5)+\frac32.                       \tag{30}
\]
Let \(w=G^{k_1}FG^{k_2}\), \(g=k_1+k_2\), and
\(\tau=2g+1\).  Starting from \(\gamma_{\varnothing}=0\), (30) gives
\[
 \gamma_w+5
 =5\left(\frac98\right)^g\frac34
  +\frac32\left(\frac98\right)^{k_2}.                             \tag{31}
\]
The first term of (31) has a factor \(3^{2g+1}=3^\tau\).  Reduction
modulo \(3^\tau\) therefore yields
\[
 \gamma_w+5
 \equiv3^{2k_2+1}2^{-(3k_2+1)}\pmod {3^\tau}.                     \tag{32}
\]

Set \(e=2k_2+1\), \(d=3k_2+1\), and
\[
 M=\operatorname{rep}_{3^{2k_1}}(2^{-d}).
\]
Factoring \(3^e\) in (32) shows that
\[
 R:=3^eM
\]
is the least positive representative of the shifted class
\(\gamma_w+5\) modulo \(3^\tau\).  Moreover \(M\ne1\): otherwise
\(2^d\equiv1\pmod9\), but \(2\) has order \(6\) modulo \(9\), while
\(d=3k_2+1\not\equiv0\pmod6\).  Hence \(R\ge6\).

Let \(m(w)=\operatorname{rep}_{3^\tau}(\gamma_w)\).  Both
\(m(w)+5\) and \(R\) represent the same class.  The possible
one-modulus wrap cannot occur: \(R\ge6\) rules out
\(m(w)+5=R+3^\tau\), because \(m(w)+5\le3^\tau+4\); positivity rules
out the opposite wrap.  Therefore
\[
 m(w)+5=3^{2k_2+1}M.                                               \tag{33}
\]
Taking logarithms of (33), and using
\(\tau-(2k_2+1)=2k_1\), proves the deficiency formula.

Finally
\[
 2^{-(3k_2+1)}=2^{-1}8^{-k_2},
\]
and \(2^{-1}=4\cdot8^{-1}\), so every such point lies in
\(4\langle8\rangle\) modulo \(3^{2k_1}\).  Dividing (33) by
\(3^{2k_2+1}\) pointwise and taking a minimum over any finite index
segment proves
\[
 \min_{k_2\in I}
 \frac{m(G^{k_1}FG^{k_2})+5}{3^{2k_2+1}}
 =
 \min_{k_2\in I}
 \operatorname{rep}_{3^{2k_1}}(2^{-1}8^{-k_2}).                   \tag{34}
\]
Equation (34) is the promised identity of objects.  It gives no lower bound
for either side.

## 9. Scope and evidence

Sections 1-3 and 5-8 are quantified proofs; the finite census is isolated in
Section 4.  The default evidence run additionally checks the signed affine
algebra, 24,188 NPT representatives, 263,949 period words in the fixed-point
search, 15,607 BTF cases, 2,500 K-TAIL/DIV followers, and 3,080 F1 points,
plus the subcritical SI-window bounds on 2,406 general-alphabet and 124,708
\(\{1,2\}\)-alphabet words, using exact arithmetic except for a redundant
80-digit check of the logarithmic form of DIV.  These computations test the
proof's seams but are not substituted for the quantified deductions.

The separate \(g=49152\) falsify-tail computation attached to the historical
source row is absent by design.  No part of NPT, BTF, K-TAIL, DIV, or F1 uses
it, and this filing makes no assertion about it.
