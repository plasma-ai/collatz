---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/analytic_details
desc: |
  Complete two-cut carry identities, complex convergence, a universal
  critical scaling limit on one source, and the exact loss of low binary
  digits in the normal-family repair. Full-H2 exclusion remains open.
tags: []
sources: []
created: 2026-10-21T21:48:11Z
updated: 2026-10-21T21:48:11Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/analytic_details

The attempted theorem is that Div, H2_V, NT and (F) on one positive
integer source force a critical carry property incompatible with the
positive residue below. The deciding test is whether the proposed
analytic compactness retains an additional H2 constraint after its source,
terminal and insertion terms have been paid. The calculations here show
why the proposed passages do not do so. They do not exclude that orbit.
All new arguments are author-recorded work of Plasma AI.

## Objects and the complete two-cut relation

Fix n>=1 and T(x)=(3x+1)/2 for odd x, x/2 for even x. Write
x_t=T^t(n), y_t=x_t+1, d_t=v_2(y_t), epsilon_t=x_t mod 2, and
O_N=sum_(t<N) epsilon_t. Div means x_t tends to infinity. A cut a is
qualified at V when d_a<=V and

\[
 d_{a+s}\le d_a+\lfloor2s/3\rfloor\quad(s\ge0).                 \tag{1}
\]

H2_V asserts cofinally many such cuts, for one fixed integer V>=0. The sum
(F) is the sum of 1/x_t over times with epsilon_t=1, assumed finite. NT says that
for every fixed tail base r and fixed width W, only finitely many N>=1
satisfy 3^(O_(r+N)-O_r)<=2^(N+W). No density of qualified cuts is assumed.
A qualified height record means a qualified state larger than all earlier
qualified states, not necessarily larger than every earlier state.

Let P_y(z) be the ordinary finite binary polynomial of y. Set P_t=P_(y_t).
Normalize the coefficients of (1+z)^epsilon_t P_t+(1-epsilon_t), from
bottom to top, by replacing 2z^i with z^(i+1). Let C_t record all these
carries, including the even insertion's bottom carry and the new top
positions. The normalized integer is 2y_(t+1), so uniqueness of binary
expansion proves

\[
 zP_{t+1}=(1+z)^{\epsilon_t}P_t+(1-\epsilon_t)+(z-2)C_t.       \tag{2}
\]

In fact every coefficient of C_t is 0 or 1: the raw coefficients are
at most two, and an incoming carry is at most one. On an even step
C_t(0)=1; on an odd step C_t(0)=0. This proof retains every carry.

Take two actual qualified cuts a<b on this same orbit. Put
m=b-a, q=O_b-O_a and

\[
\begin{split}
 R_{a,b}(z)&=(1+z)^q/z^m,\\
 B_{a,b}(z)&=\sum_{\substack{a\le t<b\\\epsilon_t=0}}
       \frac{z^{t-a}}{(1+z)^{O_{t+1}-O_a}},\\
 K_{a,b}(z)&=\sum_{a\le t<b}
       \frac{z^{t-a}C_t(z)}{(1+z)^{O_{t+1}-O_a}}.
\end{split}
\]

Multiplying (2) by z^(t-a)/(1+z)^(O_(t+1)-O_a) telescopes to

\[
 \frac{P_b}{R_{a,b}}=P_a+B_{a,b}-(2-z)K_{a,b}.                \tag{3}
\]

This is a rational identity on C minus {0,-1}, in particular throughout
U={z: |z-2|<1/2}. Its cleared form is a polynomial identity. The source
P_a, terminal P_b, even insertions, upper carries and all q,m factors
are present. Define R_N=R_(0,N), B_N=B_(0,N), K_N=K_(0,N) and
E_N=P_N/R_N. Multiplication of (3) by z^a/(1+z)^O_a gives

\[
 E_b=E_a+(B_b-B_a)-(2-z)(K_b-K_a).                            \tag{4}
\]

Thus the relation is exactly two global identities subtracted. Neither
qualification nor any part of (1) was used. It supplies no additional
functional equation at two qualified cuts.

