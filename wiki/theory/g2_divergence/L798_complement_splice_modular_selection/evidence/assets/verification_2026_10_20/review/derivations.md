# Independent derivations and counterexample attacks

These arguments assess the frozen statements identified in `subject_map.json`.
They use zero-based positions and half-open intervals. They do not use finite
experiments to prove an infinite assertion.

## 1. Objects, coordinates, cylinders, and the deposit interface

The shortcut map is \(T(x)=(3x+1)/2\) for odd \(x\), and \(T(x)=x/2\)
for even \(x\). The literal seed is \(n=\nu(W)\). The plus block coordinate
is \(z=x+1\), so its initial value is \(z_0=n+1\). These are different
integers. SM0's phrase “realizer \(z\)” denotes the block coordinate: its
proof explicitly substitutes \(\nu=z-1\). Read with the supplied definition
of a realizer \(n\), the displayed formula is therefore about \(n+1\).
Substituting \(n\) for \(z\) would give the wrong constant.

For a finite parity word \(\omega_0,\ldots,\omega_{t-1}\), branch composition
gives
\[
 2^t x_t=3^{O_t}n+C_t,\qquad
 C_{t+1}=3^{\omega_t}C_t+\omega_t2^t,\quad C_0=0.
\]
The odd coefficient has an inverse modulo \(2^t\). Inductively there is
exactly one residue \(R_t\) realizing the first \(t\) parities, and the two
lifts of \(R_t\) modulo \(2^{t+1}\) give opposite next parities. Thus the
residues are compatible and determine one element of \(\mathbb Z_2\).
Every finite cylinder contains positive integers. This gives no positive
integer in the intersection of all cylinders.

A 2-adic integer has finitely many nonzero binary digits exactly when it
is a nonnegative ordinary integer: the finite digit sum proves one
direction, and the ordinary binary expansion proves the other. If the
word begins with an odd letter, this integer is odd and is not zero.
Cylinder uniqueness then makes it a positive realizer. Conversely a
positive realizer has the same residues at every length and equals the
2-adic seed. This proves the consumed I.5/(0.1) implication without L601's
wider equivalence to L527.

In \(z=x+1\), an odd step multiplies \(z\) by \(3/2\). If
\(d=v_2(z)\), there are exactly \(d\) consecutive odd steps, followed by
one even step \(z\mapsto(z+1)/2\). Hence
\[
 z_{j+1}=\frac{3^{d_j}z_j+2^{d_j}}{2^{d_j+1}}.
\]
If the next depth is again 2 or 3, the next \(x\) is odd. This proves
both directions of the unit-gap block/parity-word correspondence.
There is no conjugacy assertion about convergence of arbitrary integers.

Let \(D_j=\sum_{i<j}d_i\), \(N_j=D_j+j\), and
\(p_j=N_j+d_j=D_{j+1}+j\). Unrolling the block map gives
\[
 2^{N_J}z_J=3^{D_J}z_0+
 \sum_{j<J}3^{D_J-D_{j+1}}2^{p_j}.
\]
The 2-adic trajectory associated with the word has \(v_2(z_J)=d_J\);
therefore the left side tends to zero. The deposit exponents increase
by \(d_{j+1}+1\), either 3 or 4. Dividing by the odd factor and taking the
2-adic limit proves I.1:
\[
 \nu(W)=-1-\sum_{j\ge0}2^{p_j}3^{-D_{j+1}}.
\]
The limiting argument concerns the unique 2-adic orbit, so it does not
assume the existence of an ordinary positive realizer.

