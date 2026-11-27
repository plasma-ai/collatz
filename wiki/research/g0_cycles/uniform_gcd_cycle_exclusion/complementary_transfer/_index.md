---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer
desc: >-
  Local residues, one global height scale and an exact lifted minimum
  transfer construct finite complementary certificates. Uniform coverage
  remains open; scale ranks, local quartet descent, global support
  majority and the pair-or-unit-offset supplier fail.
tags: []
sources: []
created: 2026-10-24T18:03:07Z
updated: 2026-10-24T23:08:21Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer

[[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|..]]

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|absence of nontrivial positive integer shortcut cycles]].
The finite transfer below is constructed. Its uniform covering rule
is open. The statements are author-recorded; none has independent
verification or a whole-target proof warrant.

## Whole-target argument and its gaps

For a primitive accelerated word $e=(e_0,\ldots,e_{K-1})$, put
$E_i=\sum_{j<i}e_j$, $A=E_K$, $D=2^A-3^K>0$, and

$$
\rho(e)=\sum_{j<K}3^{K-1-j}2^{E_j},\qquad
x_i=\frac{\rho(\sigma^i e)}D.
$$

All $\rho_i$ and $D$ are prime to 6, and

$$
2^{e_i}\rho_{i+1}=3\rho_i+D. \tag{1}
$$

A positive integer cycle has $D\mid\rho_i$ at every phase; conversely
these divisibilities give an actual cycle with the prescribed valuations.
Let $P$ mean that some nonzero $x_i-\varepsilon2^u3^v x_j$ has
$H(z)=|z||z|_2|z|_3<1$, with arbitrary integer $u,v$ and either sign.
Let $Q$ mean that some positive four-sum, with repeated phases allowed,
has norm below one. Let $U$ mean a nonzero state, literal anchor $x_i\pm1$,
or shifted pair $x_i-\varepsilon2^u3^v x_j\pm1$ with norm below one.
On an integer cycle all three are impossible: every
nonzero element of $\mathbb Z[1/6]$ has norm at least one.

1. **Proved dictionary.** A hypothetical nontrivial positive integer
   cycle gives the primitive word and full-conductor closure above.
2. **Qualified small-block input.**
   [[theory/g0_cycles/L1136_unit_offset_pair_supplier/_calibration|The literal-offset family covers all one- and two-block words]],
   except trivial powers, under the explicit L328/Rhin premise. Thus a
   remaining word has at least three blocks.
3. **[GAP 1: open supplier.]** Prove $P\lor Q\lor U$ for every such word.
   [[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|L1057 defeats $P$ alone]]
   under its published logarithm premises.
   [[theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/_index|L1058 defeats every fixed positive coefficient mass alone]],
   but its counterfamily has ordinary-pair certificates. These results
   do not jointly refute the union.
   [[theory/g0_cycles/L1136_unit_offset_pair_supplier/_index|L1136 refutes even $P\lor U$]],
   with the same published logarithm premises, but its counterword has $Q$.
4. **Proved consumer.** A certificate contradicts the integer norm
   lower bound, proving L526 if step 3 is supplied.

The all-rational covering assertion is sufficient; its converse and
strictness relative to L526 are unknown. Restricting it to hypothetical
nontrivial integer cycles makes it equivalent to L526. The named tool
on that equivalent form is lifted residue-minimum transfer with global
height control. No strictly weaker keystone is claimed.

**[GAP 2: open implementation.]** Close this transfer by a uniform
refinement, exchange or rank rule that forces a match. The coarse,
fixed-modulus, adjacent and simultaneous radius-one rank implementations fail.
So do strict one- and two-phase quartet exchange and the specified
normalized-transport repair, with their precise scopes given below.
Global support majority also fails, including its enlargement to all
positive smooth coefficients and complementary asymmetric height cuts.
The small-block obligation is supplied by step 2 at its stated source
qualification; arbitrary-word selection is still missing.

## What failure of the pair certificate supplies

Taking $x_i-2x_i$ shows that $\neg P$ forces $x_i\ge1$. Equality
would give the trivial cycle, so on the present primitive words
$x_i>1$. If a nonzero cleared weighted numerator $N$ is divisible by a
smooth integer $M=2^a3^b$, pair failure gives

$$
|N|\ge MD. \tag{2}
$$

Otherwise removing its full smooth part would give norm below one.
Taking $M$ equal to that full part shows that (2), for every cleared
weighted numerator, is an exact restatement of pair failure. In
particular, distinct phases with $\rho_i\equiv\rho_j\pmod M$
satisfy $|\rho_i-\rho_j|\ge MD$. This gives lower separation of
heights in a residue, not an upper height bound or a density estimate.