## What Div and (F) already supply

The x-coordinate recursion gives the exact product

\[
 \frac{x_N}{R_N(2)}
 =n\prod_{\substack{t<N\\\epsilon_t=1}}
       \left(1+\frac1{3x_t}\right)\longrightarrow L,
 \qquad 0<L<\infty.                                        \tag{5}
\]

Convergence follows from (F) and log(1+u)<=u. Div then forces
R_N(2) to infinity. In the y coordinate, (2) at 2 gives

\[
 L_N:=\frac{y_N}{R_N(2)}=y_0+B_N(2)\longrightarrow L.         \tag{6}
\]

In particular B(2)<infinity, L_N is bounded away from zero, and eventually
N<2O_N, since 3^O_N/2^N>1. Constants involving L and the finite initial
segment belong to this one source; they are not uniform in n. For any
fixed r, R_(r,r+N)(2) tends to infinity, so NT also follows directly
under these conditional assumptions. It remains part of the stated target.

For real 1<r<2, put alpha=log_2 r. Binary expansion gives

\[
 y^\alpha\le P_y(r)\le\frac r{r-1}y^\alpha.                 \tag{7}
\]

The lower bound follows from subadditivity of u^alpha; the upper bound
is a geometric sum ending at the highest binary digit. Define

\[
 \delta(z)=\log|1+z|-(\log_2|z|)\log3,
 \qquad
 \mathcal D=\{z:1<|z|<2,\ \delta(z)>0\}.                    \tag{8}
\]

Use the component containing (1,2). This is a printed complex domain,
not a claim about a neighborhood of 2. Indeed delta(r)>0 for 1<r<2:
with r=2^alpha, log(1+2^alpha)-alpha log3 is strictly convex, vanishes
at alpha=1 and has negative derivative there, hence is positive below 1.

Let H be a compact subset of this component. Put r=|z| and
beta=log_2 r. Equations (6)--(7) give, uniformly on H,

\[
 |E_N(z)|\le\frac r{r-1}L_N^\beta
                 \exp(-\delta(z)O_N).                     \tag{9}
\]

For carry convergence, use positivity in (2) evaluated at r:

\[
 (2-r)C_t(r)\le(1+r)^{\epsilon_t}P_t(r)+(1-\epsilon_t).
\]

After multiplication by r^t/|1+z|^(O_(t+1)), its first term is bounded
by a fixed multiple of the right side of (9) with N=t. Its second
term has the same exponential bound because R_t(2)^(-beta) is bounded.
The factors (2-r)^(-1), r/(r-1) and |1+z|^(-1) are bounded on H.
Since O_t>=t/2 eventually, a geometric majorant is summable. The same
argument applies to the even insertion terms. Thus B_N and K_N converge
absolutely and uniformly on H to holomorphic B,K, and E_N tends to zero.
The holomorphic-limit step follows, for example, by passing the uniform
limits through Cauchy's integral formula on smaller closed disks. Hence

\[
 (2-z)K(z)=P_0(z)+B(z)\qquad(z\in\mathcal D).                \tag{10}
\]

This proves complex convergence, with its hypotheses checked, but uses
no H2. On the real interval each insertion weight r^t/(1+r)^O_t is
increasing in r: its logarithmic derivative is t/r-O_t/(1+r)>=0.
Equation (6) supplies a summable majorant at 2. Therefore

\[
 \lim_{r\uparrow2}(2-r)K(r)=y_0+B(2)=L>0.                  \tag{11}
\]

For a fixed cut a the shifted terminal tends to zero in D, but the
shifted residue is R_a(2)L. The exact critical insertion tail is
R_a(2)(B(2)-B_a(2)); it must not be replaced by a cut-independent small
quantity. Division by y_a makes the residue L/L_a, tending to 1 along
cofinal cuts. It does not make the residue vanish.

## First analytic inference: normality through the critical point