For I.2 write \(R_{t+1}=R_t+b_t2^t\), with \(b_t\in\{0,1\}\).
Substitution into the cylinder formula gives
\[
 2y_{t+1}=3^{\omega_t}y_t+\omega_t+3^{O_{t+1}}b_t.
\]
Reduction modulo 2 gives \(b_t=y_t+\omega_t\pmod2\); the same identity
gives the endpoint recursion. For I.3, a block lift changes the current
endpoint to \(y_{N_j}+3^{D_j}h\). Exactly \(d_j\) odd steps means
\[
 y_{N_j}+3^{D_j}h+1\equiv2^{d_j}\pmod {2^{d_j+1}},
\]
which has exactly the stated solution for \(H_j\). Its binary digits are
the consecutive lift bits. Finally \(z_j=2^{d_j}a_j\), with \(a_j\) odd,
gives \(z_{j+1}=(3^{d_j}a_j+1)/2\), and I.4 follows by valuation.
These statements determine a code from a seed; they do not allow fresh
code choices along an already fixed integer orbit.

## 2. Universal pair collapse and exact denominator forcing

Put \(\epsilon_{2j}=\xi_j\), \(\epsilon_{2j+1}=1-\xi_j\),
\(a_j=(-1)^{\xi_j}\), and \(\alpha=128/243\). For \(S_j=\sum_{i<j}\epsilon_i\),
\(S_{2j}=j\) and \(S_{2j+1}=j+\xi_j\). In the deposit sum take
\(x=8/9\), \(c=2/3\), so \(\alpha=cx^2\). Grouping the two terms in a pair
gives
\[
 -\nu-1=\frac49\left[
 \frac{(1+c)/2+cx}{1-\alpha}
 +\frac{1-c}{2}\sum_{j\ge0}a_j\alpha^j\right].
\]
Grouping is valid in \(\mathbb Z_2\), because term valuations tend to
infinity. The two coefficients simplify to \(154/115\) and \(2/27\).
Consequently, for every binary source,
\[
 \nu=-269/115-(2/27)F_2,\qquad
 z_0=-154/115-(2/27)F_2.                         \tag{U}
\]
At the first differing source position \(h\), the difference of the
series is \(\pm2\alpha^h\) times a 2-adic unit congruent to 1 modulo 128.
The valuation of the seed difference is exactly \(2+7h\). Later terms
cannot cancel that first difference.

If a positive integer realizes the balanced depth word, its block
coordinate \(z\) is divisible by 4. Equation (U) gives
\[
 F_2=A/230=(A/2)/115,\qquad A=-27(115z+154).
\]
Here \(115z+154\equiv2\pmod4\), \(154\equiv4\pmod5\), and
\(154\equiv16\pmod {23}\). Thus \(A/2\) is an integer coprime to 115.
This is SM0, including the exact denominator, not just a denominator
divisibility assertion.

For \(Q\in\Lambda_r\), put \(P=[QF]_{\le2r}\). Every remaining term has
degree at least \(3r+1\). Multiplication by the odd number \(243^{2r}\)
clears the denominators of both polynomial evaluations. Thus
\[
 M=A\,243^{2r}Q(\alpha)-230\,243^{2r}P(\alpha)\in\mathbb Z
\]
has \(v_2(M)\ge7(3r+1)+1=21r+8\).
Since \(0<\alpha<1\) as an ordinary rational number,
\[
 |M|\le (|A|+230)(\|P\|_1+\|Q\|_1)243^{2r}.
\]
This uses an ordinary absolute-value bound on an integer; it does not
identify the real and 2-adic values of the infinite series. If this bound
is strictly less than \(2^{21r+8}\), then \(M=0\). Equality at the bound
would not suffice. This is SM1.

From \(M=0\), coprimality gives \(115\mid N_Q\). But
\[
 N_Q=\sum_{k=0}^{2r}q_k128^k243^{2r-k}
     \equiv128^{2r}Q(1)\pmod {115}.
\]
The multiplier is a unit, proving SM2. There is no division by \(Q(\alpha)\).
In particular a zero evaluation cannot escape the implication. Reduction
of any kernel equation modulo 2 also proves that \(Q(1)\) is even; since
115 is odd, divisibility of \(Q(1)\) and of \(Q(1)/2\) is equivalent.

