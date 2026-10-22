---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/complete_carry_diagrams
desc: |
  A complete-diagram attempt at PF-H2-minus. Canonical binary cuts
  minimize positive carry work; backward factoring can violate token
  availability. Exact discounted and entropy ledgers retain every
  boundary. A terminating family has arbitrarily many full-pd height
  records at depth at most three. No residual exclusion follows.
tags: []
sources: []
created: 2026-10-21T20:35:00Z
updated: 2026-10-21T20:35:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/complete_carry_diagrams

The attempted theorem is the full
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|PF-H2-minus
exclusion]]: no fixed positive integer source satisfies Div, H2_V, NT and
the finite odd reciprocal sum (F). The proposed proof orients complete
binary carry diagrams by a well-founded order, strictly at qualified height
records. An actual certified-record transition where a proposed reduction
is illegal or its proposed order increases rejects that rule or order.
It does not reject the target or every diagram method.

**Standing.** These are author-recorded arguments by Plasma AI, with exact
finite controls and no independent verification. The exclusion remains open.
Its equivalence to L528 uses L683 at tier 0 and L325(e) at tier 1, as on the
parent page. The equivalent relative-termination formulation below is not
distance toward that exclusion. Neither a new scalar ledger nor a finite
control supplies its missing strict marked decrease.

## The marked machine and its exact scope

Use the shortcut map T, put x_t=T^t(n), y_t=x_t+1 and
d_t=v_2(y_t). A time a is pd precisely when
3d_(a+s)-2s <= 3d_a for every s>=0. Qualification means pd and d_a<=V.
Keep a register B, initially zero. At a qualified time mark the state if
x_a>B, then replace B by x_a. All arithmetic states are actual positive
integers; a parity word without an integer realizer is not a state.

Qualification has a finite exact verifier. Write y=2^d m with m odd, let
ell be the binary length of m and set H=15ell. Both branches satisfy
y_(t+1)<=(3/2)y_t, hence

\[
 2^{3d_t-2t}\le y^3(27/32)^t.
\]

Since m<2^ell and 2*27^5<32^5, one has
m^3(27/32)^H<1. Every t>=H satisfies the pd inequality automatically.
Checking t=0,...,H-1 is therefore exact. This is the finite-verifier
interface of
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825]]
at author tier 0, not a one-hop approximation.

Infinitely many marks are equivalent to Div and H2_V. Those two hypotheses
make qualified values tend to infinity, giving infinitely many records.
Conversely infinitely many records make the deterministic orbit unbounded.
It cannot repeat a value, since a repeated value would make the orbit
eventually periodic and bounded. Distinct positive integers tend to infinity,
and the infinitely many marked times give H2_V. Cyclic execution may continue
forever with only finitely many marks; termination of every ordinary step
would unnecessarily add the cycle problem.

The relative-termination vocabulary is the one described in
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu--Aaronson--Heule]]
(Definition 2.4 and the rule-removal framework, claims-checked source card).
No order certificate or exclusion theorem from that source is imported.
In particular an order weakly decreasing on ordinary steps and strictly
decreasing on marks is an obligation here, not an available certificate.

## Complete diagrams retain all carries

Let P_t(z) be the finite binary polynomial of y_t and epsilon_t=x_t mod 2.
Multiply by 1+z on an odd step; on an even step add a unit. Fully normalize
the resulting nonnegative coefficients by 2z^i -> z^(i+1), including all
new top positions. If C_t(z) counts these carries, then

\[
 zP_{t+1}(z)=(1+z)^{\epsilon_t}P_t(z)+(1-\epsilon_t)
                 +(z-2)C_t(z),\qquad C_t\in\mathbb N[z].       \tag{1}
\]

The normalized constant coefficient is zero. Its carry count is
C_t(0)=1-epsilon_t: the even branch's new unit participates in the bottom
carry. Removing this insertion or an upper carry changes the identity.

Let O_N=sum_(t<N) epsilon_t. Iterating (1) gives

\[
 z^NP_N=(1+z)^{O_N}P_0+J_N+(z-2)Q_N,                         \tag{2}
\]

where