## Local residues and one global height scale

For the segment starting at $i$ with $h$ letters, define

$$
P_{i,h}=2^{e_i+\cdots+e_{i+h-1}},\qquad
R_{i,h}=\sum_{t<h}3^{h-1-t}2^{e_i+\cdots+e_{i+t-1}}.
$$

Iteration of (1) gives $P_{i,h}x_{i+h}=3^h x_i+R_{i,h}$.
Choose a forward segment whose exponent sum is at least $a$, and
the $b$-letter segment ending at $i$. Then

$$
x_i\equiv-3^{-h}R_{i,h}\pmod{2^a},\qquad
x_i\equiv P_{i-b,b}^{-1}R_{i-b,b}\pmod{3^b}. \tag{3}
$$

The Chinese remainder theorem gives the normalized residue
$s_i=x_i\bmod M=\rho_iD^{-1}\bmod M$ from these finite windows.

Set $h_i=3^i/2^{E_i}$ and $z=2^A/3^K>1$. Dividing (1) by the
next profile value gives

$$
\frac{x_{i+1}}{h_{i+1}}=\frac{x_i}{h_i}+\frac{2^{E_i}}{3^{i+1}}.
$$

Hence, with $S=\sum_{i<K}2^{E_i}/3^{i+1}$ and $C=S/(z-1)=x_0$,

$$
C\le\frac{x_i}{h_i}<zC,\qquad
\lfloor C\rfloor h_i\le x_i<U_i:=z\lceil C\rceil h_i. \tag{4}
$$

The upper inequality is strict because the unused terms of $S$ are
positive. The envelope uses one global scale and the multiplicative
profile, without separately reconstructing every rotated numerator.
Define

$$
B_M(r)=\min\{U_i+U_j:i\le j,\ s_i+s_j\equiv r\pmod M\}.
$$

An empty minimum is infinity. If

$$
B_M(r)+B_M(-r)<M, \tag{5}
$$

the minimizing pairs give a positive sum congruent to zero modulo
$M$ and smaller than $M$. Its raw numerator is divisible by $M$
and smaller than $MD$, proving $Q$. Replacing $U_i$ by exact heights
gives a complete test at that modulus, since repeated phases are allowed.

For an individual word the exact four-sum search need only inspect
smooth $M\le12x_{\max}$. If $N$ is a certifying numerator, its smooth
part exceeds $N/D$. Multiply prime factors until a divisor $M$ first
exceeds $N/D$; then $N/D<M\le3N/D\le12x_{\max}$. This starts
below the threshold when $x_{\min}\ge1$. If $x_{\min}<1$, four
copies of that state already certify. Finite search completeness is
not a proof that a certificate exists on every word.

## Exact transfer and the lost-lift counterexample

Fix a next exponent $e$ and a residue $r$ modulo $2^eM$. Among all
phases with that exponent and residue, let $H_{e,2^eM}(r)$ be the
least height. Their next residue and least next height are

$$
s=\frac{3r+1}{2^e}\pmod M,\qquad
\frac{3H_{e,2^eM}(r)+1}{2^e}. \tag{6}
$$

The quotient defining $s$ is integral on every occupied class. The
affine map is increasing inside each class. Taking the minimum over
classes therefore gives the exact single-state table at $M$, because
rotation permutes all phases. Its min-plus convolution gives the exact
pair table.

Keeping just the minimum at modulus $M$ is insufficient, even if the
next exponent agrees. On the canonical L1057 word with $M=34992$,
phases 6 and 184 both have exponent 2 and residue 1457. Their residues
modulo $4M$ are 71441 and 1457. Their height floors are 697604245 and
742625, while their successor residues are 18589 and 1093. Discarding
the larger current state loses its different successor class. The
direct table has 265 occupied residues; shifting only its minimizing
phases gives 249 and loses 16 successor minima. The lifted table has
286 classes and recovers the direct table exactly.

This repairs one-step information loss. Iterating this particular
quotient while retaining next exponents requires longer labels and
finer dyadic lifts. Retaining every phase closes an individual word,
but no uniform sufficient quotient or covering rule follows.

Pair transport has an additional coefficient issue. For equal
exponents,

$$
2^e(x_{i+1}+x_{j+1})=3(x_i+x_j)+2.
$$

For unequal exponents and $E=\max(e_i,e_j)$, the right side instead is

