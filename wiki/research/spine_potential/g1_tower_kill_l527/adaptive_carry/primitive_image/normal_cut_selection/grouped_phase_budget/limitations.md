---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/limitations
desc: Exact source, parity, tracking and approximation limitations, with their counterexamples and the remaining arithmetic repairs.
tags: []
sources: []
created: 2026-10-27T13:27:35Z
updated: 2026-10-27T16:08:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/limitations

***

These limitations qualify the [complete grouped argument](_index.md).
The statements and proofs below are author-recorded; finite experiments
do not supply any missing uniform estimate.

The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/repairs|rectangular-contact limitations]]
add exact diagonal-covariance counterexamples, same-image smoothing floors,
finite-prefix quantifier corrections and the fully relaxed endpoint ceiling.
Their remaining repair keeps the source inside the complete signed moment
correction at intermediate degree.

## Parity restriction and area normalization

For any norm on \(\mathbb Z^2\), let \(\lambda_1,\lambda_2\) be unrestricted
successive minima and \(\sigma_2\) the second independent minimum restricted
to primitive vectors with odd first coordinate. Then

$$
\lambda_2\le\sigma_2\le2\lambda_2.
$$

Choose a primitive shortest vector \(u\) and an independent vector \(v\) of
cost \(\lambda_2\). Orient them to have determinant \(D>0\). If \(D\ge2\),
complete \(u\) to a lattice basis with
\(w=su+v/D,\ |s|\le1/2\), adjusting by an integer multiple of \(u\).
Its cost is at most \(\lambda_1/2+\lambda_2/D\le\lambda_2\).
If \(D=1\), retain \(v\). At least one of the basis columns has odd first
coordinate. If the other is even-first, add the odd-first column to it.
Both columns are then primitive odd-first, with costs at most \(2\lambda_2\).
The reverse inequality follows by inclusion.

The analogous first-minimum bound is false. For
\(g(x,y)=|x|+|y|/1024\), the unrestricted first minimum is \(1/1024\),
the odd-first first minimum is one, the unrestricted second minimum is one,
and the odd-first second minimum is \(1025/1024\). A large discrepancy of
first minima cannot be assigned to the paired parity restriction.

For the original norm \(h\), let
\(W=\operatorname{area}\{h\le1\}\),
\(Q=2^H\), and
\(B_H=\bigl(\begin{smallmatrix}1&0\\-\rho&Q\end{smallmatrix}\bigr)\).
The chart norm is \(g(w)=h(B_Hw)/Q\). Its unit-ball area is \(V=QW\).
The planar successive-minima area inequality on the lattice \(B_H\mathbb Z^2\)
reads

$$
2Q\le\lambda_1(h)\lambda_2(h)W\le4Q.
$$

Here the minima of \(h\) are on that frontier lattice. Since
\(\lambda_i(g)=\lambda_i(h)/Q\),
\(\lambda_1(h)W=\lambda_1(g)V\). Multiplying \(\lambda_1(h)\) by \(V\)
instead inserts an erroneous factor \(Q\). For normalized paired gain,

$$
\frac{\lambda_1(h)W}{8}\le G_{\rm pair}\le
\frac{\lambda_1(h)W}{2}.
$$

The additional character restriction has the safe lower constant \(1/56\)
by L3206. This diagnostic uses the planar area inequality only; it is not
a premise of the grouped selection or its conditional closing argument.
Changing \(\rho\) with \(h\) fixed tests source sensitivity. It does not
refute a bound using the actual correlation between the word, \(h\), and
its own source.

## Rational tracking loses the slope's two-part

For a nonzero slope \(a\), source \(\alpha\in\mathbb Z_2\), and reduced root
\(r=-b/a\) with odd denominator,

$$
v_2(r-\alpha)=v_2(a\alpha+b)-v_2(a).
$$

An unrestricted frontier vector can have even slope. If the reduced root has
even denominator, 2-adic shortcut parity tracking is not available at all.
For the true Thue–Morse depth-increment word, at \(N=24,H=28\),

$$
(a,b)=(-625644,-786092),\quad \gcd(a,b)=4,\quad
r=-196523/156411.
$$

The value valuation is 28 and \(v_2(a)=2\). Direct rational iteration agrees
for exactly 26 letters, not 28.

The retained domain uses cuts \(20,24,\ldots,320\) on the true Thue–Morse
tape, the arithmetic ramp, and the increment prefix
\((2,2,1,2,1,2,2,1,1,1,1,1)\) followed by unit increments. It contains
75,75,74 normal cuts respectively. Every selected root is negative; the
largest loss of tracking precision is respectively 9,4,15 bits.
The final rational heights have 252,252,254 bits. These changing rationals
are not a fixed integer orbit.