The generic norm bound is
\[
 \|P\|_1+\|Q\|_1\le(2r+2)\|Q\|_1
 \le(2r+1)(2r+2)H.
\]
For fixed \(c<5\), \(H\le2^{cr}\) makes SM1 hold at every sufficiently
large \(r\), after one hypothetical realizer \(z\) has been fixed:
\(21-2\log_2 243>5\). The threshold may depend on \(z\) and \(c\).
In SM(b), the forced linear functional vanishes on a full rational
spanning set and hence on the whole kernel. At deficient rank, \(r+1\)
vectors alone need not span it. The frozen formulation correctly retains
the full-kernel hypothesis.

## 3. The construction and its infinite unshifted witnesses

The zero positions of the base word are
\(o_n=n(n+3)/2-1\); adjacent zero gaps are \(n+2\) and never repeat.
The schedule is independent of all choices:
\[
 P_1=64,\quad L_m=\lceil P_m/2\rceil+1,\quad P_{m+1}=3P_m+L_m.
\]
The first copied tail has length 33. For later stages,
\[
 L_{m+1}\le(7P_m+9)/4\le2P_m.
\]
It therefore lies wholly inside \(W_m\). Induction shows that each base
position is used once in a fresh block and at most once in a copied
block. A segment contains at most one flipped position relative to its
base interval. Copying the actual tail is essential to this conclusion
and to cancellation; copying an unflipped ideal tail would be a different
construction.

For \(P=2r\), \(L=r+1\), the copied interval is \([2r,3r+1)\).
For \(P=2r+1\), \(L=r+2\), it is \([2r+1,3r+3)\).
In both cases it contains every index \(2r+1,\ldots,3r\), and \(L\le2r\).
On that interval \(a_j=-a_{j-L}\), with any inherited flip included.
Therefore \(Q=1+X^L\) has every required zero coefficient in \(QF\).
It has height 1 and sum 2. Since \(P_{m+1}>3P_m\), the selected \(r_m\)
tend to infinity. These facts hold for every complete choice sequence
and every stage, including stages with no eligible flip.

For these two-term polynomials, \(\|P_Q\|_1+\|Q\|_1\le4r+4\).
Fix one hypothetical realizer and its \(A\). The ratio
\[
 \frac{2^{21r+8}}{(|A|+230)(4r+4)243^{2r}}
\]
tends to infinity along the constructed levels, because
\(2^{21}/243^2>1\). SM1 and SM2 would then give \(115\mid2\).
This proves the direct AC/SM exclusion. No rank, jump designation,
height conjecture, L797 assertion, or statistical typicality enters it.

The source cursor before \(W_m\) is at most \(P_m\) and, after the first
stage, at least \(2P_{m-1}\). It tends to infinity proportionally to
\(P_m\). Runs near that cursor have lengths of order \(\sqrt{P_m}\),
with lengths tending to infinity. An interval of length \(P_m\)
therefore eventually contains a complete run of length at least 21.
The earlier-middle position is prescribed by the base interval and does
not depend on previous choices. Every sufficiently late stage supplies
an effective independent choice. Two choice sequences first differing
at such a stage differ at a literal output position. Thus AC has
cardinality continuum, not merely infinitely many words.

## 4. Agreement geometry and collisions in the correct clock

Consider an agreement of length \(R\), shift \(k>0\), later start
\(x=i_0+k\), and end \(n=x+R\). Cut at segment boundaries met by either
comparison interval and at both sides of each encountered flip.
Geometric growth permits at most \(2\log_2(n+2)+3\) segments. Allowing
six cuts per segment is already enough; the stated
\(16\log_2(n+2)+24\) bound on pieces is conservative.

All underlying base coordinates are below \(n\). On a piece of the same
segment type, the two base starts differ: fresh blocks use disjoint
intervals, copied blocks use disjoint fresh tails, and a positive
translation within one segment changes its base coordinate. Two
consecutive zeros in a matching piece would repeat a base zero gap at
different positions, which is impossible. An interval below \(n\) with
at most one zero has length at most \(2\sqrt{2n}+6\), by the quadratic
zero-position formula.