$$
3(2^{E-e_i}x_i+2^{E-e_j}x_j)+2^{E-e_i}+2^{E-e_j}.
$$

Thus the unweighted table is not closed under arbitrary branch
transport. Unrestricted positive coefficients remove that issue but
their minimum norm is exactly the reciprocal reduced denominator, as
the [[research/g0_cycles/uniform_gcd_cycle_exclusion/certificates|semigroup argument explains]].
Mere existence then repeats nonintegrality.

## Deciding finite tests

The [[theory/g0_cycles/L1134_adjacent_modulus_descent/evidence/_index|durable exact evidence]]
reconstructs every input, residue and minimum below.

On the canonical L1057 word, (3)–(5) at $M=34992=2^4 3^7$ find the
unique certifying multiset $(167,170,170,189)$ without supplied winning
indices. Its local residues are $(8851,5375,5375,15391)$, summing to
$M$. The height ceilings sum to $33245$; the global upper envelope
still sums to less than $33258<M$. There are 11742 occupied pair
residues and four ordered complementary matches, all the same multiset.

Exchange zero-based letters 195 and 264. Totals, primitivity and block
count remain unchanged, as do those four local residues. Now the
complete minimum at $M=34992$ exceeds $1.03917M$, so the fixed-modulus
test fails. At $M=62208=2^8 3^5$ the multiset $(159,160,167,173)$
certifies, including with upper envelope at most $52577<M$.
The swapped word remains pair-free under the same two published
logarithm premises as L1057: the new least positive axis residues are
$1883374237252436223503259753705212$ and
$55290798818526122526077$; its simultaneous margin is greater than
$2387899/250000000000$ and its opposite-sign tail starts at $t=69$.
All finite remainders are rerun. Thus fixing the modulus is refuted
on the pair-failure branch; varying it is still possible.

Define $F(a,b)$ as the exact positive four-sum minimum divided by
$2^a3^b$. An adjacent-modulus strict-descent principle would imply a
certificate by finiteness of the region $M\le4x_{\max}$ above one.
The canonical word and the first swap pass its complete finite test,
with 103 and 101 such cells. However
[[theory/g0_cycles/L1134_adjacent_modulus_descent/_index|L1134 refutes this principle]]:
the swap of letters 155 and 147 has $F(4,7)>1$ below all four neighbors,
under the same qualified pair absence. The exact unavoidable barrier
is attained by $(4,7)\to(4,8)\to(3,8)$. The diagonal endpoint has
$F<1$ and an upper envelope at most $44079<52488$. It requires a new
tuple; the central tuple has full smooth part exactly $34992$ and norm
above one. Neither fixed phases nor adjacent monotonicity repairs it.

For the L1058 fixture use blocks $U=(2301,1346)$, $V=(3631,2124)$
and word $UUV$, where $(k,\ell)$ denotes $(1^{k-1},\ell+1)$.
The block map is $(3^kx+3^k-2^k)/2^{k+\ell}$. Its starts at phases
0 and 4602 are distinct, lie between 1024 and 2048, and share 2300
initial unit letters. Their difference is divisible by $2^{2301}$
in $\mathbb Z_2$ and has real absolute value below 1024. Its pair
norm is therefore below one. This retains the pair alternative; it
does not assert a four-sum certificate on a known counterfamily.

The one-block word $(1,1,3)$ and two-block word $(2,1,2)$ each have
an ordinary-pair certificate of norm $1/5$. They are finite calibration
examples, not uniform proofs of the small-block cases. The enlarged
literal-offset family has the full qualified calibration linked in step 2.

## Why the scalar drift fails and what could repair it

For a same-exponent four-sum $S$, take $M'=3M/2^e$ when $2^e\mid M$.
Its forward transport satisfies

$$
\frac{S'}{M'}=\frac SM+\frac4{3M}.
$$

The scalar increases, and the forcing also moves the zero residue.
Reverse transport would lower it, but if $3\mid M$ and $S\equiv0$
modulo 3, then $2^eS-4$ is not divisible by 3. The proposed predecessor
sum is not in $\mathbb Z_3$, whereas any actual sum of cycle states is.
Indeed (1) gives $x_i\equiv(-1)^{e_{i-1}}\pmod3$; a four-sum is
divisible by 3 exactly when two predecessor exponents are even and two
are odd. Cancellation requires the mixed branch types where the
unweighted transfer is no longer closed.

