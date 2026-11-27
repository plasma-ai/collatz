---
name: research/g0_cycles/source_context_carries/joint_profiles/paired_prefixes
desc: "Unequal-tail forcing, exact ordinary prefix lattices, and the unresolved equal-count interleaving problem."
tags: []
sources: []
created: 2026-10-29T23:55:00Z
updated: 2026-10-29T23:54:08Z
---

# research/g0_cycles/source_context_carries/joint_profiles/paired_prefixes

***

Use blocks $0=22$, $1=122$, $2=1122$. For words $a,b$ write
$D_a=2^{A(a)}-3^{K(a)}$. Concatenation of affine numerators gives

$$\rho(PabQ)-\rho(PbaQ)
 =2^{A(P)}3^{K(Q)}[D_a\rho(b)-D_b\rho(a)].$$

For block pairs $(0,1),(0,2),(1,2)$ the bracket is respectively
$126,630,756$. Actual adjacent exchanges telescope with their actual
prefix and suffix weights. This identity alone does not bound the
weighted signed sum for two arbitrary tails.

## Exact finite unequal-tail test

Take $\alpha_0=2222222211221$, $\beta_0=1221122222222$, both with counts
$(13,23)$, and two tails $\tau,\sigma$ of common counts $(h,t)$.
The full source word is $\alpha_0\tau\beta_0\sigma$. Put
$u_0=2^{23}$, $v_0=3^{13}$, $u=2^{23+t}$, $v=3^{13+h}$,
$D_0=\rho(\alpha_0)-\rho(\beta_0)=22920926$ and $\mu=2^t/3^h$.
Its actual antipodal initial difference is

$$L_0=\frac{3^hD_0+u_0(\rho(\tau)-\rho(\sigma))}{u+v}.$$

At cut twelve, the debt is one. With
$C=3470629/1048576$ and $H=6090559917183/1048576$,

$$M=C-\frac{H}{u_0\mu+v_0}
 -\frac{3^{12}u_0(\rho(\tau)-\rho(\sigma))}{2^{21}(u+v)}.$$

The denominator $2^{21}$ is the actual mass of the beta prefix, despite
the smaller denominator in the reduced constants. If $X$ is the first
source value at that cut, the next half-word is $(1)\tau\beta_0[:12]$.
Retaining its positive subnumerator $F=2\cdot3^{12}\rho(\tau)$ gives

$$B_{\rm paid}=2X\frac{u-v}{u}-\frac{2F}{u},\qquad
B_{\rm paid}-M=\frac{2\cdot3^{h+12}}u
                         +\frac{4\rho(\beta_0[:12])}{u_0}>0.$$

The exact test starts from labels $0^z2^{3r}$ at $(r,z)=(13,16),(35,43)$.
Moving one label two across $j$ zeros, $1\le j<z$, in either actual tail
gives $114$ complete sources. None retains both a reversing crossing
with seed at least one and positive final $M$; $57$ fail an unrestricted
$B_{\rm paid}<5$ bound. Appending a common $(12)^3$ suffix and swapping
each of its five adjacent pairs in either tail gives twenty further
sources. Ten are seeded reversals with $M>0$, and all ten satisfy
$B_{\rm paid}<5$ and their actual residue bound. Every case checks both
conductors, equal tail counts, paired parsing, the complete native source
closure, all thirteen debt rows, the actual antipodes and the telescoping
commutator. These rational sources are not asserted to be ordinary,
primitive, or an exhaustive source catalog.

## Changing prefixes

For an actual paired source, let $\alpha,\beta$ be balanced antipodal
halves, each of counts $(k,a)$, and let $t$ be the next zero of a positive
debt excursion. Put $s=t-1$, $h=k-t$, and let the two $t$-letter prefixes
have common mass $b$, followed by tails $\tau,\sigma$. With $u=2^a,v=3^k$,

$$L_0=\frac{3^h(\rho(\alpha[:t])-\rho(\beta[:t]))
                      +2^b(\rho(\tau)-\rho(\sigma))}{u+v},$$

$$M=\frac{\rho(\alpha[:s])-\rho(\beta[:s])-3^sL_0}
           {2^{A(\beta[:s])}}.$$

At the final debt-one cut the outgoing exponents are $(1,2)$.
The actual next half-word is $(1)\tau\beta[:s]$, so $F=2\cdot3^s\rho(\tau)$
is a proper positive subnumerator and