The proposed inference was to use the locally bounded holomorphic-family
version of Montel, followed by uniqueness of analytic continuation:
E_a tends to zero on (1,2), so a normal family through 2 would have zero
limit at 2. The exact version used is Lebl, *Guide to Cultivating Complex
Analysis*, version 1.9, Definition 6.2.1 and Theorem 6.2.2, page 154;
the pointwise-to-compact convergence formulation is Exercise 6.2.3
(Vitali), page 155, in the [author's text](https://www.jirka.org/ca/ca.pdf).
The theorem and its Cauchy-estimate/Arzela--Ascoli proof were read; the
Vitali formulation was read as a statement and follows here from Montel
and the identity theorem. No boundary extension is part of either theorem.

Here are the hypotheses on any connected open subdomain of U containing 2.
Each E_a is holomorphic there, and its pointwise limit is zero on an
interior real interval below 2. The required local bound on the whole
neighborhood is absent. More strongly, conditional on Div+(F), it cannot
hold along any cofinal cut sequence: Montel would give a locally uniform
subsequence, the identity theorem would make its limit zero, whereas
E_a(2)=L_a tends to L>0. This is a conditional obstruction to that inference,
not a refutation of H2 exclusion. Proving that H2 supplies this bound would
already prove the missing exclusion; the telescope has not supplied it.

The same issue affects (2-z)K_a(z). It is zero at z=2 for every finite a,
but its fixed-real-z limit tends to L as z approaches 2. Normality through
2 would again contradict the identity theorem. Polynomial finiteness at
each cut and bounds on compact subsets of D do not check this hypothesis.

## Repair by removing the exponential factor

There is a genuine normal-family repair. On U, use the logarithm real
on positive arguments and define

\[
 \alpha(z)=\frac{\operatorname{Log}z}{\log2},\qquad
 \phi(z)=\operatorname{Log}(1+z)-\alpha(z)\log3,
 \qquad H_y(z)=\frac{P_y(z)}{y^{\alpha(z)}}.
\]

Every H_y is holomorphic. For r=|z|>1,

\[
 |H_y(z)|\le\frac r{r-1},\qquad H_y(2)=1.                   \tag{12}
\]

These constants are uniform over all positive y, and in particular over
all qualified cuts of the fixed source. Montel's hypotheses now hold.
Cauchy's estimate on a slightly larger compact subset of U also gives
uniform derivative bounds. The exact factorization is

\[
 E_N(z)=L_N^{\alpha(z)}H_{y_N}(z)\exp(-O_N\phi(z)).           \tag{13}
\]

Thus removing the exponential produces the locally bounded family
L_N^alpha H_(y_N); every subsequential limit has value L at 2.
Restoring the removed factor restores the critical transition. H2 was
unnecessary for this compactness, and compactness supplies no zero value.

This can be made quantitative. Put

\[
 \kappa=\frac{\log_2 3-2/3}{2}>0,\qquad q_N=O_N,
 \qquad z_N(u)=2-u/q_N.                                    \tag{14}
\]

The following limits hold locally uniformly for complex u, meaning on
each fixed compact u-set once q_N is large enough:

\[
\begin{split}
 E_N(z_N(u))&\longrightarrow Le^{-\kappa u},\\
 (2-z_N(u))K_N(z_N(u))&\longrightarrow L(1-e^{-\kappa u}),\\
 \frac{K_N(z_N(u))}{q_N}
   &\longrightarrow L\frac{1-e^{-\kappa u}}u.               \tag{15}
\end{split}
\]

The final quotient has its removable value L*kappa at u=0. These are
conditional theorems under Div+(F), valid along every cofinal sequence
of cuts. No selected subsequence distribution is used.

To prove them, phi(2)=0 and phi'(2)=-kappa. Therefore
q_N phi(z_N(u))=kappa*u+O(1/q_N), uniformly on compact u-sets.
The derivative bound in (12) gives H_(y_N)(z_N(u))=1+O(1/q_N), uniformly
in y_N. Equation (6) deals with L_N^alpha and proves the first limit.

For the insertion term, on a compact u-set the analytic logarithm of
w_t(z_N(u))/w_t(2), for even t<N, has magnitude at most
C|u|(t+O_t)/q_N. Since N<2q_N eventually, these ratios are uniformly
bounded. Every fixed t ratio tends to 1. Split the sum at a fixed T;
the head converges uniformly, and the tail is at most a fixed multiple
of B(2)-B_T(2). This proves B_N(z_N(u)) tends locally uniformly to B(2),
without any rate of convergence for that summable tail. Substitution
in the finite identity proves the second limit. Division by u preserves
locally uniform convergence of functions vanishing at zero, by the
integral of their derivatives on [0,u], or by Cauchy's formula. This
proves the third limit, including zero.

For two moving qualified cuts a_j<b_j, with a_j tending to infinity,
pass to a subsequence with O_(a_j)/O_(b_j) tending to theta in [0,1].
Use z_j(u)=2-u/O_(b_j). The same proof, with every absolute-cut factor
retained in (4), gives

\[
 \frac{(K_{b_j}-K_{a_j})(z_j(u))}{O_{b_j}}
 \longrightarrow L\frac{e^{-\kappa\theta u}-e^{-\kappa u}}u. \tag{16}
\]

In particular the value at u=0 is L*kappa*(1-theta). The interval's
insertion sum tends to zero in this scaling, bounded by a fixed multiple
of B(2)-B_(a_j)(2). Its source and terminal terms tend to the two
exponentials in (16). The full future cone does not alter this conclusion.

There is also an exact explanation of the missing terminal tail. For
real 1<r<2, subtract the finite identity from (10):

\[
 (2-r)(K(r)-K_N(r))=B(r)-B_N(r)+E_N(r).                     \tag{17}
\]

At r_N=2-u/O_N with fixed real u>0, its limit is L exp(-kappa*u).
Consequently making the finite prefix's critical contribution small by
taking u small puts almost all of the residue in the omitted future.
The tail is source-dependent but exactly priced; no exchange of the cut
and critical limits removes it.

## Repair by applying the full cone to the carries

There is a direct all-future consequence of (1), rather than a change
of analytic vocabulary. On an even step y_t is odd; adding one carries
through its initial string of ones. Since y_(t+1)=(y_t+1)/2,

\[
 C_t(z)=1+z+\cdots+z^{d_{t+1}}\qquad(\epsilon_t=0).          \tag{18}
\]

For a qualified a and every even step t=a+s, the full cone therefore
gives deg(C_t)<=V+floor(2(s+1)/3). This uses every future inequality,
not just its first hop. For real 1<r<2 its direct majorant in the
shifted sum is

\[
 \frac{r^s C_{a+s}(r)}{(1+r)^{O_{a+s}-O_a}}
 \le \frac{r^{V+5/3}}{r-1}
    \frac{r^{5s/3}}{(1+r)^{O_{a+s}-O_a}}.                   \tag{19}
\]

For fixed a, Div+(F) eventually gives
O_(a+s)-O_a>=(log2/log3)*s. The resulting exponential majorant has
rate (5/3)log r-(log2/log3)log(1+r), tending to (2/3)log2>0 as r
approaches 2. It is not a summable majorant there. This failure does
not prove the carry sum grows at that rate: it identifies exactly
what the direct cone estimate fails to bound. It also leaves odd-step
upper carries untreated. The least occupied digit alone gives no bound
on their highest positions.

Any fixed bottom strip is already harmless without H2. The odd-point
sum (F) implies finiteness of the full reciprocal sum: in each string
of even states ending at an odd u the reciprocals total less than 1/u;
the initial string is finite. Equation (6) then gives
sum_t R_t(2)^(-1)<infinity. Write C_t^[J] for the terms of C_t in
degrees at most J. Since each coefficient is at most one,

\[
 \sum_t\frac{2^t C_t^{[J]}(2)}{3^{O_{t+1}}}
 \le (2^{J+1}-1)\sum_t R_t(2)^{-1}<\infty.                 \tag{20}
\]

For 1<=r<=2 the same summand is at most 3/2 times its value at 2:
r^t/(1+r)^O_t increases with r, and the additional odd-step denominator
costs at most 3/2. Thus the bottom strip's residue is zero. The positive
residue in (11) is carried by positions escaping every fixed J. The
full-cone degree bound (19) is a tested attempt to control that escape;
it does not do so. Replacing it by a bound on all upper carries would
require new arithmetic, not more finite samples of (19).

## Repair by an integral positive-coefficient series

An arithmetic power-series repair does produce a useful controlled
family, but not the required theorem hypothesis. Set u=z/(1+z) and
write e_t=t-O_t for the number of even steps before t. Then

\[
 \mathcal A(u):=K\!\left(\frac u{1-u}\right)
 =\sum_{t,i}c_{t,i}\,
       \frac{u^{t+i}}{(1-u)^{e_t+i-\epsilon_t}}.             \tag{20a}
\]

Each exponent in the denominator of a nonzero term is nonnegative.
This is immediate on even steps. On odd steps the first possible
carry has i>=2, since y_t is even and the lowest occupied raw digit
cannot carry. Thus the Taylor coefficients a_m of A are nonnegative
integers, and each coefficient receives only finitely many contributions.
This verifies integrality; it is not legitimate to dismiss this series
merely because its original presentation had denominators.

Under Div+(F), the radius of A is exactly 2/3. Indeed for real
0<u<2/3 the displayed positive sum is K(r) at r=u/(1-u)<2 and is
finite. For r<1 this follows from C_t(r)<=1/(1-r) and geometric decay
in t; at r=1, C_t(1)=O(t+log(n+1)) and O_t>=t/2 eventually suffice;
for 1<r<2 it was proved above. Expanding each denominator and summing
nonnegative terms proves convergence of the Taylor series at every such
u, and hence absolute convergence throughout |u|<2/3. Equation (11)
gives

\[
 \lim_{u\uparrow2/3}(2/3-u)\mathcal A(u)=L/9>0,              \tag{20b}
\]

so the radius cannot be larger. This also supplies a complex convergence
disk after the change of variables, not a passage through its endpoint.
The displayed limit is only radial; no meromorphic continuation or pole
in a punctured neighborhood of 2/3 has been established for A.

The exact Pólya--Carlson hypothesis tested here is radius **one** with
integer coefficients, as recalled by Bell--Lagarias Theorem 2.2
(arXiv:1408.6884v1, file page 6; statement checked against the print,
proof not imported). Rescaling to radius one gives A(2v/3), whose
coefficients are a_m*(2/3)^m. They cannot all be integers, even after
removing a finite prefix. Otherwise every nonzero a_m in the tail would
be at least 3^m, whereas the radius just proved gives
limsup a_m^(1/m)=3/2. The divergence in (20b) ensures infinitely many
nonzero terms.
No radius-one integral series has been supplied by this normalization.

Positive first-order radial blow-up is compatible with integer coefficients
and continuation beyond the critical circle. The integer-coefficient series
sum_(m>=0) floor((3/2)^m)*u^m equals
1/(1-3u/2)-sum_(m>=0) frac((3/2)^m)*u^m. Its second term is holomorphic
on |u|<1, while the first has a pole at 2/3. It has radius 2/3 and
meromorphic continuation beyond that circle. Thus positive integer
coefficients and this order of radial blow-up are compatible with a
meromorphic example.
No claim is made that this comparison series is an orbit or a carry series.
The attempted arithmetic inference fails at an exact theorem hypothesis;
H2 has supplied neither a different radius nor the missing integrality.

## Repair by keeping the least significant digits

The normalization (12) suppresses low digits. For any J>=0 and compact
subset of U, let r=|z|. Their entire contribution is bounded by

\[
 \left|\frac{\sum_{i=0}^J b_i z^i}{y^{\alpha(z)}}\right|
 \le \frac{r^{J+1}}{(r-1)y^{\log_2 r}}.                    \tag{21}
\]

In particular a bounded-depth occupied bit has vanishing contribution
as y tends to infinity. At a fixed future lag s, (1) bounds d_(a+s)
by V+floor(2s/3), and y_(a+s)>=2^(-s)y_a, so the same statement holds
uniformly along the qualified cuts at that lag. This proves loss of each
fixed finite future observation, not loss of the whole unbounded cone.
Summing over lags that grow with log(y_a) would need a new estimate.

That growing window is explicit. If y_a=2^d_a*m_a with m_a odd and
ell_a its binary length, every branch satisfies y_(t+1)<=(3/2)y_t.
Consequently

\[
 2^{3d_{a+s}-2s}\le y_a^3(27/32)^s.
\]

Since m_a<2^ell_a and 2*27^5<32^5, all s>=15*ell_a satisfy
the pd inequality automatically. Qualification is therefore exactly
decided on the finite window 0<=s<15*ell_a. This is the finite-verifier
interface of
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825 at tier 0]],
re-derived here. The window has unbounded
length as the qualified cuts diverge at bounded depth. It cannot be
replaced by a uniform finite lag in (21).