On a piece of opposite types, matching output letters require
complementary base letters. Away from the initial block, the base
coordinates are at least 31 and zero gaps are at least 9. A piece of
length \(\ell\) must therefore satisfy
\(\ell\le2(\ell/9+1)\), which forces the integer \(\ell\le2\).
Pieces meeting the initial block have length at most 64; isolated flip
pieces have length 1. It follows, uniformly over every choice sequence,
that
\[
 R\le(16\log_2(n+2)+24)(2\sqrt{2n}+70)=:f(n).
\]
Because \(f(n)/n\to0\), eventually \(R\le n/2\). Only then may one
replace \(n\) by at most \(2x\). This gives
\[
 R=O(\sqrt{x+1}\log(x+2))=o(x)
\]
with a constant independent of the choices and shift. The finitely
bounded small-\(n\) region also has bounded score. Thus
\(7R-\beta x\) has a uniform upper bound, where
\(\beta=5\log_2 3-7>0\). Assuming \(n\asymp x\) before this argument
would have been a gap.

For depths \(d_{2j}=2+\xi_j\), \(d_{2j+1}=3-\xi_j\),
\[
 D_t=5t/2+e_t,\quad N_t=7t/2+e_t,\quad |e_t|\le1/2.
\]
The two errors are the same. Consequently
\[
 N_{t+M}-D_t\log_2 3
 =\tfrac72M-\tfrac\beta2t+e_{t+M}-e_t\log_2 3.       \tag{C}
\]
The error is at most \((1+\log_2 3)/2\) in absolute value.

If \(t-s=2k\), the complete aligned pairs inside the left window give
a source agreement of length at least \(\lfloor M/2\rfloor-1\) and later
start at most \(t/2+1\). Thus \(M\le2R+3\) when such pairs exist, and
the main term of (C) is at most \(7R-\beta x\) plus a fixed constant.
Windows too short to contain a pair have bounded \(M\) directly.

If \(t-s=2k+1\), each complete left pair imposes
\[
 \xi_i=1-\xi_{i+k},\qquad 1-\xi_i=\xi_{i+k+1}.
\]
For \(k=0\), any even left index is impossible, and every window of
length at least two contains one. For \(k\ge1\), these equations imply
\(\xi_{i+k}=\xi_{i+k+1}\) on consecutive indices. They give a
shift-one source agreement of the same lower length and upper start
bounds. Formula (C) is again bounded.

This odd-shift case was the strongest attack on the collision assertion:
the construction deliberately creates long complementary factors.
Those factors do not turn into long odd-shift depth collisions without
also creating the equal source run just derived. The attack fails for
that explicit reason. No bound on anti-agreement lengths was assumed.

## 5. Placement, aperiodicity, and measure

The number of base zeros in any relevant interval below \(O(P_m)\)
is \(O(\sqrt{P_m})\). At the end of a copied block, that block alone
contributes \(L_m-O(\sqrt{P_m})-1\) zeros, out of \(P_m+L_m\).
At the end of the fresh block it alone contributes
\(2P_m-O(\sqrt{P_m})-1\) ones, out of \(3P_m+L_m\).
Thus the upper densities are at least \(1/3\) and \(4/7\), respectively.
These are different subsequences of endpoints; no simultaneous
natural-density assertion is made.

An eventually quadratic-progression symbol set, with leading coefficient
\(m/2>0\), has density zero. Finite changes preserve that fact. Positive
upper densities of both symbols therefore exclude both choices in QP.

Outside the initial block, a complete run of ones not touching a segment
boundary has length at least 10 in a fresh block, or length one in a
copied block. A middle flip of a run of length at least 21 leaves at
least ten ones on each side; its copied version adds an isolated one
among at least ten zeros on each side, unless a boundary intervenes.
Every fresh block after the initial block has length at least 128.
A length-55 window beginning at or after 64 crosses at most two segment
boundaries. At most four complete runs of lengths 2 through 9 can touch
those boundaries. The target \(b[0:55]\) contains all eight complete
runs of lengths 2 through 9, so it cannot occur there.