\[
 J_N=\sum_{\substack{t<N\\\epsilon_t=0}}
       z^t(1+z)^{O_N-O_{t+1}},\qquad
 Q_N=\sum_{t<N}z^t(1+z)^{O_N-O_{t+1}}C_t.
\]

Thus source, terminal, insertion and upper-carry boundaries are literal
polynomials, rather than a projection to a low-bit strip. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_ancestry/_index|carry-ancestry
approach]] retains origin information; equation (2) also displays the
multiplication of its descendants. Finitely many original labels alone
do not bound their future carry work.

## Attempt one: move carry pairs backward through multiplication

A legal local diamond exists. When two tokens at position i are available
before multiplication by 1+z, carrying first and multiplying afterwards
has the same result as multiplying first and making one carry at each of
i and i+1. A decrease in a diagram's vertex count would be useful if every
late mark supplied such a legal simplification.

The availability guard fails even on actual full-pd height records.
For x=5 -> 8, both endpoints are pd of depth at most one and form the first
two qualified records from source 5. Here

\[
 P=z+z^2,\quad (1+z)P=z+2z^2+z^3,\quad
 C=z^2+z^3=(1+z)z^2,\quad zP_{\rm next}=z+z^4.
\]

Formally moving C backward gives
P'=P+(z-2)z^2=z-z^2+z^3. Its negative coefficient means the required pair
was absent. The two forward carries share an intermediate token; they
are not two independent copies of an earlier carry. On the certified record
13 -> 20, C=z^2+z^3+z^4 has C(-1)=1, so even the formal factor is absent.

There is a general canonical-cut obstruction. For binary P and nonzero
U in N[z], take the least i with U_i>0. The coefficient of
P+(z-2)U at i is P_i-2U_i<0. No nonempty positive carry polynomial can be
pulled through a canonical binary source cut this way.

Allowing a different nonnegative presentation does not reduce the full
carry work. Suppose R in N[z] has R(2)=P(2), where P is binary. Normalize R:
P=R+(z-2)D with D in N[z]. For any H,J in N[z], let C be the carries
normalizing HP+J. The carries normalizing HR+J are exactly

\[
 C_R=C+HD.                                                   \tag{3}
\]

Indeed both normalize to the unique binary representation of the same
integer, and substitution gives (3); multiplication by z-2 is injective
on integer polynomials. The canonical cut minimizes this carry polynomial
coefficientwise for every positive affine continuation. This concerns
positive normalization work, not arbitrary graph sharing or every possible
well-founded order.

## Attempt two: signed repair and positional orders

The signed P'=z-z^2+z^3 above still evaluates to 6 at z=2. Borrowing
z^3 -> 2z^2 repairs its negative coefficient by returning exactly to P.
Thus on the source-polynomial projection, making extraction strict and
repair weak creates a strict cycle. Deleting the negative coefficient
instead changes the represented integer. A history-sensitive signed
diagram could retain a different debt, but no independent finite-source
bound for that debt is obtained by this repair.

A fixed-ceiling reverse-position ordinal or lexicographic order can orient
individual carries toward higher positions. It does not orient the complete
transition. On 3 -> 5, the carrier changes from z^2 to z^2+z with no carry.
Both are actual qualified records at V=2. At ceiling D=2, the proposed
ordinal sum of omega^(D-i) changes from 1 to omega+1. The forward-position
choice instead fails on a carry itself. A changing ceiling introduces an
additional top-boundary payment; no payment is supplied here. These controls
reject the specified positional orders, not every ordinal construction.
The separate
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/_index|Goodstein
attempt]] records a different countdown failure and is not used as a
universal no-go.

## Attempt three: a complete discounted carry reserve

Define, for z>0,

\[
 R_N(z)=\frac{(1+z)^{O_N}}{z^N},\quad
 w_t(z)=\frac{z^t}{(1+z)^{O_{t+1}}},\quad
 B_N(z)=\sum_{\substack{t<N\\\epsilon_t=0}}w_t(z),\quad
 K_N(z)=\sum_{t<N}w_t(z)C_t(z).
\]

Division and telescoping in (1) give the complete identity

