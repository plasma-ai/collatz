---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction
desc: |
  Marking the last step of each odd run gives a contracting parity factor.
  A rational marked origin would bound every original odd depth.
  Exact coupled carries and positive endpoint splices do not supply that
  rationality; odd-denominator lattice spikes also defeat a generic
  short-vector argument. The fixed-orbit arithmetic input remains open.
tags: []
sources: []
research_state: blocked
review_status: unreviewed
created: 2026-10-21T07:33:41Z
updated: 2026-10-26T08:32:37Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction/evidence/_index|evidence/]]: Exact finite checks of the paired carries, run compression, rational
marker controls, endpoint denominator growth and odd-denominator
reconstruction spikes, including globally checked pd convergent controls.

***

This is an alternative to supplying mechanical events in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY sketch]]. Fix a positive integer `n`, write `x_t=T^t(n)` and
`w_t=x_t mod 2`, and mark the last odd step of each odd run:

\[
 b_t=w_t(1-w_{t+1}),\qquad H(n)=\Phi(b_0b_1\ldots).
                                                        \tag{1}
\]

Here `Phi` sends a parity sequence to its unique 2-adic origin.
The proposed implication is rationality of `H(n)` followed by bounded
odd depths, which would remove DEEP without a mechanical inventory.
Rationality for a fixed positive CARRY orbit is **unproved**. The
attempts below do not move that forcing link, and neither branch of
CARRY is excluded. The new derivations and controls are author-recorded
project work of Plasma AI, without independent verification.

## The factor and its quantitative consumer

The rule `f(10)=1`, with all other two-letter inputs sent to zero,
commutes with the one-sided shift. Consequently

\[
 H(Tx)=T(H(x))\quad(x\in\mathbb Z_2).                    \tag{2}
\]

This is the elementary intertwining in Kraft--Monks, Section 1 and
Lemma 16 of the February 10, 2010 manuscript. The
[[../library/kraft_monks_2010_shift_endomorphisms/theorem_1|source's
quotient theorem requires surjectivity and supplies no rational-origin
preservation]]. This particular rule is not onto: its output never
contains `11`. The construction and Lemma 16 were read in the held
transcription; the proof here uses only the displayed shift identity.
No theorem about rational preservation is imported. For comparison,
the [[../library/monks_yazinski_2004_autoconjugacy/theorem_2_1|different
complement operation has rational preservation equivalent to an open
periodicity assertion]]. That source statement is a warning about
arithmetic scope, not a premise proving anything about (1).

There is a direct quantitative consumer. If `H(n)=a/q` with `q>0`
odd, then every odd point of the original positive orbit has depth `d`
satisfying

\[
                  2^{d-1}\le 2|a|+4q.                  \tag{3}
\]

Indeed the marked word has no adjacent ones. Its three possible
two-step affine maps have `(slope,intercept)` equal to
`(1/4,0)`, `(3/4,1/2)`, and `(3/4,1/4)`. Therefore
`|T^(2j)(a/q)| <= (3/4)^j |a/q|+2`, and all iterates have absolute
value at most `2|a/q|+4`. Their reduced denominators divide `q`:
the parity guard at each step makes division by two integral in
`q^(-1) Z`.

At an original odd point of depth `d`, the marked tail begins
`0^(d-1)1`. This forces
`v_2(H(x_t))=d-1`. Writing `H(x_t)=a_t/q`, its numerator is nonzero
and has absolute value at least `2^(d-1)`. The real bound gives (3).
Every positive odd run is finite, so the asserted marker really occurs.
This proves bounded depths without assuming periodicity of the original
word or integer-valuedness of `H`.

For instance exact backwards evaluation on convergent orbits gives
`H(3)=10`, `H(7)=68`, `H(9)=271/3`, and `H(37)=1087/3`.
The denominator cannot be bounded independently of the seed. If
`3` does not divide `n`, choose `1<=k<=6` so that
`n'=(2^(k+1)n-1)/3` is a positive integer not divisible by three.
Such a choice follows from the powers of two modulo nine. The actual
prefix is `1 0^k`, and