Two distinct integral frontier forms at horizons \(H,H'\) have determinant
divisible by \(2^{\min(H,H')}\). For any real \(\beta\),

$$
|\det((a,b),(a',b'))|
\le |a|\,|a'\beta+b'|+|a'|\,|a\beta+b|.
$$

Making this upper bound smaller than the modulus would force root-line
persistence. No required height, residual and cut-spacing estimate is supplied
for arbitrary H1. Even persistence would only give a rational root, which
could be precisely the hypothesized positive integer \(M\).
With the Thue–Morse word norm but source replaced by 1,27 or 1001, the
unrestricted minima at tested cuts \(40,80,120,160,200\) have exactly the
substituted positive root. These are inconsistent-source geometric controls,
not integer realizations of that word. A source-consistent arithmetic
root-exclusion estimate remains necessary.

## The exact SG1 interval problem

Write \(D_J=\sum_{j=0}^Jd_j\) and

$$
\lambda_J=\frac{3^{D_J}}{2^{J+1+D_{J+1}}}.
$$

Suppose one \(L>0\) satisfies, for every sufficiently large \(J\),
\(L\lambda_J=m_{J+1}+\epsilon_J\), with odd integers \(m_{J+1}\) and
\(3^{-d_{J+1}}<\epsilon_J<2\,3^{-d_{J+1}}\). Assume these late depths
are at least four. Positivity and errors below one give \(m_{J+1}>0\).
For \(d=d_{J+1},e=d_{J+2}\), the multiplier identity gives

$$
3^dm_{J+1}-2^{e+1}m_{J+2}
=2^{e+1}\epsilon_{J+1}-3^d\epsilon_J
\in\bigl(2(2/3)^e-2,\ 4(2/3)^e-1\bigr)\subset(-2,0).
$$

The only integer in that interval is \(-1\). Thus these interval memberships
already force the exact recurrence
\(2^{e+1}m_{J+2}=3^dm_{J+1}+1\).
Oddness makes the depths exact, so \(2^dm_{J+1}-1\) realizes the entire
corresponding SG1 tail as one positive integer. The compatible correction is

$$
\delta_J=\sum_{K\ge J+1}
2^{D_K-D_{J+1}+K-J-1}3^{-(D_K-D_J)}.
$$

Its terms give \(3^{-d_{J+1}}<\delta_J<2\,3^{-d_{J+1}}\) at late depths.
The homogeneous difference between it and \(\epsilon_J\) is a constant
multiple of \(\lambda_J\); since \(L\lambda_J>1\) whereas both corrections
tend to zero, that constant is zero.

The fast regime is impossible if
\(d_{J+1}-D_J\log_2(3/2)+J\) is unbounded above, because
\(m_{J+1}\ge1\) forces it to be bounded by \(\log_2 L-1\).
Bounded-increment ramps are outside this regime. Shrinking windows and
uniqueness of each continuation do not eliminate their possible infinite
branch. The slow interval-exclusion problem remains open.

For SG1 with \(d_j\to\infty\), the real carry series converges directly:
successive contributions have ratio \(2(2/3)^{d_{j+1}}\to0\). Thus that
restricted family has a constant carry ceiling without an additional
reciprocal-sum premise. This does not make every such formal tape positional
H1. For \(d_j=4\cdot3^j\), the scores
\(3d_j-2c_j=8\cdot3^j+4-2j\) tend to infinity, so future maxima are not
attained. Bounded-increment tapes have the required pd recurrence; actual
H1 has it by the retained anchor theorem.

## Approximation repairs and their finite scope

For alternating increments \(1,2\), put \(t=2/3,\ Q=t^6,\ r=t^3,\ x=4t^{12}\),
and \(G(z)=\sum_{k\ge0}Q^{k(k-1)/2}z^k\). The original source in \(y=x+1\)
coordinates is

$$
y_0=-t^4G(x)-2t^9G(rx).
$$

For order \(n\), take
\(R(u)=\prod_{k=2n+1}^{3n}(1-Q^ku)(1-rQ^ku)\) and
\(P_i=[u^i]R(u)\,Q^{-i(i+1)/2}\). Both products \(P(z)G(z)\) and
\(P(z)G(rz)\) cancel degrees \(2n+1,\ldots,3n\). At shift \(m\), retain
both finite heads, the common factor \(x^mQ^{m(m-1)/2}\), and the extra
\(r^m\) in the second tail. Both channels use the same multiplier of the
original \(y_0\). Clear and divide the full original affine pair together.

The 48 tested forms have \(1\le n\le6,\ 0\le m\le2n\). Their best surplus
at each order occurs at \(m=0\):

| Order | Exact valuation | Primitive height bit length | Surplus interval |
| --- | ---: | ---: | --- |
| 1 | 87 | 87 | (0,1] |
| 2 | 198 | 213 | (-15,-14] |
| 3 | 351 | 399 | (-48,-47] |
| 4 | 546 | 639 | (-93,-92] |
| 5 | 783 | 933 | (-150,-149] |
| 6 | 1062 | 1293 | (-231,-230] |

All sampled roots are negative. The unfavorable raw quadratic surplus
\((21-18\log_2 3)n^2+(18-12\log_2 3)mn+(3-3\log_2 3)m^2\)
defeats that raw estimate, not every specialized-content construction.

For the true Thue–Morse increments the four depth sums are
\(12k^2+19k+4,\ 12k^2+25k+9+\mathrm{TM}_k,\)
\(12k^2+31k+16+\mathrm{TM}_k,\ 12k^2+37k+25\).
The exact twisted identity
\(E(z,Q)=E(Qz^2,Q^4)-zE(Q^3z^2,Q^4)\), where
\(E(z,Q)=\sum_k(-1)^{\mathrm{popcount}(k)}Q^{k(k-1)/2}z^k\), does not remove
the growing system's coefficient cost. It agrees with the retained
automatic-interpolation construction, rather than introducing a new rank
argument.

The scalar repair approximates the whole mixture using
\(Q=t^{24},x=16t^{31}\) and coefficients

$$
Q^{k(k-1)/2}
\bigl(t^4+2t^{9+\mathrm{TM}_k+6k}
+4t^{16+\mathrm{TM}_k+12k}+8t^{25+18k}\bigr).
$$

At shift \(m\) every weight and digit is shifted. Degree-\(n\) denominators
cancel degrees \(n+1,\ldots,2n\). The 80 tests use \(1\le n\le8\),
\(m\in\{0,1,2,4,8\}\), on both this mixture and the period-two mixture.
The best surplus floors by order are respectively
\((-59,-215,-508,-976,-1658,-2591,-3813,-5359)\) and
\((-4,-26,-62,-132,-228,-349,-528,-739)\).
All roots are negative; primitive height is the finite failure.
Direct parity-prefix composition independently checks all 128 primitive
forms' gcds and exact valuations. These samples do not bound the complete
growing kernel or its substantially better finite paired optima.

## Reanchoring and raw-bank quotient collapse

The correct anchor identity is
\(2^{c_j}(x_{c_j}+1)=2^{e_j}m_j=3^{J_j}M+B_j\).
It gives a paid coordinate change, not a theorem that all later-bank
constructions are worse.

For raw rows \((s_j,B_j)\) with \(s_j=3^{J_j}\), the ratios
\(u_j=B_j/s_j\) strictly increase. Give rational combinations cost
\(\sum_j|q_j|s_j\), with full primitive division after clearing. The image
unit ball is the convex hull of \(\pm(1,u_j)\), hence is determined by the
first and last rows. Its exact quotient norm is

$$
h_{\rm raw}(a,b)=
\frac{|u_k a-b|+|b-u_0a|}{u_k-u_0}.
$$

Every interior normalized row is a convex combination of the two endpoints.
Solving for endpoint coefficients attains the displayed cost. Rational
clearing followed by full image-gcd division preserves it. The finite checker
tests 1440 nonzero targets across banks of 3,5,9,21 rows.
This collapses only this raw-bank norm; it is not \(h_n\) on the full signed
kernel and imposes no bound on that kernel's dimension benefit.

An unchanged-prefix ternary scaling has an additional exact obstruction.
If \(2^Nm=3^JM+C\), \(v_3(C)=\nu<J\), and \(r\ge1\), replacing \(m\)
by \(m/3^r\) at the same prefix requires

$$
M'=\frac{3^JM-(3^r-1)C}{3^{J+r}}.
$$

Its numerator has ternary valuation exactly \(\nu\); its reduced denominator
is \(3^{J+r-\nu}\). At a good reset this exponent exceeds the old odd count
plus \(r+d_i/32\). Local integer descent therefore need not give original
integer descent. For seed seven, the reset \(D=3,A=1,K=2,m_0=1\) gives
\(m_1=7\) and exit state 20. The local two-step words 00 from 20 and 01
from 6 both reach 5, but the scaled original bank is \(25/81\), giving
original seed \(119/81\). This excludes unchanged-prefix scaling only,
not a nonlinear or coupled coefficient correction.

## Rational and cycle controls

The closing character argument extends to \(r/s\) in lowest terms with
\(s\) odd and \(3\nmid s\): the integral numerator \(ar+bs\) is nonzero
modulo three and, when divisible by \(2^H\), gives
\(|a(r/s)+b|\ge2^H/s\). This covariance is not a no-go theorem for an
arithmetic supplier using further positivity or integrality.
The positive odd-part proof of L3195 does not apply verbatim to negative
numerators. For an eventually negative divergent orbit, the separate
monotonicity of \(y_t/A_t<0\) bounds its absolute real carry directly.

Periodic rational sources have rational carry series and no cofinal normal
cuts. For words 100,1100,\(1^50^4\),110 at sources \(1/5,5/7,211/269,-5\),
the only normal cuts through 80 are respectively 2,4,10,4; their final
degree pairs are \((79,1),(78,2),(75,5),(78,2)\).
A cofinal normal-cut test on these controls has a false premise.

For odd multiplier \(a\) and offset \(\eta\), use
\(y=(a-2)x+\eta\), with the original congruence filter, and
\(2^{g+d'}m'=a^dm+\eta(2^g-1)\).
The constant-bank cycles \((a,\eta,d,g,m)=(3,1,1,1,1),(3,-1,2,1,1)\),
and \((5,1,2,3,1)\) preserve their roots and fail H1.
The distinct three-map inequality \(27<32\) also fails in the five-map
analogue. Every purported contradiction must keep these failed hypotheses
visible rather than deleting an admissible root.
