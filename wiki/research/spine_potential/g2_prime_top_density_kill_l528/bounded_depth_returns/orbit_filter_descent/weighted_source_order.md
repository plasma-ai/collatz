---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order
title: "Weighted original-source descent"
desc: "A pd-compatible integer order pays larger sources with small odd parts; literal guarded constructions repair a fixed source obstruction, leaving arbitrary-H2 coverage open."
tags: []
sources: []
created: 2026-10-27T08:00:00Z
updated: 2026-10-27T16:02:42Z
---

# Weighted original-source descent

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|whole-L528 sketch]]
needs a literal divergent H2 source below a minimum. Ordinary size and
completed height each reject some useful inverse branches. An alternative
integer height rewards depth at the original output source:

\[
n+1=2^d u\quad(u\text{ odd}),\qquad J(n)=2^d u^9.
\]

The following implications are author-recorded, tier 0. They do not
prove L528 or assert a new independent verification warrant.

## The replacement sketch

If divergent H2 positive integers exist, choose one minimizing $J$.
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523 proves that this minimum exists, is pd, and is three modulo four and not two modulo three]].
The proof uses the ternary growth bound and the exact inequality
$3^{27}<2^{43}$. It does not use finite completion. A bounded value of
$J$ gives a finite set of possible ordinary sources, even though some
can be larger than the original input.

The constructive task is to supply sources in the fixed finite bank

\[
\mathcal B(n)=\{2^a v-1>0:\ v\text{ odd},\ 2^a v^9<J(n)\}.
\]

There are two sufficient forms. One may supply a single
$m\in\mathcal B(n)$ whose literal orbit is divergent H2. Alternatively, supply
$m_j\in\mathcal B(n)$ with actual growing endpoints
$T^{r_j}(m_j)\to\infty$ and later times $s_j\ge r_j$ satisfying
$D(T^{s_j}(m_j))\le W$ for one fixed full-envelope bound. L4523
extracts a single divergent H2 member of the bank and contradicts the
minimum. No common endpoint with the original orbit is required.

A common endpoint is also a valid way to supply the contradiction.
Minimality applies to the entire divergent H2 set and to each of its
grand orbits. It does not prohibit proving that an explicit smaller
member lies in the same grand orbit: that would contradict the
assumed minimum, just as a smaller member in a different grand orbit
would. A classification of operations as merges must therefore be
kept separate from any original-source price bound.

**Open supplier.** The unrestricted counterexample-conditioned supply
statement is equivalent to L528: it contradicts a minimum when the
counterexample set is nonempty, and is vacuous when that set is empty.
No strictly weaker keystone is claimed. The tool added by the height is
the enlarged but finite bank and its compatible pd normalization.

## Keeping one minimum while choosing the exponent

An alternative chooses the minimum in the order $(u(n),d(n))$, with
the odd part first. [[theory/g2_divergence/L4532_stable_height_minimum/_index|L4532 proves that this same ordinary source minimizes every J_p for all sufficiently large integer exponents p]].
Thus a construction with smaller odd part may choose its exponent
after the source has been fixed. The pd and elementary congruence
conditions still follow from L4523. A statement proved only for a
minimum of $J_9$ must be checked again before being used for this
different minimum.

The lexicographic order has infinite sublevels. For example all
$2^a-1$ have smaller odd part than $95$. It therefore supplies no
finite-bank extraction for a sequence of sources with unbounded depth.
A direct complete divergent H2 source is sufficient, while a varying
source construction must retain one fixed proper-height bank.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/transport_scope|rough-source identity]]
gives a useful necessary restriction: if $x+1=2^i3^j w$ with
$\gcd(w,6)=1$, the source $2^{i+j}w-1$ joins $T^i(x)$ and
has odd part $w$. A minimum must also satisfy the depth tie-break
when the odd parts agree. These restrictions do not rule out proving
a cheaper joined source from further hypotheses; that would prove
the contradiction being sought.