The finite construction combines local residues and upper heights without
a density assumption. Yet
[[theory/g0_cycles/L1135_simultaneous_modulus_descent/_index|both simultaneous local ranks fail]]:
J traps all eight neighbors of (4,7), and V has 1<F<2 there but all
eight neighbors above 2. Their exact optimal escape paths require a
rise, and both still have positive upper-envelope certificates. A larger
exchange or a different rank needs a new argument.

[[theory/g0_cycles/L1136_unit_offset_pair_supplier/_index|The unrestricted literal-offset supplier also fails]].
Its Z has no P or U for any smooth weight, with both source premises
explicit, but Q survives at phases (151,159,169,170), M=41472. The
upper-envelope table finds the same quartet without supplied indices.
The remaining proposed implication is therefore joint failure of P and
U forcing Q. It adds lower separation in zero and shifted residue
classes, without an established inequality forcing a positive match.
The exact normalized-anchor forcing and homogeneous classification are
retained with that counterexample; improving those identities cannot
repair the false universal U conclusion.

## Literal forcing and quartet exchange

Let $R=x_{i_1}+x_{i_2}+x_{i_3}+x_{i_4}$. Normalize a forward
branch term as $(2^{e_i}/3)x_{i+1}=x_i+1/3$ and a backward one
as $(3/2^{e_{i-1}})x_{i-1}=x_i-2^{-e_{i-1}}$.
If $u$ terms move forward and $v$ backward, with $u+v\le4$,
the new weighted positive sum is

$$
R+B,\qquad B=\frac u3-\sum_{j=1}^v2^{-f_j}.          \tag{7}
$$

Every literal forcing term is retained. No nontrivial four-term move
has $B=0$: dyadicity forces $u=0$ or $u=3$, and the latter permits
at most one backward contribution, insufficient to sum to one.

[[theory/g0_cycles/L1137_quartet_forcing_barrier/_index|The source-free forcing barrier]]
proves that if $R\ge4$, $v_2(R)\ge3$, and
$3^{v_3(R)}>2^{E+1}$ for the largest predecessor exponent $E$,
every nontrivial move (7) strictly raises $H$ and leaves it above one.
Both old valuations are destroyed by the small forcing term.
For a general change $B\ne0$ with $H(B)\ge1$ and $|B|\le R/2$,
a resulting norm below one requires equality of at least one of the
two original valuations. This necessary resonance condition is not
sufficient for descent.

[[theory/g0_cycles/L1138_quartet_local_minima/_index|The exact local minima]]
make the limitations explicit on the same five-swap word $Z$.
For $I=(156,157,169,170)$, the sum has valuations $(4,6)$,
predecessor exponents $(2,1,4,1)$ and norm between 1.707214 and
1.707215. All 1220 unweighted one-phase changes strictly increase
the norm. So do all 5,764,800 nonidentity independently normalized
branch displacements in $[-24,24]^4$. The best such transport has
forcing $-4269753/524288$, matching the three-adic valuation six,
but its norm still exceeds 8.978916. This tests a repair outside the
one-step theorem without asserting anything about unrestricted radii.

Changing two phases of $I$ reaches the known certificate
$(151,159,169,170)$, while increasing its ordinary height. That
escape does not supply a strict two-phase rank. The quartet
$(12,61,84,303)$ has norm between 46.790056 and 46.790057, and
all 279380 distinct neighbors obtained by replacing at most two
entries have larger norm. The least is above 270.958285. A path
through $(12,84,169,170)$ reaches the known certificate, but its
middle norm exceeds four million. This is a displayed upper bound,
not an optimal barrier. The finite assertions are source-free; placing
these traps in the joint P/U-failure domain retains the published
logarithm premises of L1136's all-weight refutation.

The proposed strict exchange rank would have forced a certificate
because there are finitely many quartet multisets. These complete
tests refute that sufficient step. They do not refute the combined
$P\lor Q\lor U$ supplier. Allowing an unspecified nonmonotone
path is also insufficient: the quartet exchange graph is connected,
so reachability of a certificate merely restates its existence.
No proved terminating replacement rule has been constructed. A
repair must add a different invariant or exploit full integer
closure beyond what these rational examples contain.

## Global support majority and its smooth-weight repair

A different proposed selector uses reflection in a finite residue group,
without a local descent path. For $0<h<M$, let $B_M(h)$ be the
residues of unweighted pair sums below $h$. They lie in the subgroup
of size $g=M/\gcd(M,2)$. If

$$
|B_M(h)|+|B_M(M-h)|>g,
$$

the two supports intersect after negating one. The resulting positive
quartet is below $M$ and zero modulo $M$, so it certifies. This
sufficient counting step is false as a uniform supplier.