For TW, \(J_n=3n^2+9n+4\) is even. Each depth contributes positive drift,
since already \(2\log_2 3-3>0\); hence \(\rho_s\ge0\).
Unbounded \(H_n-\rho_s\) requires unbounded \(J_n\). The first three
letters of \(\mu(b)\) are 100. At an odd start of \(\mu(\xi)\), the first
two would force consecutive source letters to be zero and the third
would be one, a contradiction. An even-start occurrence of length
\(J_n\) therefore gives \(b[0:J_n/2]\) at a source start. Once
\(J_n\ge110\), this start is below 64. Unbounded lengths among finitely
many starts imply that one tail equals all of \(b\). Such a tail has
zero density of zeros, contradicting the proved positive upper density.
This checks the actual TW predicate, including its drift margin.

Fresh blocks contain complete base runs whose lengths tend to infinity.
One flip cannot bound all the remaining run lengths. A nonconstant
eventually periodic binary word has bounded runs, and an eventually
constant word has one symbol of upper density zero. Both possibilities
are excluded. In the stated Thue–Morse convention aligned pairs are
opposite, giving run length at most two. In the paperfolding convention,
the values at successive odd positive indices alternate: positions
\(4j+1\) have one fixed value and \(4j+3\) the other. Every four
consecutive positions contain two such opposite letters. This justifies
the bound three (and supplies the cross-block detail implicit in the
proof's abbreviated paperfolding sentence). Shifts and complements keep
bounded runs. None is an eventual AC tail.

A length-\(n\) prefix reaches \(O(\log n)\) stages and depends on at most
one binary decision per stage. Thus at most \(n^C\) cylinders of length
\(n\) cover AC for a fixed \(C\). Their fair Bernoulli measure is at most
\(n^C2^{-n}\to0\). The map from the compact binary choice space to words
is continuous, so its image AC is compact and Borel measurable.
This proves a null-set assertion despite cardinality
continuum; it is not used to exclude any specified integer seed.

## 6. J/J1/J2 and the remaining height interface

The kernel is saturated: if a nonzero integer multiple of an integer
vector is killed by an integer matrix, the vector is killed. Its
reduction modulo an odd prime injects with its full lattice dimension.
When \(M_r\) is full modulo that prime, its rational rank is also \(r\),
and the reduction equals the entire field kernel. A field vector of
nonzero coordinate sum therefore lifts to an integer kernel vector
with the same nonzero sum modulo the prime.

For J1, a row-space expression for the all-ones row is
\(\sum_{i=0}^{r-1}\mu_i a_{n-i}=1\), for \(r\le n\le3r\).
Subtract adjacent equations and let \(t\) be the first nonzero
coefficient. Division by \(\mu_t\) gives a recurrence of order
\(r-1-t\) for \(g_m\), valid from \(m=r+1-t\) through \(3r-t\).
This is exactly the defining range of
\(L_g(3r-1-t)\). A row dependence instead has right side zero and
gives \(L_a(3r-t)\le r-1-t\). Differencing a recurrence for \(a\)
gives \(L_g(N-1)\le L_a(N)\), with the first required equation at
\(m=L+2\). These prove all three clauses and the full/untrapped
consequence over any field.

The leading-zero parameter cannot be dropped. At \(r=3\), the window
`++++++++-` is trapped, while its entire difference window has a late
nonzero pulse and large complexity. Peeling \(t=2\) leaves the zero
truncation of order zero. This is an actual counterexample to the
unpeeled variant, not to J1.

The supplied J2 formulation is a quoted standard complexity-profile
theorem. The Massey primary print is absent. This examination does not
certify its printed theorem numbering, wording, uniqueness statement,
or exact update dichotomy against that print.

The weaker jump inequality actually needed by J can also be checked
without that import. Write a length-\(N\), order-\(L\) recurrence as
\(CF-P=O(X^N)\), where \(C(0)=1\), \(\deg C\le L\), and \(\deg P<L\).
At a strict jump let an order-\(L'\) recurrence for length \(N+1\)
be \(C'F-P'=O(X^{N+1})\). If \(L+L'\le N\), then
\(PC'-P'C\) has degree less than \(N\) and vanishes modulo \(X^N\),
so it is zero. Since \(C'\) is a unit power series, this forces the
old recurrence to extend through length \(N+1\), a contradiction.
Hence \(L+L'\ge N+1\); together with \(L'>L\), this gives
\(L'\ge N/2+1\). Complexity is nondecreasing by restriction of a
recurrence to a shorter prefix.

If these complexities were bounded, the nonempty affine spaces of
coefficients for one fixed padded order would be nested and would
stabilize in finite dimension. One recurrence would then work forever.
A recurrence taking values in a finite set has finitely many state
vectors and becomes periodic. For \(g\) over \(\mathbb Q\), integrating
one period gives constant integer drift in \(a\), which boundedness
forces to vanish. Over \(\mathbb F_p\), integration gives period \(pP\)
for \(a\) modulo \(p\); since \(1\ne-1\) for \(p=5,23\), this is an
actual eventual period for \(a\). Both contradict aperiodicity.

There are consequently infinitely many jumps. At a jump \(N\), set
\(r=\lceil(N+1)/2\rceil\). For every \(0\le t<r\),
\(3r-1-t\ge2r\ge N+1\), so the jump inequality gives
\(L_g(3r-1-t)\ge r\ge r-t\). J1 proves full rank and nontrapping;
the saturated-kernel argument gives the integer modular witness.
This independently verifies the implication used by J, while leaving
the explicitly absent primary-print boundary unchanged. The jumps for
the two primes need not coincide.

Here aperiodicity must exclude eventual periodicity. A source such as
\(1000\cdots\) is not periodic from its origin but has finite-support
differences and bounded complexity, so it defeats the weaker convention.
AC has the stronger property by section 5.

At such a full level, \(r+1\) independent integer vectors do span the
rational kernel. If the stated successive-minimum bound holds at
infinitely many such levels for some fixed \(c<5\), SM(b) applies.
No part of this argument proves that height hypothesis.

## 7. CM, end defects, EF28, and finite bounds

Choose a nonsingular \(r\)-column minor \(B\). Cramer's rule, with one
nonpivot free coordinate at a time, constructs \(r+1\) independent
kernel vectors whose coordinates are \(r\)-square sign determinants.
Subtracting one row from the others makes each determinant divisible by
\(2^{r-1}\). Division preserves integrality. Hadamard then gives
\(H_r=r^{r/2}/2^{r-1}\). Independence comes from distinct nonzero free
coordinates; these vectors need not be an integral lattice basis.
Since \(\log_2H_r=(r/2)\log_2r-r+1\), this is not an exponential bound
with fixed exponent for arbitrarily large \(r\).

For a period-\(r\) sign window with only its last letter flipped, folding
the polynomial coefficients by residue modulo \(r\) gives
\[
 Cb=-\delta q_0e_{r-1}.
\]
The columns not using the altered final letter include a nonsingular
circulant minor, so the level is full over \(\mathbb Q\).
For \(q_0=0\), invertibility gives \(b=0\). The \(r\) shifts
\(X^i(1-X^r)\), \(1\le i\le r\), form the resulting rank-\(r\)
height-one subkernel. For arbitrary \(q_0\), integrality of
\(-\delta q_0C^{-1}e_{r-1}\) is equivalent to \(g_0\mid q_0\), where
\(g_0\) is the lcm of the reduced denominators. The folded coordinates
can then be lifted to coefficient coordinates, so this is an exact
minimum positive \(q_0\), not merely a divisor obstruction.
Any rational spanning set must leave the \(q_0=0\) hyperplane and
therefore contains a vector of height at least \(g_0\).
The adjugate divisibility gives
\(g_0\mid|\det C|/2^{r-1}\).

The independently checked end cases give \(g_0=27,234,6208\) at
\(r=9,12,16\). Certified spanning bases of those same heights prove
equality for the \((r+1)\)-st sup-norm successive minimum. The four
specified interior defects have spanning height one; a nonzero integer
vector cannot have smaller height. Neither fact classifies arbitrary
defects or supplies an asymptotic height law.

For EF28, the displayed primitive vector satisfies
\(Cw=-2(13306782)e_{27}\), and its coordinates together with 13306782
have gcd one. Thus \(13306782\mid q_0\).
The stated exact-SP norm budget is
\(S_{28}=57\cdot58\cdot115=380190<13306782\). Every denominator pair
obeying that budget has \(q_0=0\), hence \(Q(1)=0\).
Modulo 5, \(\det C=3\), and summing the folded equation gives
\(-6Q(1)=-2q_0\). Choosing \(q_0=1\) in the field kernel proves
nontrapping. This is a finite counterexample to selection within that
specific norm budget. No existence theorem for SP pairs, no extension
placement assertion, and no asymptotic obstruction are imported.

SE follows by contrapositive from SM1 applied to every vector of a
rational spanning set. The matrix depends only on \(a_1,\ldots,a_{3r}\);
\(a_0\) can change \(P_Q\), but the uniform norm bound still applies.
For positive block coordinate \(z\), \(|A|+230=3105z+4388\).
Consequently every realizer of any completion with the specified
positions \(1,\ldots,3r\) must satisfy the displayed SE inequality.
Substituting the integer ceiling of CM gives SH at a designated jump
level. Exact power comparisons, not floating-point logarithms, certify
the examples \(z>2^{100},2^{182},2^{1310}\) at \(r=32,64,1800\).
The ceiling is checked on both sides. These are conditional finite
prefix bounds; no prescribed finite range is asserted to contain a
jump for every aperiodic source.

## 8. Separate irrationality implication and wall controls

At a splice, set \(k=L\), \(i_0=P-L\). There is anti-agreement for
at least \(L\) positions, so
\[
 7R-(i_0+k)\beta\ge7L-P\beta>(5/2)P,
\]
using \(L>P/2\) and \(0<\beta<1\). If the run never ended, the tail
would have period \(2L\), already excluded. Extend it to its first
right mismatch; its score only increases. The unbounded scores meet
exactly the antecedent of L797(c). Assuming that separate theorem,
\(F_2\) is irrational, and (U), with nonzero rational coefficient,
makes \(\nu\) irrational. The converse use of a real rational evaluation
is unnecessary. This is a conditional implication, not an audit of the
missing L797 proof.

For the \(3x-1\) twin use \(z^-=x^--1\). Odd steps multiply by \(3/2\);
the even step is \((z^--1)/2\). Its deposit sum is the negative of the
plus block seed, giving
\[
 z^-=154/115+(2/27)F_2,\qquad
 F_2=27(115z^--154)/230.
\]
With \(4\mid z^-\), the numerator divided by two is coprime to 115.
The same order, absolute-value and modular arguments exclude twin
realizers on AC. The inhabited twin orbit \(5\to7\to10\to5\) has
parity word \((110)^\infty\) and constant depth two. Its code is all
zeros and is not pair-balanced, so it is outside the assertion.

Removing the even-step deposit deletes the entire series contribution
in the seed formula; the homogeneous block seed is zero and the
corresponding literal coordinate is \(-1\). There is then no nonzero
coefficient allowing a realizer to force the SM0 value of \(F_2\).
The argument therefore does not purport to exclude a deposit-free
model by the same denominator calculation.

For the all-plus source, every kernel vector has \(Q(1)=0\), and
\(F_2=243/115\) satisfies \(243N_Q=115N_P\).
For the alternating source, the kernel condition is \(Q(-1)=0\);
\(Q=(1+X)h\) may have nonzero sum and \(F_2=243/371\) has the different
denominator. These exact periodic controls test the arithmetic in both
directions. They prove neither general irrationality nor a claim about
all aperiodic sources.