## A fixed original obstruction can be paid

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/periodic_constants|periodic-constant analysis]]
contains the exact finite obstruction $n=15775$, $y=35797=B(T^9n)$:
no positive $m<n$ has $y$ in its literal forward orbit. That does not
exclude the source

\[
m=2932735,
\]

whose literal sixty-five-step word reaches $y$. Its initial depth is
$14$ and its odd part is $179$, whereas $n$ has depth $5$ and odd
part $493$. Hence

\[
\frac{J(m)}{J(n)}=2^9(179/493)^9<\frac1{16}.
\]

[[theory/g2_divergence/L4524_weighted_original_source_pullbacks/_index|L4524 proves this as a uniform construction]]
on $n=15775+2^{14}3^{30}k$, $k\ge0$, with
$m=2932735+17\cdot2^{65}k$. Its ordinary source coefficient is
$17\cdot2^{51}/3^{30}>1$. On a whole controlled B future it
increases completed height as well. The descent is specifically in $J$.
The finite values alone are not divergent examples.

## A shorter original guard

On $n\equiv1439\pmod{2048}$, the input has initial depth five,
then depth two, and the required following odd lookahead. The target is

\[
y=B(T^6n)=\frac{4131n-1213}{2048}.
\]

The eleven-bit word $11010100110$ gives the rational precursor
$z=(17n-14)/3$. Adjoining $h$ initial odd steps gives

\[
m_h+1=\frac{2^h(17n-11)}{3^{h+1}}.
\]

The original integrality guard is $3^{h+1}\mid17n-11$; it is a
condition on the fixed ordinary input. For $h=4$, this is
$n\equiv115\pmod{243}$ and

\[
m_4=\frac{272n-419}{243}>n,\qquad
J(m_4)<J(n)/64.
\]

The complete literal output word is $111111010100110$. L4524 proves
its arithmetic identity on the whole joint cylinder. If the input tail
from $T^6n$ stays in the entire unit-gap depth-$\{2,3\}$ language,
the B output is divergent H2 and so is $m_4$.

For $h=5$, the source is $(544n-1081)/729$ and the guard is
$n\equiv601\pmod{729}$, exactly the ordinary descent of
[[theory/g2_divergence/L4501_original_prefix_phase_pullback/_index|L4501]].
Thus the height accepts one fewer inverse odd step and two further
ternary lifts modulo $729$. It does not prove that any hypothetical
minimum has one of these guards or this future profile.

## Rational constants near the negative fixed point

Trying to make every affine source have constant $-1$ cannot reach
these targets. Under the real branch maps $x/2$ and $(3x+1)/2$,
every reachable negative value from $-1$ is $-2^{-j}$ for some
$j\ge0$. The odd branch fixes $-1$, sends $-1/2$ to $-1/4$,
and sends $-2^{-j}$ with $j\ge2$ to a positive value; the even
branch halves. Once nonnegative, an iterate stays nonnegative.
Neither target constant $-1213/2048$ nor $-677/16384$ has that
form. So no affine formula $an-1$ reaches either displayed target
by a fixed finite branch word.

The successful family has instead

\[
m_h=\frac{17\cdot2^h}{3^{h+1}}n
     -1-\frac{11\cdot2^h}{3^{h+1}}.
\]

Its rational constant approaches $-1$ and lies outside that exact
constant obstruction. This explains why a small odd part can be bought
without requiring an unattainable exact constant. For a fixed $n$,
however, $h\le v_3(17n-11)-1$. Arbitrarily high denominator
refinement is not available at one original integer.

## A profile change removes the ternary guard

Suppose the original parity word begins

\[
111110\,(110)^k\,1110\,110\,11,
\qquad 1\le k\le9.
\]

At the first depth-three endpoint after the displayed depth-two
returns, the B output has depth three and $v_3(B+1)=3$.
Three inverse odd steps therefore give the ordinary integer

