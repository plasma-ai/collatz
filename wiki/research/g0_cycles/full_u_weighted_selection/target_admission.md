---
name: research/g0_cycles/full_u_weighted_selection/target_admission
desc: "Boxed and box-free half targets, the ordinary leastness consumer, complete signed corrections and the unresolved legal conductor supply."
tags: []
sources: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-29T05:35:49Z
---

# research/g0_cycles/full_u_weighted_selection/target_admission

***

Use the [selection sketch's notation](_index.md). The original boxed
target is a $t$-periodic integer profile $q$ with $0\le q_i\le H_i$,
positive exponents $v_i=\alpha_i+q_{i+1}-q_i$, and $D\mid N(q)$.
The last condition is ordinary admission, not just a real or 2-adic return.
[[theory/g0_cycles/L2724_twisted_half_track_fold/_index|The twisted-seam lemma supplies the legal folded endpoints 0 and H]].
It does not give a divisible individual numerator.

For comparison, remove the upper bounds on $q$. Every positive $t$-word
$v$ of total $a$ determines $q_{j+1}-q_j=v_j-\alpha_j$; the total-zero
condition makes $q$ periodic. A common integer shift can make $q\ge0$.
With $A_j=\sum_{i<j}\alpha_i$,

$$
\sum_{i<j}v_i=A_j+q_j-q_0,\qquad
\rho(v)=\frac{N(q)}{2^{q_0}},\qquad
y_0=\frac{N(q)}{2^{q_0}D}.
$$

Since $D$ is odd, $D\mid N(q)$ is equivalent to $D\mid\rho(v)$.
For every rotation, $\rho$ is odd: its first term is odd and all other
terms even. The usual affine identity propagates ordinary integrality to
all phases of the closed word. Thus the box-free target is exactly existence
of a positive ordinary $(t,a)$ word. The rational parametrization is also
the setting of
[[../library/lagarias_1990_rational_cycles/_index|Lagarias's rational-cycle treatment]],
used here as context; the needed affine and parity facts were derived above.

A common shift of $q$ preserves the physical target but generally does not
force $q_i\le H_i$; those bounds are an additional restriction. If negative
heights are used, divisibility must be stated in $\mathbb Z[1/2]$ or after
the common nonnegative shift, not as divisibility of a purported integer
numerator with negative powers.

There is an exact upper bound on the legal box as well. At a position k
of minimum H, the map $q\mapsto(v,q_k)$ is injective: v determines all
differences of q. There are $\binom{a-1}{t-1}$ positive half words
and at most $1+\min H$ choices of $q_k$. Therefore
$\#\mathcal Q\le(1+\min H)\binom{a-1}{t-1}$. This counting bound
does not decide whether a constructor using the joint source finds an
admitted member; no distribution hypothesis is part of the proof.

Either an admitted boxed target or an admitted box-free target contradicts
the source's global leastness in primitive period. The target's primitive
period divides $t$ and is at most $t<2t$. The fixed positive unit cycle
has exponent 2 at every step, hence total $2t$; the strict bound $a<2t$
excludes it. This argument consumes an actual ordinary nonfixed target.
There is no leastness comparison between the source and a rational word,
a changed-forcing orbit, or a family of formal words. A box-free construction
could exclude the source antecedent, but is not itself a boxed construction.

The hypotheses of a supplier must be kept distinct from those of its
consumer. Let L be the globally least source class of this sketch and O
the class obtained by dropping leastness. Target supply on L is equivalent
to L being empty, by the consumer and vacuity in the other direction.
The strict-cut supplier on L is likewise equivalent to L being empty.
That the cut consumer itself does not use leastness does not remove
leastness from the hypotheses of a prospective supplier. An explicitly
stronger cut supplier on all of O is equivalent to O being empty. A
further supplier on rational full-U inputs would imply O is empty, but
the converse is not established. No strict weakening or classification
of the open link follows by changing these quantifiers.

For the signed correction formulation, let $f x_i$ be an ordinary source
of odd positive forcing $f$ with unit-normalized full U. Set
$B_i=\min(fP_i,fQ_i)$ and
$L_i=(2^{\alpha_i}B_{i+1}-3B_i)/f$. These are positive integers and
$L_i\ge1$. For positivity, taking a minimum of the two source recurrences
gives $2^{\alpha_i}B_{i+1}\ge3B_i+f$. For divisibility, the selected
track either stays the same, giving forcing $2^{\ell_i}$ or $2^{r_i}$,
or changes, adding an integer multiple of $U_i$ to that forcing.
Every admitted target $R_i=2^{q_i}y_i$ has the exact complete correction

$$
k_i=R_i-B_i,\quad k_t=k_0,\qquad
2^{\alpha_i}k_{i+1}-3k_i=f(2^{q_i}-L_i).
$$

There is no general nonnegativity restriction on $k$. The retained
forcing-2617 control has 46 boxed targets, six of whose corrections have
both signs. The evidence enumerates every positive half composition and
every admissible common shift and replays all 46 full target paths.
This is an occupied changed-forcing control, not a unit-source supplier.
At unit forcing, $\alpha=(1,1,1,5)$ and the correction from
$(1,2,4,7)$ to $(1,2,4,8)$ change the forcing from $(1,2,2,11)$ to
$(1,2,4,8)$. Its physical target is fixed and $a=2t$, outside the band.

The internal carry identity and its seam defect are

$$
c_i2^q+c_i2^{q+1}=c_{i-1}2^{q+\alpha_{i-1}}\quad(i\ge1),
\qquad
3c_0-2^{\alpha_{t-1}}c_{t-1}=-D.
$$

## Switched strands and signed wrap

Put $A_i=\sum_{j<i}\alpha_j$ and
$Y_i=3^{t-i}2^{A_i}U_i$ for $0\le i\le t$, including the
antiperiodic endpoint. The U recurrence gives

$$
Y_{i+1}-Y_i=c_i(2^{\ell_i}-2^{r_i}).
$$

For the switched strand $\sigma_i=(\ell_0,\ldots,\ell_{i-1},
r_i,\ldots,r_{t-1})$, telescope this identity and use the two closures:

$$
N(\sigma_i)=D P_0+Y_i.
$$

The profile lies in the box but must still pass every exponent inequality,
including the actual periodic seam. For an ordinary unit source, $P_0$
is integral and D is prime to 6, so a legal switched strand is admitted
exactly when $D\mid U_i$. Full U only gives $U_i\in\mathbb Z$;
it does not give this extra divisibility.

More generally, starting from the displayed r strand, flip a set F of
positions to the ell strand. Then

$$
N(q)=N(r)+\sum_{j\in F}(Y_{j+1}-Y_j).
$$

This is an exact signed residue formula. It supplies neither positivity of
all exponent differences nor a zero residue. At the displayed root, the
evidence tests both baselines and all flips on at most two disjoint linear
intervals, checking the true seam. The legal presentation counts are

| Input | One interval | Two separated intervals | Admitted |
| --- | --- | --- | --- |
| L2722 | 12516 | 27620998 | 0 |
| L2723 | 15568 | 38198273 | 0 |
| L2725 | 8372 | 10829517 | 0 |

These count presentations, not distinct profiles; they are a fixed-root
family, not all rotations, all boxed profiles, or all signed corrections.
All three sources lack ordinary S. A meet-in-the-middle residue table
checks the interval pairs exactly. At forcing 2617 the correct conductor
is $D/\gcd(D,2617)=5$; the same test finds two admitted binary profiles,
equal to an independent enumeration of every binary strand choice. Across
all 46 boxed targets, the shifts $R_0-2617P_0$ are nonzero integers,
15 positive and 31 negative. Signed wrap cannot be discarded.

There is a precise zero-shift obstruction on a primitive ordinary unit
source. If a legal target had $N(q)=DP_0$, then
$y_0=2^{\ell_0-q_0}x_0$. Both physical values are odd, so
$q_0=\ell_0$ and $y_0=x_0$. Determinism would give source period
dividing t, a contradiction. Only this zero net wrap is excluded; nonzero
signed shifts and complete signed cyclic corrections remain live.

## Remaining admission gap

There is an explicit supplier on two literal languages:
[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|L11059 constructs a boxed target for every order and every fixed-edge count in either the sixteen-edge or seven-edge anticycle language]].
The respective boundary factors are
$z=(65S-191)/1296$ and $z=(13S-45)/162$.
Writing $X=S+17$ or $X=S+9$, ordinary cyclic S forces the complete
2,3-smooth part of the corresponding block constant to divide X.
This makes z an ordinary odd integer. The exact affine maps then supply
positive legal target words, and the displayed q profiles fit the whole
box and every seam. The result uses neither a minimum bound nor a
restriction on occupancy. Leastness is consumed only after this admission.
Arbitrary source coverage by these two languages is not established.

The unresolved step is a compatible legal choice of one power per position
with the periodic D-conductor, from an actual unit source with both S and U
ordinary outside these constructions. The general source gives a two-term
representation of $D S_0$; a general reduction to the required one-term
representation has not been proved.
A monotone chain of legal profiles does not fix this: individual numerator
increments are $c_i2^q$, so endpoint-sum divisibility gives no discrete
intermediate-value theorem for attaining residue zero.

There is nevertheless a complete monotone-chain lemma. Assume the endpoints
0,H are legal and $a>t$. At any legal $q\ne H$, some unsaturated
coordinate i has $v_i=\alpha_i+q_{i+1}-q_i\ge2$. Otherwise legality of
H would give
$H_{i+1}-q_{i+1}\ge H_i-q_i>0$ at every unsaturated i. Propagating
around the circle would make every coordinate unsaturated and every
$v_i=1$, contradicting $\sum v_i=a>t$. Increment that coordinate.
Only $v_i$ decreases and $v_{i-1}$ increases, so legality is preserved.
Iteration gives a chain from 0 to H and

$$
\#\mathcal Q\ge1+\sum_iH_i.
$$

Every numerator along the chain increases strictly. For the rational
source with word $(1,1,2,2,1,1,3,3)$, however, the whole legal box is

$$
q=0000,0010,0110,1110,\qquad N(q)=89,101,119,146.
$$

Here $\alpha=(1,1,3,2)$, $H=(1,1,1,0)$, $D=47$ and $S_0=5$.
The quotients bracket both integers two and three and all successive jumps
are below one, but neither integer is attained. This source has ordinary S
and lacks full U. It refutes the proposed discrete intermediate-value
inference, not the joint-source target implication.

The positive complement also has an exact minimum:
$\min_{q\in\mathcal Q}(S_0-N(q)/D)=N(0)/D$, since H maximizes
the numerator and $N(0)+N(H)=DS_0$. In the displayed example it is
$89/47>1$. Real nearness cannot replace the missing zero residue.

The chain explains why the smallest boxes do not test full U. In a
primitive full-U source, $U_i=0$ would imply $h_i=0$ by the dyadic
valuations of the odd physical phases, then $x_i=x_{i+t}$, contrary to
primitivity. Antiperiodicity of a nonzero integer U sequence supplies a
crossing $u>0>u'$. Its recurrence forces $h>0$ and

$$
2^H=3u+1+2^\alpha|u'|\ge6.
$$

Hence some $H_i\ge3$ and $\#\mathcal Q\ge4$. A profile with just
one nonzero height is excluded more generally: full U would require
$M\mid 2^{H_i}-1$, but $0<H_i\le a-t<a$ makes that impossible.
The [source-conditioning tests](source_conditioning.md) use these facts to
separate valid pointwise constraints from misleading small-box statistics.

[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|The forcing-125/251 controls exclude their entire half cells despite full unit U]].
They retain S denominators 125 and 251 and do not refute the ordinary unit
conjunction. Their source words are retained here; the whole-cell exclusions
remain at the cited claim's author standing and are not reproved by the
local control replay.

Allowing a shorter target of a different clock is a distinct possible
repair. Exact examples at forcing 125 and 251 have respectively primitive
periods/totals $(19,33)$ and $(40,74)$ and minima 47 and 91, while the
half cells are $(37,59)$ and $(25,40)$. Their full words and integer values
are in `evidence/assets/shorter_cycles.json`. Neither target period divides
its corresponding half period; neither has its half slope. The displayed
carry identities preserve $t$ and $a$, even if a primitive target is repeated
to make a presentation. They cannot produce these examples without a further
clock- or slope-changing operation. No such operation is constructed here.

## Conductor factors and their exact obstruction

[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|Explicit common affine factors supply ordinary boxed targets]]
for the separate sixteen-edge and seven-edge anticycle languages, with
any order and any fixed-edge counts. The sixteen-edge language contains
every original A/B order. These are all-period least-source descents,
without a minimum upper premise or occupancy restriction.