Without normalization, the binary polynomials are locally bounded on
|z|<1 by 1/(1-|z|). Passing to a diagonal subsequence of qualified cuts
retains the digits of y_(a+s), for every fixed s, in functions G_s on
that disk. Their lowest occupied degrees satisfy (1): pass each finite
inequality to the stabilized digits. Equivalently they are the binary
expansions of a 2-adic orbit, whose finite depths and branches are
preserved. The coefficientwise limit of (2) gives a complete local carry
identity on the disk. This keeps the whole cone, but loses the positive
integer source and gives no continuation through |z|=1 or toward 2.

The natural-boundary comparison must be made on the right object.
Bell--Lagarias, arXiv:1408.6884v1, Theorem 2.2 on file page 6 recalls
Pólya--Carlson: an integer-coefficient series of radius exactly 1 either
has that circle as a natural boundary or is rational. Its statement was
checked against the print; its proof is not imported here. Their
[[../library/bell_lagarias_2014_genfun_natural_boundaries/_index|inverse-orbit theorems concern different generating functions]].
For a nonpolynomial G_s the coefficients are 0 or 1 and its radius is
indeed 1. This dichotomy does not select the rational alternative or
give equality between a continuation's value and the limit of P_(a+s)(2).
For the carry series, (20a)--(20b) already locate the failure of the
radius-one integral-series test. No natural-boundary theorem about K
follows from this comparison.