\[
 \frac{P_N(z)}{R_N(z)}=P_0(z)+B_N(z)-(2-z)K_N(z).             \tag{4}
\]

At z=1 this is the popcount ledger: source popcount plus all discounted
even insertions pays the discounted number of carries and the terminal
popcount. Under NT the insertion series converges, but each unit carry
costs 2^(-O_(t+1)). A finite real reserve with arbitrarily small charges
does not give a well-founded rank.

The same difficulty survives throughout 1<z<2. Put alpha=log_2 z and
delta=ln(1+z)-alpha ln 3>0. Concavity and the largest occupied binary
position give, for every positive integer y,

\[
 y^\alpha\le P_y(z)\le \frac{z}{z-1}y^\alpha.                \tag{5}
\]

Assume Div and (F) on the fixed source. The elementary x-ledger gives

\[
 \frac{x_N}{R_N(2)}
   =n\prod_{\substack{t<N\\\epsilon_t=1}}
                  \left(1+\frac1{3x_t}\right)\longrightarrow L,
 \qquad 0<L<\infty.
\]

Thus R_N(2) tends to infinity, y_N/R_N(2) tends to L, and
R_N(z)=R_N(2)^alpha exp(delta O_N). In particular O_N is eventually at
least (log 2/log 3)N. Equation (5) now gives

\[
 0< P_N(z)/R_N(z)\le A_{n,z}\exp(-\delta O_N)\longrightarrow0. \tag{6}
\]

The positive insertion series B(z) converges by the same exponential bound.
Equation (4) then bounds the increasing K_N(z), so its limit exists and

\[
 (2-z)K(z)=P_0(z)+B(z).                                     \tag{7}
\]

This closes the reserve with every boundary paid. It also discounts every
late carry: its summand is at most a constant times exp(-delta O_t), by
the one-step version of (4) and (6). Even a full-scale carry need not spend
an undiscounted positive amount. Bounded depth gives P_t(z)>=z^(d_t),
which does not cancel the denominator R_t(z).

### The critical endpoint does not remove the multiplication cost

At z=2, put L_N=y_N/R_N(2). Then L_N=y_0+B_N(2) tends to L, so
B(2)=L-y_0 is finite. Each even insertion w_t(z) increases with z, since
t/z-O_t/(1+z)>=0. Monotone convergence in the positive insertion series
and (7) yield the forced one-sided pole

\[
 \lim_{z\uparrow2}(2-z)K(z)=L>0.                            \tag{8}
\]

Convergence at every fixed z<2 supplies no regularity at z=2. Proving
K(z)=o(1/(2-z)) under the additional full-H2 hypothesis would contradict
(8), but no such estimate is obtained from normalization.

The derivative of (4) identifies the actual critical growth. Define the
entropy of the binary digit masses p_i=2^i/y by