The restricted candidate $z=(S+d)/2^k$ for the original A/B maps fails
on the entire forced ordinary S class $S\equiv-17\pmod{2^{17}}$.
Positive target numerators require $-226\le d\le124$; the smallest
positive 27-word numerator is $3^{27}-2^{27}$, forcing $0\le k\le5$.
Exact inverse numerator decoding has one A-only hit, $(k,d)=(1,-93)$,
and no B hit. The
[block checker](evidence/circuit_controls/_index.md) exhausts that finite
domain. This does not exclude factors using further source congruences
or a general slope. The successful repair is $z=\gamma(S+\sigma)-1$,
whose ordinary lattice is paid by the entire cyclic conductor.

[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|The general conductor-factor criterion]]
writes $L=Q+\sigma(2^b-3^n)$ for a bare template, removes every factor
two and three to form K, and retains $g=\gcd(D,K)$. Ordinary S forces
$L/g\mid S+\sigma$. A positive target word w works if
$g\mid\rho(w)+(2^b-3^n)$, with the box an additional finite check.

The twenty-one-edge anticycle stripped from the forcing-251 source has
no universal factor of this form, even box-free. Its exact core is
$K=11\cdot13\cdot53\cdot191\cdot36791$. The complete finite spectrum
supplies box-free words for every proper divisor of
$g_*=11\cdot13\cdot191\cdot36791$, but none for $g_*$ itself.
Odd block count excludes 53 from the actual D. Consequently a least
ordinary source in this language must have