## Actual full-cone controls for the failed continuation

For M>=1 choose k>=2 arbitrarily large with
11*2^k+19 divisible by 27^M. Such k form a nonempty arithmetic progression:
2 has order 2*3^(r-1) modulo 3^r, as follows by successively cubing
4=1+3 and checking the 3-adic valuation. Put A=11*2^k+19 and

\[
 Y_j=\frac{16^{M-j}A/27^{M-j}-8}{11}\quad(0\le j\le M).
                                                                    \tag{22}
\]

All Y_j are integers, since 16=27 modulo 11 and A=8 modulo 11.
For j<M, Y_j=8 modulo 16, and
Y_(j+1)=(27Y_j+8)/16; also Y_M=2^k+1. The source n=Y_0-1 realizes
(1110)^M, with carrier depths 3,2,1,0 in each block. It then reaches
x=2^k, halves to 1 and follows the 1,2 cycle. Thus all future depths
are at most 3. Every block start and its successor are full-future pd,
since their depths are 3 and 2, the latter is followed by depth 1,
and every depth is at most 3 from lag two onward. Before the last block,
the depth-one point is not pd: the depth-three state two steps later
has score 9-4>3. The depth-zero point is not pd because the next score
is 9-2>0. The first two states in each block are therefore consecutive
qualified states through the interior blocks. They are qualified height
records since Y_(j+1)>3Y_j/2. These are actual qualified cuts on one
orbit for each chosen pair (M,k), not formal prefix controls.