\[
 \mathcal H(y)=\log_2 y-\frac{2P_y'(2)}y
             =-\sum_{i:P_{y,i}=1}p_i\log_2 p_i,
 \qquad 0\le\mathcal H(y)<2.                               \tag{9}
\]

For the upper bound, split off the top bit a. If the remainder r is
nonzero then a/y>1/2, and induction gives
\(\mathcal H(y)=h_2(a/y)+(r/y)\mathcal H(r)<1+1\).
The zero-remainder case has entropy zero. Here h_2 is binary entropy;
the finite pd horizon is a different quantity.

Let h=log_2 3-2/3. Differentiating exactly gives

\[
 K_N(2)=\frac{L_N}{2}
       \bigl(O_Nh+\log_2 L_N-\mathcal H(y_N)\bigr)
       -P_0'(2)-B_N'(2).                                   \tag{10}
\]

Indeed log_2 y_N=O_N log_2 3-N+log_2 L_N. Also
B_N'(2)=sum_(even t<N) w_t(2)(t/2-O_t/3)=o(N): for any summable
nonnegative sequence a_t, N^(-1)sum_(t<N) t a_t tends to zero, by splitting
off a fixed initial segment and then its small tail. Since O_N is at least
a positive multiple of N,

\[
 \frac{K_N(2)}{O_N}\longrightarrow\frac{Lh}{2}>0.             \tag{11}
\]

This growth is forced already by Div and (F), without H2. It pays the
entropy introduced by multiplication. Treating it as a contradiction to
the subcritical finite reserve would interchange two unjustified limits.

## Attempt four: subtract production and charge the remainder

Set gamma_t=C_t(2)/y_(t+1). On an odd step the two offspring of every
digit have relative masses 1/3 and 2/3. On an even step retain the new
unit as a separate atom. Differentiating (1), or merging equal digit
masses one carry at a time, gives

\[
 \begin{aligned}
 \epsilon_t=1:&\quad
 \mathcal H(y_{t+1})-\mathcal H(y_t)
          =h-\frac{2C_t(2)}{3y_t},\\
 \epsilon_t=0:&\quad
 \mathcal H(y_{t+1})
          =\frac{y_t}{y_t+1}\mathcal H(y_t)
             +h_2\!\left(\frac1{y_t+1}\right)
             -\frac{2C_t(2)}{y_t+1}.
 \end{aligned}                                             \tag{12}
\]

Define sigma_t=h on odd steps and
\(\sigma_t=h_2(1/(y_t+1))-\mathcal H(y_t)/(y_t+1)\) on even steps.
The latter is nonnegative: it equals
log_2(1+1/y_t)+(2P_t'(2)/y_t)/(y_t+1). It can have order
(log y_t)/y_t. No logarithmically weighted summability consequence of
(F) is assumed; every insertion is retained exactly. On any interval,

\[
 \sum_{a\le t<b}(\gamma_t-\sigma_t)
       =\mathcal H(y_a)-\mathcal H(y_b).                    \tag{13}
\]

The proposed net record payment is therefore a bounded endpoint difference.
It is negative on 3 -> 5. A source-uniform positive payment, even after
grouping a fixed number of record intervals, is also refuted by the family
below. A residual-conditioned, source-dependent assertion would need new
arithmetic input; equation (13) does not provide it.

A linear tilt \(\mathcal H(y)+\lambda\log_2 y\) gives no supplied repair. For lambda>0
it grows along unbounded records; for lambda<0 it is unbounded below;
lambda=0 returns to (13). For a fixed 0<q<1, P_y(2^q)/y^q is another
bounded shape statistic by (5), but odd multiplication produces the factor
(1+2^q)/3^q>1. Subtracting that exact production again leaves only an
endpoint difference. These conclusions concern these scalar families,
not all possible diagram orders.

## Exact terminating family with arbitrarily many records

Fix M>=1. Choose k>=2, as large as needed, such that

\[
 A=11\cdot2^k+19\equiv0\pmod{27^M},\qquad
 Y_j=\frac{16^{M-j}A/27^{M-j}-8}{11},\quad 0\le j\le M.     \tag{14}
\]

Such k exist: 2 has order 2*3^(r-1) modulo 3^r and therefore generates
its units. One elementary proof uses v_3(4-1)=1 and the fact that cubing
a number congruent to 1 modulo 3 raises this valuation by exactly one.
The desired unit is -19/11; adding a period makes k arbitrarily large.
The quantities Y_j are integers, since 27^M divides A and
16=27 modulo 11, while A=8 modulo 11. For j<M they satisfy

\[
 Y_j\equiv8\pmod{16},\qquad
 Y_{j+1}=\frac{27Y_j+8}{16},\qquad Y_M=2^k+1.               \tag{15}
\]

Choose k so Y_0>1. The actual positive source x_0=Y_0-1 has prefix
(1110)^M. Within block j its four carrier values are
Y_j, 3Y_j/2, 9Y_j/4, 27Y_j/8, with depths 3,2,1,0 respectively.
At time 4M it reaches x=2^k, then halves to 1 and enters the 1,2 cycle.
Its entire future has depth at most three.

Every depth-three block start is pd. Its following depth-two point is
also pd: the next depth is one, and at every lag s>=2 the bound is
3d-2s<=9-4=5<6. Before the last block, the depth-one point is not pd
because two steps later the score is 9-4=5>3; the depth-zero point is
not pd because the next score is 9-2=7>0. Thus through the interior
blocks the depth-three and depth-two points are consecutive qualified
times at V=3. They are height records because

\[
 Y_{j+1}-\tfrac32Y_j=(3Y_j+8)/16>0.
\]

There are at least 2M genuine full-future-pd height records. A uniform
delta(V)>0 net debit in (13) at each consecutive record would imply
(2M-1)delta(3)<2, impossible for arbitrary M. Grouping a fixed number
of consecutive record intervals has the same problem. This does not
refute a source-dependent delta(n,V), a source-dependent exceptional
prefix, or a supplier using the full global residual conjunction.

These are terminating controls, not residual counterexamples: (F) and
NT fail on their final cycle. For fixed M, increasing k makes the first
3M odd reciprocals arbitrarily small, while their block clock is
(27/16)^j. Finite-prefix smallness and expansion do not restore the
missing global hypotheses.

## Phase repair and the remaining proof map

At the j-th odd time t_j, where O_(t_j)=j, Div and (F) give
log_2 x_(t_j)=j log_2 3-t_j+log_2 L+o(1). Thus the leading phase follows
an irrational rotation, up to an error tending to zero. The finite
geometric sum proves uniform distribution of the full rotation sequence.
It does not prove distribution of the qualified-record subsequence:
H2 asserts only cofinality, and an infinite subsequence of an irrational
rotation can concentrate in a shrinking arc. A bounded phase correction
still gives a bounded endpoint difference. A theorem coupling actual
pd records to the needed phases remains absent.

| Candidate proof | Held link and standing | Deciding attempted step | Exact remaining gap or failure |
| --- | --- | --- | --- |
| Marked relative termination | Finite pd verifier, L825 tier 0; mark equivalence derived above | Find a source-valid strict order on marked transitions | Equivalent exclusion still open; no well-founded order supplied |
| Positive carry diagrams | (1)--(3), author-recorded | Pull paired descendants through a canonical source cut | Illegal token availability at 5 -> 8; canonical-cut lemma covers positive source pullbacks |
| Signed/positional diagrams | Signed value preservation and local carry orientation | Pay borrow repair and multiplication in the same order | Source projection has an extraction/repair cycle; the specified positional order increases at 3 -> 5 |
| Weighted scalar reserve | (4)--(8), conditional on Div and (F) where stated | Obtain an undiscounted marked payment or remove the critical pole | Late charges shrink; endpoint regularity is unproved |
| Critical entropy with production paid | (9)--(13), author-recorded | Accumulate positive net record debit | Bounded endpoint difference; uniform H2-only debit refuted by (14)--(15) |
| Phase averaging | Full odd-time phase formula under Div and (F) | Transfer visitation to cofinal full-pd records | Actual-source conditional sampling theorem missing |

The hardest link has no weaker slack known to close L528: on L683 and
L325(e), ruling out the whole marked residual is the target itself.
The attempt learned where the proposed reductions spend their budget;
it did not establish an exclusion link. Repeating a fixed-weight energy,
a linear height tilt, or the same positive source pullback adds no missing
input. Reopening requires a new history-sensitive order with a proved debt
bound, a genuine H2-dependent critical estimate, or an actual-source phase
coupling theorem. None is asserted here. This is a disposition of the
tested mechanisms, not a theorem that complete diagrams cannot work.

## Evidence

From the repository root, run
`uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/evidence/main.py`.
Its `diagram_reductions.py` leg uses exact integer and rational arithmetic
and `tools.Checker`; it also runs unchanged under `python -O`. It checks
316 complete rows and full-pd decisions on ten terminating controls,
900 nonnegative-presentation/continuation combinations, the global,
discounted and derivative identities, and the illegal-factoring and
changed-carry controls. Family instances (M,k)=(1,8),(2,278),(3,11942)
check the exact source guards and literal power-of-two endpoint; their
known tail certifies the full-future record test without a quadratic tail
scan. Changing k to k+1 must break the ternary guard. The computations
corroborate these specified arguments and do not certify a divergent-side
payment, infinite-family claim by enumeration, or PF-H2-minus exclusion.