$$
L_f=4J+1398020k,\qquad k\ge1,\quad J\text{ odd},\quad J\ge2175321.
$$

The proof excludes nonpositive resonances using the ordinary lower bound
$S+5\ge848$ and a strict product estimate. The positive resonance remains
open outside the sublanguage settled below. Restoring the four fixed edges of the
forcing-251 control also fails the complete box-free half-word test
modulo D/251; its S denominator remains 251. This is an obstruction to
the universal stationary factor, not to the ordinary conjunction.

[[theory/g0_cycles/L11062_two_state_half_targets/_index|Two exact affine state systems supply an ordinary half target for every order with fixed-edge counts in {4,5,6}]].
Write $X=S+5=848N$; ordinary cyclic closure gives integer N, and the
source block equation gives $v_2(N)=l$. The first system uses
$\gamma=15271/6784$ and offsets $\{-10,-4\}$ in
$z=\gamma X+\delta-1$: l=4 swaps the states and l=5 resets both to -10.
The second uses $\gamma=14769/6784$ and offsets $\{-6,0\}$:
l=4 and l=5 swap, while l=6 resets both to -6. If a six is present use
the second system; otherwise use the first. An all-four ordinary source
is impossible because its unique boundary value is $13568/251$.
The reset makes the composite state map constant and hence supplies a
periodic state path in every actual order. The forced lattice pays every
boundary, and the closed positive word pays positivity and internal
ordinary admission. This is a box-free target, with leastness used only
after admission.