Even at a qualified starting cut, upper odd carries are not confined to
a bounded strip by H2 alone. Take M=1 and k=8 modulo 18. Then
Y_0=(16*2^k+8)/27 has depth 3. For k>=8 it lies between
(7/12)*2^k and (5/8)*2^k, so its top three binary digits are 100.
The value below degree k-2 is Y_0-2^(k-1). In multiplication by 3,
the raw value through degree k-3 is three times that remainder,
at least 2^(k-2). Normalization therefore carries at degree k-3.
In particular C_0(2)>=2^(k-3)>Y_0/5, an unbounded position with a
nonvanishing ratio to Y_0. Both times 0 and 1 are still full-pd.
This refutes a source-uniform upper-carry cutoff at qualified states;
it does not refute a source-dependent residual theorem.

Two simultaneous analytic limits of these controls expose the missing
bridge. First,

\[
 11Y_0+8\equiv0\pmod{2^{4M}},\qquad
 G(z)=\frac{z^3+z^5+z^6+z^7+z^9}{1-z^{10}}.                \tag{23}
\]

The coefficient series G is the binary 2-adic expansion of -8/11:
its numerator at 2 is 744 and 1-2^10=-1023. Therefore P_(Y_0) tends
locally uniformly to G on |z|<1 as M tends to infinity, for any allowed
k. The error on |z|<=r<1 is at most 2*r^(4M)/(1-r). The full limiting
carrier orbit is -8/11, -12/11, -18/11, -27/11, repeated, with depths
3,2,1,0. It satisfies the full cone at its first two states. G has a
rational continuation near 2, but G(2)=-8/11, while P_(Y_0)(2)=Y_0>0
can tend to infinity. Continuation after taking the disk limit is not
continuation of a uniformly controlled family joining the two domains.