\[
m=\frac{17\cdot3^{2k-1}(27n+59)}{2^{8+3k}}-2,
\qquad d(m)=6,
\]

with $T^3m=B(T^{6+3k}n)$ and $J(m)<J(n)$.
[[theory/g2_divergence/L4526_profile_change_source_pullbacks/_index|L4526 proves the complete source construction without a ternary congruence]].
For $k=5,6,7,8,9$, it has $m>n$; the weighted height is
essential. Under the whole D23 future from that endpoint, the
source is divergent H2 and contradicts a $J$ minimum.

For the fixed exponent nine, at $k=10$,
the actual positive input $17948509257119$ gives the literal
source $34834138427455$, with larger $J$. A finite local
change of profile does not yet pay every wait from the original
minimum.

[[theory/g2_divergence/L4529_changed_phase_pullback_boundary/_index|L4529 proves that nine is the exact boundary within the original allowance of 5+2k odd steps]],
at every inverse-word length. It treats the changed negative shadow
$-35/8$, including the cases where its depth differs from the
positive source's depth. The complete reduction contains 65 rational
shadows and twelve short or depth-mismatch words. Extra odd steps
and different height exponents remain outside this exclusion.

At the tenth delay the same source has a smaller odd part. Its
odd-part ratio decreases with $n$, and its maximum on the whole
binary cylinder is $544283412929/560890914285$.
[[theory/g2_divergence/L4532_stable_height_minimum/_index|L4532 proves that every exponent p at least twenty-four pays this entire cylinder without a ternary guard]].
Every admissible integer exponent through twenty-three fails for this
formula. In particular the three-divisible input $88317253434783$
has the paid $J_{24}$ source $171404509845823$.
This is a change of minimum, not a $J_9$ payment. At delay eleven
the same depth-six source has larger odd part as well as larger
depth, so increasing the exponent does not repair it.

## An original arithmetic repair at the tenth delay

For

\[
n\equiv48543\pmod{2^{17}},\qquad
n\equiv98382046\pmod{3^{17}},
\]

the source

\[
m=\frac{570425344n-490489795}{129140163}
\]

has depth nine, reaches $B(T^9n)$ in 39 literal steps, and
satisfies $J(m)<J(n)/6000$.
[[theory/g2_divergence/L4530_guarded_tenth_delay_source/_index|L4530 proves this whole guarded family]].
Its input $n=53132881345951$ has the tenth-delay prefix above
and gives $m=234693385972223$. The same source reaches the
later B exit after 66 steps and 42 odd steps. The additional 17
odd steps carry precisely the original ternary guard.

This guard lies in the one-modulo-three class allowed by the elementary
minimum conditions. Compatibility is not a proof that a hypothetical
minimum lies in this class. The join is to the B companion and still
needs its entire D23 future. Arithmetic coverage of the other original
classes remains open.

## A guarded source in the three-divisible class

For $n\equiv15775\pmod{2^{14}}$ and $n\equiv129\pmod{729}$,

\[
m=\frac{4352n-2265}{729},\qquad
m+1=\frac{256(17n-6)}{729}.
\]

[[theory/g2_divergence/L4533_three_divisible_companion_guard/_index|L4533 proves that this depth-eight source reaches B(T^9 n) in 22 literal steps and has J_9(m)<23J_9(n)/40]].
Its odd-part ratio is below $544/729$, so every larger integer
exponent pays as well. The guard is derived from
$729\mid17n-6$ and consists of multiples of three. Its least
joint representative is $n=10321311$, $m=61616383$.

The first eight source steps reach $153n-55$, so this construction
preserves an expensive intermediate excursion. It still requires the
whole D23 future from the B input; neither an arbitrary ternary class
nor an arbitrary H2 profile is covered.

## Moving through repeated depth-two returns has an exact obstruction

For an original prefix $111110(110)^{k+2}11$, put
$y=B(T^{6+3k}n)$. Then