[[theory/g0_cycles/L11063_inverse_lattice_resets/_index|The simultaneous inverse lattice supplies a single reset system for all counts in {4,5,6,7}]].
When every l is at least four, the predecessor equation also gives
$251N\equiv16\pmod{3^{25}}$. Thus

$$
V=\frac{251N-16}{16\cdot3^{25}}>0,\qquad
V\in\mathbb Z,\quad V\equiv231\pmod{251},
$$

and, for r=l-4,

$$
2^{40+r}V'=3^{25+r}V+3^r-2^r.
$$

The targets $z=(KV+Y)/251$, with $K=33143374183477518$ and
$Y\in\{27781,29287\}$, are ordinary odd integers on this lattice.
Four swaps the states; five, six and seven each reset both to 27781.
This supplies every actual order over that alphabet, including the
pattern $(4,6,6,7,5)$ and arbitrary mixtures of it with four-blocks.
The forcing-251 fixed source has V=0 and fails the essential residue;
integrality of V alone does not admit its target. Counts outside the
stated alphabet and arbitrary-source coverage remain open.

[[theory/g0_cycles/L11064_signed_inverse_macro_targets/_index|The signed inverse lattice also supplies every concatenation of the returning patterns (5), (4,5), and (4,0,5,5)]].
Here $Z=(251N-16)/3^{21}$ is a positive integer congruent to 184
modulo 251, without a lower bound on the fixed-edge counts, and

$$
2^{36+l}Z'=3^{21+l}Z+16\cdot3^l-81\cdot2^l.
$$

The last term is negative below four. Six explicit positive target
words for $(HZ+Y)/251$, with $H=200053244096182$, close the
three stated patterns and hence their arbitrary concatenations.
The zero-block path is outside the preceding alphabet. This remains
a box-free construction on a specified language.

The [resonant selection account](resonant_selection.md) derives the
refined conductor-unit restriction and rational prime images, and
records the exact limits of local residue rules and the fixed
inverse-lattice coefficient. Those obstructions are scoped to their
target systems. They do not contradict actual ordinary-source admission.

The general failure point is still legal periodic acceptance from the
complete ordinary source. Signed equations permit both correction signs
but do not choose an admitted profile. The tested ordinary-conductor and
box-free repairs give the precise resonance above; visit-dependent
corrections and mixed forms using the actual order remain outside the
obstruction. No argument covers arbitrary physical source words.