[[theory/g0_cycles/L1139_global_pair_capacity_obstruction/_index|The reciprocal-height capacity obstruction]]
uses the exact identity

$$
\Lambda=\log(2^A/3^K)
 =\sum_i\log(1+1/(3x_i)).
$$

On the P-free domain $x_i\ge1$, it gives
$\sum_i1/x_i<4\Lambda$ and
$\sum_{i\le j}1/(x_i+x_j)<(K+1)\Lambda$. Consequently the
support sum divided by $g$ is less than $2(K+1)D/3^K$. This
quantity is below 0.628 throughout the $(485,306)$ cell. Its
ordering and the number of blocks do not affect that obstruction.

The natural repair allows the entire positive smooth-weight point pool
$\{2^u3^v x_i:u,v\ge0\}$ and every complementary asymmetric
cut. Write $B^w_M(h)$ for its pair support. Its sufficient criterion
uses the full group:

$$
|B^w_M(h)|+|B^w_M(M-h)|>M.
$$

The summable reciprocal pair kernel bounds the normalized left side by
$(1764K+75)D/(25\,3^K)$. That bound already obstructs the entire
positive cell $(301994,190537)$ when its states are at least one;
no P/U-free example in that second cell is asserted. On $Z$ the
general kernel estimate is insufficient, so the decisive test counts
actual labelled pairs below each height instead.

For $Z$, all 288 nonempty smooth scales through $2^{32}$ have
$2N_M/M\le19541/49152<0.398$, where $N_M$ counts labelled
unordered weighted pairs below $M$. At larger scales
$2^{32+j}\le M<2^{33+j}$, the strict minimum $x_{\min}>2048$
bounds the number of contributing labelled points by
$B_j=102(j+25)^2$. The exact base inequality
$B_0(B_0+1)<2^{32}$ and successive ratio at most $(26/25)^4<2$
give $2N_M<M$ for every remaining modulus. Since each support is
bounded by $N_M$, the proposed count fails at every modulus and
every cut, even for the infinite weight pool.

The complete pair pool, when $M>4x_{\min}$, contains the values
$2x_{\min},3x_{\min},4x_{\min}$. Their difference $x_{\min}$
is a unit modulo $M$, so the full pool is not contained in a proper
additive coset. This does not rule out a smaller selected subfamily
with a different justified ambient set.

The all-scale failure is source-free. Its interpretation in the joint
P/U-free domain retains the published logarithm premises of L1136.
It leaves the displayed Q certificate intact: that certificate comes
from a match between sparse specific residue classes. Thus increasing
the weight or modulus census cannot repair the full-group majority
rule. A replacement must prove an arithmetic reflection match, supply
a residue-conditioned selection theorem, or consume full integer
closure in a different way. No concrete uniform construction in those
classes is held. An unspecified Fourier estimate or nonmonotone path
does not close this gap. This corrects a false sufficient link; it
does not establish a new uniform exclusion of cycles.

## Integer closure and separate mechanisms

An integer-only repair could instead retain $x_i=r_i+Mq_i$ with
integer $q_i$. Every finite $F$ is then an integer, a restriction absent
from the rational trap. A no-trap statement on all nontrivial positive
integer cycles would be equivalent to L526; the proposed tool is an
integral residue-height minimum principle using the literal $+1$.
It must distinguish the known sign/multiplier controls, not merely
detect that a particular rational word is nonintegral.

The integer norm bound preserves all eight controls in the evidence:
the trivial positive and three negative $3x+1$ cycles, the positive
$3x-1$ cycles through 5 and 17, and the positive $5x+1$ cycles through
13 and 17, with primes 2 and 5 for the latter. The positive-integer
input is full closure of one orbit, $D\mid\rho_i$, never a density
or a family of rational words. No bound on the number of blocks or
uniform cycle exclusion is established.

The [[theory/g0_cycles/L1063_binary_carry_residual_or_descent/_index|adaptive
signed-carry construction]] supplies a separate extension: every binary
copy-end decoration of a base satisfying its size bound has a small odd
residual or descends to an admissible base cycle. It does not establish
the positive-four-sum union. A decomposition into $d$ such copies has
$(A,K)=(ad,td)$; coprime totals force $d=1$. Hence the three retained
$(A,K)=(485,306)$ transfer fixtures cannot enter that theorem through
a nontrivial copy decomposition. A bridge to these inputs must replace
the repeated-base hypothesis, for example by controlling variable
forcing, while retaining the signed residual's nonvanishing and size.