$$B_{\rm paid}-M=\frac{2\cdot3^{h+s}}u
                  +\frac{4\cdot2^{A(\tau)}\rho(\beta[:s])}u>0.$$

The declared catalog in `evidence/util/paired_excursions.py` consists of
$940$ words, generated with seed $8648$ by the stated adjacent and
nonlocal label exchanges. Exactly $934$ are primitive positive rational
sources with minimum at least $33$. Every balanced positive-debt cut is
checked. Five sources have qualifying seeded reversals; their counts
are among $(188,298),(246,390),(1836,2910)$. All five have $M\ge5$, so
the fixed-prefix real constant does not extend to this guarded class.
All five still pass the paid residue comparison. This is finite evidence,
not ordinary admission or a universal bound.

[[theory/g0_cycles/L13045_two_prefix_integer_lattice/_index|L13045 repairs
these five real-bound failures using both exact ordinary prefix cylinders]].
For fixed prefixes the initial difference must lie in
$q_\beta-q_\alpha+2^{b+1}\mathbb Z$. The seed, reversal and terminal
positivity give a rational interval containing no such point in each
retained case. This exclusion is uniform over the tails for those
prefixes. The missing supplier is a theorem over arbitrary relevant
prefixes on the same closed ordinary source.

## A stronger attempted tool: equal-count fragment order

Consider the assertion that any two fragments of the paired language with
the same contracting counts $(k,a)$, $2^a>3^k$, preserve the order of their
positive ordinary integer inputs. It would exclude any primitive paired
cycle with even $K,A$: its antipodal debt changes by at most one and
changes sign after half a turn, so it has a balanced cut. Its two halves
then have the same contracting counts and exchange two distinct source
values, contradicting order. Reduction of an arbitrary paired least
source to this even-count situation remains a separate normalization
premise. Arbitrary unpaired sources are outside this argument.

This open-path assertion is stronger than the source-conditioned
supplier. L526 is not known to imply it, and no strictly weaker keystone
classification is asserted. The full ordinary-source supplier, when
paired with its actual exclusion consumer, is equivalent only to that
restricted source exclusion.

For fixed counts put $Q=2^{a+1}$ and
$q_w=(2^a-\rho(w))3^{-k}\bmod Q$,
$y_w=(3^kq_w+\rho(w))/2^a$. Distinct words have distinct input cylinders.
Sorting by $q_w$ reduces order for every positive integer lift to the
adjacent comparisons, including the wrap to the first cylinder plus $Q$;
its output is shifted by $2\cdot3^k$. This gives an exact finite decision
at each count, with no height cutoff.

All complete paired block words through twelve blocks give $797160$
adjacent comparisons, without inversion or equality. To cover every phase,
use the four-state automaton with transitions
$0\xrightarrow1 2$, $0\xrightarrow2 1$, $1\xrightarrow2 0$,
$2\xrightarrow1 3$, $2\xrightarrow2 1$, $3\xrightarrow2 1$;
every state is an allowed start and endpoint. Through length thirty-six,
all contracting count classes give $6517219$ comparisons, again without
inversion or equality. At length thirty-six there are $2092014$ fragments,
of which $2067922$ are contracting. A separate characterization, no three
consecutive ones and every internal run of twos even, agrees with this
automaton on all $131070$ binary words of lengths one through sixteen.

The known ordinary binary reversal
$13659610284033<13659610284059$ with outputs
$11841926815151>11841926815129$ at counts $(27,43)$ is replayed exactly;
both words are outside the paired fragment language. Thus it does not
decide this conjecture. The tested cyclic lengths were already excluded
by L12550; the census adds no uniform cycle exclusion.

Induction within a common prefix-count class preserves order under a
common block. The attempted merge of different prefix-count classes fails
if their distinct slopes and cylinders are discarded:

$$199\xrightarrow{1122}253,\qquad289\xrightarrow{22}163.$$

Both inputs are positive odd, above $33$, and one modulo nine. Their
counts differ, so this is not a counterexample to equal-count order; it
is a counterexample to the proposed unrestricted merge step. Appending
equalizing blocks without checking their integer cylinders would lose
admission. With the clocks and cylinders retained, the missing inequality
is exactly

$$3^k(q_\beta-q_\alpha)>\rho(\alpha)-\rho(\beta)$$

for each neighboring equal-count cylinder, using the lifted first
cylinder at the wrap. A uniform argument controlling that interleaving is
unproved. Further finite precision at fixed prefixes cannot supply it.