Second, as k tends to infinity in its allowed progression,

\[
 \log_2Y_0=k+M\log_2(16/27)+o(1).                           \tag{24}
\]

The number log_2(16/27) is irrational: a rational relation would equate
positive powers of 2 and 3. Its multiples are dense modulo 1. For
completeness, pigeonhole supplies a nonzero rotation step of arbitrarily
small size modulo 1; consecutive uses of that step form an arbitrarily
fine net, proving density, and deleting a finite prefix preserves it.
Choose M tending to infinity in any desired phase interval, then k large
enough in its progression. Consequently the leading mantissa of Y_0 can
approach any u in (1,2) while the low-digit limit remains the same G.
For nondyadic u the leading digits, and hence the normalized functions
H_(Y_0) on U, approach the shape specified by the binary expansion of u;
uniform tail bounds from (12) justify this assertion. Dyadic mantissas
are excluded from that last continuity statement because their two binary
expansions can give different off-critical limits.

Explicitly, if u=1+sum_(j>=1) b_j*2^(-j) is nondyadic, the limiting
shape is (1+sum_(j>=1) b_j*z^(-j))/u^alpha(z). This makes the freedom
of the leading limit precise; it is not an assertion of independence
of arbitrary time samples on a single fixed source.

This rejects an H2-only identification of the two analytic limits,
even allowing a rational low-digit limit. It does not reject a theorem
that uses one fixed original source and Div/NT/(F): these controls vary
the source and their final cycle violates Div, NT and (F). A source's
finite constants or exceptional prefix cannot be discarded on their basis.

## Exact stopping point

The two-cut identity is algebraically redundant. Direct normality through
2 would require a bound contradicted by (15) under Div+(F). The repaired
normal family exists, but preserves the nonzero value and the universal
critical transition. The positive-coefficient rescaling misses the
radius-one integrality hypothesis. The low-digit family retains the
full cone on a different domain; (23)--(24) refute the proposed H2-only
bridge between the two limits. None of these results makes the hardest exclusion link
easier, and no full PF-H2-minus exclusion is claimed.

The missing arithmetic would have to couple the cone to upper carries
across a growing window on the same fixed source, while retaining the
tail (17). A new coupling estimate, rather than an application of
Montel or Pólya--Carlson to the displayed identities, is needed before
this analytic route is a supplying mechanism.