\[
y+5=\frac{4131}{2048}(9/8)^k(n+59/27).
\]

[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/_index|L4525 proves that every smaller-J integer ancestor of y must use more than 5+2k odd steps]].
There is no inverse-word length cap or intermediate-height cutoff
in this conclusion. The original prefix contains precisely that
many odd steps before the endpoint is transformed.

The proof evaluates the same inverse word at the common negative
target $-5$. With no extra odd steps, integrality at the original
positive source forces a dyadic affine coefficient and constant;
the resulting rational shadow has denominator at most $27$.
A signed-orbit product bound then reduces every potential smaller
source to 21 rational shadows. Complete exact orbits eliminate
18; the remaining three have a nondyadic constant and cannot
come from an integer source. This is an all-length obstruction to
this proposed repair, rather than a larger finite inverse census.

The obstruction distinguishes two live constructions. A changed
profile can supply the source of L4526. Staying within the repeated
depth-two segment requires additional original ternary divisibility
or an operation other than this B pullback. Neither possibility
is excluded by L4525.

## Restricted repairs do not supply the missing whole future

[[theory/g2_divergence/L4527_guarded_d23_affine_companions/_index|L4527 gives two further literal finite-state companions]]
at phase $0(110\mid1110)^\infty$:
$y=(29x-7)/81$ on $x\equiv17\pmod{81}$ and
$y=(91x+19)/243$ on $x\equiv152\pmod{243}$.
Their positive integer outputs are divergent H2 under that entire
future. These phase contractions do not pay the earlier original
source. Their finite output-language products also do not provide
a closed iteration of the known machines.

The alternative direct acquisition of the phase
$x\equiv189\pmod{206}$ has a separate exact limitation.
[[theory/g2_divergence/L4522_single_phase_acquisition_measure/_index|L4522 bounds finite-dictionary density and product Haar measure]]
under a final inverse-price cap, while preserving expensive
intermediate excursions. It neither puts an actual hypothetical
counterexample outside the covered set nor gives an ordinary
upper-density bound for the infinite union.

A fixed bank can separate a paid endpoint from a later full-depth
exit, as the consumer above permits. However,
[[theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/_index|L4528 gives arbitrarily long ordinary source-minimum histories in which all three nearby sources stay cheap but have no prompt shallow full exit]].
The sources $n-2,n-4,n-6$ have instantaneous depths $2,1,0$
at a cut where the input's full envelope is six, yet their first
full exits can be arbitrarily late. This refutes a uniform waiting
rule from those local constants. It leaves open the joint supply
of affordable endpoints and arbitrarily delayed exits on one fixed
member of the bank, conditioned on a divergent global minimum.

## Remaining links and the next constructive test

The proper-height minimum and its fixed-bank consumer are proved. The
stable lexicographic minimum supplies a separate direct-source route.
The retained guarded operations and the profile-change sources through
delay nine for $J_9$, or delay ten for $J_{24}$, are proved. Their
literal continuation and H2 consequence are proved under the entire
D23 hypothesis. Original-source coverage
for arbitrary H2 profiles is open. No property of the numerical or
completion minimum, such as $T^t(n)\ge n$ or $P_n(t)\ge1$, is
assumed for a $J$ minimum.

The remaining constructive link is to obtain the needed arithmetic
restriction or to pay an arbitrary change of return profile at the
same original input. Moving the fixed B endpoint within a long
depth-two segment does not remove the odd-step deficit for $J_9$;
retuning the exponent repairs the tenth delay but not the next delay
of that same formula. A source
$m=2^a v-1$ follows $a$ literal odd steps to $3^a v-1$.
This makes low-odd-part acquisition an exact inverse problem. A fixed
proper-height cap gives finitely many source candidates, while an
odd-part bound alone does not. A candidate still needs growing endpoints and full future
shallow exits, or a proved infinite recoding. Merely increasing the
source prefix depth or observing a long output prefix supplies neither.