\[
 H(n')=\frac{2^{k+1}H(n)-1}{3}.                         \tag{4}
\]

Starting at `37`, whose marked denominator is three, this produces
reduced denominators `3^2,3^3,...`. The seeds are distinct and
convergent, since each reaches its predecessor. This rejects a
seed-independent denominator cap, not a bound depending on one fixed
divergent seed.

## The reconstruction obligation

Retain both carries on the same actual word:

\[
 \begin{aligned}
 O_m&=\sum_{t<m}w_t,&C_{t+1}&=3^{w_t}C_t+w_t2^t,\\
 R_m&=\sum_{t<m}b_t,&M_{t+1}&=3^{b_t}M_t+b_t2^t,
 \end{aligned}\qquad C_0=M_0=0.
                                                        \tag{5}
\]

They satisfy `2^m x_m=3^(O_m)n+C_m` and

\[
 h_m=[-M_m3^{-R_m}]_{2^m}=H(n)\pmod{2^m},\qquad
 \Lambda_m=\{(a,q)\in\mathbb Z^2:a-qh_m\equiv0\pmod{2^m}\}.
                                                        \tag{6}
\]

The first `m+1` actual parities determine `h_m`. The lattice has
determinant `2^m`. If `h_(m+1)=h_m+epsilon_m 2^m`, then a vector
`(a,q)=k(2^m,0)+q(h_m,1)` survives the next precision exactly when
`k=epsilon_m q mod 2`. This constructs the index-two update; it
does not bound a short vector with odd `q`.

A sufficient arithmetic input would be constants `B<infinity` and
`eta<1/2`, depending only on the fixed CARRY seed and its `V`, and
vectors `(a_m,q_m) in Lambda_m`, with `q_m>0` odd, for every
sufficiently large `m`, such that

\[
             \max(|a_m|,q_m)\le B2^{\eta m}.             \tag{7}
\]

Then `2^m` divides
`a_m q_(m+1)-a_(m+1)q_m`, whose absolute value is at most
`2B^2 2^(eta(2m+1))<2^m` eventually. The fractions stabilize, and
their common value is `H(n)`. More generally cofinal precisions `m_j`
work if their adjacent heights obey
`2 H_j H_(j+1)<2^(m_j)` eventually. Separate small-height observations
on an arbitrarily sparse set do not supply this condition.

No estimate (7) follows here from `Div`, `H2` or `NT`. It is a
sufficient new arithmetic obligation, not a proved weakening of the
original forcing problem. The following attempts test specific ways
of constructing its vectors.

## Coupled carries: the missing cancellation is explicit

Put `E_m=O_m-R_m` and `D_m=C_m-3^(E_m)M_m`. The exact update is

\[
 D_{m+1}=\begin{cases}
 D_m,&w_m=0,\\
 3D_m+2^m,&w_m=1,\ b_m=0,\\
 3D_m+(1-3^{E_m})2^m,&b_m=1.
 \end{cases}                                           \tag{8}
\]

The interior-odd deposits are positive, while the run-end correction
contains the accumulated factor `3^(E_m)`. It cannot be discarded
when the original `3^(O_m)` multiplier is replaced by `3^(R_m)`.

Matching the homogeneous multiplier by assigning the marked endpoint
the value `3^(-E_m)x_m` gives the rational reconstruction

\[
 P_m=n+\frac{D_m}{3^{O_m}}
     =\frac{2^m x_m-3^{E_m}M_m}{3^{O_m}},\qquad
 P_m\equiv H(n)\pmod{2^m}.                             \tag{9}
\]

If `E_m>0` and `3` does not divide `x_m`, the numerator in (9)
is not divisible by three. Its reduced denominator is **exactly**
`3^(O_m)`. Every positive integer orbit is prime to three after its
first odd step. On DEEP, `E_m>0` eventually, and on global NT,
`3^(O_m)/2^m` tends to infinity. Thus this specific reconstruction
has height greater than `2^m` eventually on the target face. It
cannot satisfy (7).

This rejects the proposed homogeneous matching construction on the
actual target's own hypotheses. It does not reject all vectors of
`Lambda_m` or rationality of `H(n)`. For example it has unbounded
denominators even on the orbit of `3`, where `H(3)=10` is integral.
The repair needed is a different rational endpoint with proved
cancellation, not an estimate that ignores `D_m`.

## An integer endpoint splice repairs only one block

A distinct candidate keeps the actual integer endpoint instead:

\[
                 A_m=\frac{2^m x_m-M_m}{3^{R_m}}.
                                                        \tag{10}
\]

This is also a reconstruction of `H(n)` modulo `2^m`. Let `s_i`
be consecutive maximal odd-run starts, assume `s_0=0`, and write
`x_(s_i)+1=2^(d_i)u_i`. If the following even gap has length `g_i`,
then `s_(i+1)-s_i=d_i+g_i` and

\[
 2^{g_i}x_{s_{i+1}}=3^{d_i}u_i-1,\qquad
 3H(x_{s_i})=2^{d_i+g_i}H(x_{s_{i+1}})-2^{d_i-1}.
                                                        \tag{11}
\]

For a single block, substituting the integer `x_(s_(i+1))` on the
right gives

\[
 \frac{2^{d_i+g_i}x_{s_{i+1}}-2^{d_i-1}}3
   =3^{d_i-1}(x_{s_i}+1)-2^{d_i-1}.                    \tag{12}
\]

The division by three cancels. The numerator retains the large
factor `3^(d_i-1)`: the apparent compression is not a height decrease.
Across successive blocks, where `R_(s_i)=i`, the exact splice is

\[
 A_{s_{i+1}}-A_{s_i}
  =\frac{2^{s_i}}{3^i}
   \big((3^{d_i-1}-1)x_{s_i}+3^{d_i-1}-2^{d_i-1}\big).
                                                        \tag{13}
\]

The bracket is zero at `d_i=1` and positive at `d_i>=2`. Hence these
endpoint splices increase monotonically in the ordinary real order;
their 3-adic denominators need not stabilize.

An exact positive finite family tests the latter failure. For any
`r>=1`, choose a positive `q=2 mod 4` with `16^r q=19 mod 11`,
large enough for positivity, and put

\[
 n=\frac{16^r q-19}{11},\qquad
 x_{4i}=\frac{16^{r-i}27^i q-19}{11}\quad(0\le i\le r).
                                                        \tag{14}
\]

Its actual prefix is `(1110)^r`: for `i<r` the displayed `x_(4i)`
is `7 mod 16`, and the endpoint is odd. The repetition numerator
has valuation `v_2(-11n-19)=4r+1`, so exactly `r` full copies
occur. Every displayed run has `d_i=3,g_i=1`, and for `i>=1`
one has `x_(4i)=1 mod 3`. The bracket in (13) is then
`8x_(4i)+5=1 mod 3`. Since `A_4=9n+5` is integral, induction shows
that `A_(4i)` has reduced denominator exactly `3^(i-1)` for
`1<=i<=r`. Moreover `C_m>=M_m`, directly from (5), gives
`A_(4i)>=3^(2i)n`, so its reduced numerator is at least
`3^(3i-1)n`.

Thus a correct cancellation at the newest block is insufficient to
preserve earlier divisibilities. These are genuine positive finite
orbit segments, not a divergent-orbit counterexample. The construction
does not refute a fixed-orbit bound or every choice of endpoint.
Reopening this splice requires new control of the accumulated 3-adic
residue errors in (13) on one actual infinite orbit.

## Odd denominators defeat a generic short-vector step

The determinant of `Lambda_m` alone does not supply a square-root
height bound with odd denominator. At any positive start
`n=2^d u-1`, `u` positive and odd, the first marker is at `d-1`.
Thus `h_d=2^(d-1)`, and every odd `q` forces

\[
 a\equiv2^{d-1}\pmod{2^d},\qquad |a|\ge2^{d-1}.       \tag{15}
\]

The minimum odd-denominator height is exactly `2^(d-1)`, attained
with `q=1`. In contrast `(0,2)` is a very short lattice vector.
Reducing that even-denominator vector loses one bit of precision.

This issue also appears after a bounded-depth opening. Take
`n_k=12*8^k-5`, `k>=1`. Its actual prefix is `(110)^k 1110`, since
`x_(3j)+5=12*9^j*8^(k-j)` for `0<=j<=k`. The marked prefix agrees
with `(010)^infinity`, whose origin is `2/5`, through position `3k`;
it first differs at `3k+1`. At precision `m=3k+2`, every vector
`(a,q) in Lambda_m` with odd `q` therefore satisfies

\[
 v_2(5a-2q)=m-1,\qquad
 \max(|a|,q)\ge\frac{2^{m-1}}7.                        \tag{16}
\]

Nevertheless `(4,10)` lies in this lattice for every `k`. The
initial depth is two, and the initial pd inequality with `V=2`
holds through the displayed prefix. For `1<=k<=8`, the exact
controls additionally follow the orbit to `1` and check that time
zero is pd for its entire future. These are convergent controls;
they do not satisfy Div or global NT. No conclusion about (7) with
an arbitrary seed-dependent `B` follows from them.

The lesson is narrower and decisive for this attempted argument:
an unqualified short lattice vector cannot be reduced and consumed
at its original precision. A replacement must control the odd
denominator at every needed precision, including the large spikes.

## Standing, failed attempts and the remaining choice

The rationality consumer (3), reconstruction implication (7), coupled
recurrences, and scoped failures above are proved here at author
standing. They establish no arithmetic preservation on a positive
divergent orbit. The attempted proof of that preservation failed in
three distinct places: homogeneous matching keeps the full original
denominator; actual endpoint splicing loses prior divisibilities; and
lattice reduction can return an unusable even denominator.

These failures decide against continuing with those three constructions
unchanged. They do not prove that the marker route is impossible.
There is no retained construction of odd-denominator vectors satisfying
(7), nor a presently justified repair from `H2` or `NT`. A new attack
on this coordinate needs actual arithmetic information coupling the
two carries, beyond the identities (5) and (8). Merely asking for
rationality, or computing more convergent marker values, leaves the
hardest gap unchanged. The event-supply and all-depth SAT obligations
of the combined sketch remain available independently of this route.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction/evidence/_index|exact
controls]] compare the formulas with literal iteration, enumerate the
small odd-denominator minima, and retain the specified witnesses.
They test no divergent orbit, cofinal inventory or infinite height gap.

## Universal integer preservation has a separate obstruction

[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_index|L4280]]
proves at author standing that a finite block map sending every positive
integer whose orbit reaches 1 to a positive integer must be a projection, hence
a forward iterate of T. Thus a nonlinear finite-window rule cannot provide
a globally positive-integer-preserving descent operation. Its proof uses
complete positive inverse chains and a variable zero gap, not an extension
of a finite rule census.

[[theory/g2_divergence/L4281_continuous_positive_integer_commutant/_index|L4281's compactness corollary]]
extends this obstruction to every continuous map on all of
\(\mathbb Z_2\) that commutes with T and sends that basin to positive
integers. A uniform finite window follows from continuity and commutation.

That classification leaves the present rational-origin question open. The
run-end marker already has the nonintegral rational value H(9)=271/3;
rationality on one fixed CARRY orbit is a different preservation obligation.
Neither that orbit-specific obligation nor L528 is refuted by the universal
integer-preservation barrier.