A separate literal source is $m=(544n-23341)/6561$ on the original
guard $n\equiv658\pmod{6561}$ and the specified depth-five D23
cylinders. It has $d(m)=2$ and odd-part ratio below $4352/6561$,
so payment is already strict for every positive exponent. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_transport/_index|adaptive transport construction]]
aims at its remaining whole future. Fixed normalized real slopes fail
on an explicit cylinder, while increasing normalized slopes gives
nonpositive resets and a valid conditional consumer. A forced long
odd run refutes width twelve with output edges at most four; edges
at most eight repair the same ordinary pair through a retained finite
prefix. Proving a single eventual bound and bounded normalized slopes
at every horizon of one fixed pair remains open, as does original
guard coverage. This construction does not require a common endpoint.

Allowing polynomial operations with unbounded coefficients and clocks
does not automatically construct a continuation.
[[theory/g2_divergence/L4531_polynomial_transport_cancellation/_index|L4531 proves a centered cancellation condition for exact polynomial branch transport with one fixed coefficient denominator]].
On a divergent positive input a quadratic must have the form
$F_t(X)=y_t+a_t(X-x_t)^2$. On an entire D23 input a cubic
also has at most one nonconstant centered monomial. The value $y_t$
still needs a literal positive integer source with the required future
and price. Growing denominators, higher degrees and identities imposed
only at the actual point are outside that necessary-condition theorem.

The [[theory/g2_divergence/L4524_weighted_original_source_pullbacks/evidence/_index|guarded-source checks]]
replay the two original guarded families, long finite controlled futures,
and the pd-normalization inequality. The
[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/evidence/_index|negative-shadow and profile checks]]
retain the complete finite reduction, the nine uniform cylinders and
the failed tenth delay. Both entry points check the cousin maps. The
signed positive cycle is fixed by B, and the quinary B coefficient is
negative. The unrestricted finite-bank argument alone discriminates
neither control; the literal positive ternary construction does.

## Exact first tests of the remaining extensions

For a one-state rational return map $F(x)=ax+b$, let an input
$1^d0$ produce $1^j01^{d-j}$. Its carry is

\[
C(d,j)=3^d+3^{d-j}2^j-2^{d+1}.
\]

The depth-two and depth-three identities force
$a=(11C(2,j_2)-C(3,j_3))/36$ and $b=5a-C(2,j_2)$.
There are exactly twelve choices. On a return after a previous
unit-gap return the input is $31$ modulo $36$, which makes these
maps integral. At $n=88317253434783$, start at $T^6n$ and follow
the next twelve returns, with depth two ten times and then depths
three and two. Every map's initial and intermediate output points
fail to pay $J_9(n)$. This finite observation says nothing about all
inverse ancestors of those points.

Requiring the same map to accept depth four leaves only

\[
(a,b)=(2,0),(4/3,-1/3),(8/9,-5/9),
       (1,0),(3/2,1/2),(9/4,5/4).
\]

These are predecessor or forward maps. The result concerns the
stated one-state return model, not all adaptive affine operations.
A merge classification alone does not prohibit a descent proof.

A separate exact inverse-word search tests smaller odd part on each
whole binary cylinder at delays $k=10,11,12,13$, using at most
$2k+5$ odd steps and no original ternary guard. If a current source
progression has step $s$, constant depth $d$, original modulus $M$
and $R$ available odd steps, every descendant has leading odd-part
ratio at least $32s/(M2^d3^R)$. This provides exact pruning without
an inverse length cutoff. The searches terminate with the paid word
$111$ at delay ten and none at the other three delays. This is a
finite set of uniform-cylinder tests; it does not exclude guarded
sources, different operations or later delays.

The [[theory/g2_divergence/L4532_stable_height_minimum/evidence/_index|stable-height and three-divisible-source checks]]
derive the original ternary guard, exact exponent threshold, complete
affine source words, these supplementary first tests and controls
without cached output.
