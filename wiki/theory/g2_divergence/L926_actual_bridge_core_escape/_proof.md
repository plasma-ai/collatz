---
name: theory/g2_divergence/L926_actual_bridge_core_escape/_proof
desc: |
  Garcia--Tal's uniform spatial count gives a value-cutoff tail rate;
  Evertse's two-term estimate retains the exact primitive cofactors.
  Their comparison distinguishes the actual minimum from bridge height.
tags: []
sources: []
created: 2026-10-21T09:02:00Z
updated: 2026-12-05T07:02:38Z
---

# theory/g2_divergence/L926_actual_bridge_core_escape/_proof

This proves [[theory/g2_divergence/L926_actual_bridge_core_escape/_index|L926's
actual-bridge cofactor bound]]. All constants below are independent of
the positive divergent orbit. They are not supplied with numerical values.

## The stronger spatial input

Use the shortcut specialization of
[[../library/garcia_tal_1999_dossier/_index|Garcia--Tal's published uniform
count]], display (6), printed page 249. With parameters m=3, d=2
and residue choice {0,-1}, there are delta_1,delta_2 in (0,1)
and A_0>0 such that every complete transversal P for synchronized
collision equivalence satisfies, for integer a,k>=1,

\[
 |P\cap[a,a+k)|
 \le 2(\lfloor\log_2 k\rfloor+1)
       (k^{1-\delta_1}+A_0 k^{\delta_2}).             \tag{1}
\]

The constant in the source's O(k^(delta_2)) can be enlarged to cover
all positive k. Set alpha=min(delta_1,1-delta_2)>0 and
gamma=alpha/2. The logarithmic factor is bounded by a constant
times k^(alpha/2). Hence for another A_1>0,

\[
 |P\cap[a,a+k)|\le A_1 k^{1-\gamma}.                 \tag{2}
\]

On a divergent deterministic orbit, values are distinct: a repeated
value would make the future periodic. They are also pairwise
inequivalent under synchronized collision. Indeed, if u<v and
T^r(x_u)=T^r(x_v), the values at times u+r and v+r repeat.
Thus the whole value set is contained in a complete transversal.
This is where the full actual divergent orbit enters; a finite
prescribed parity word does not establish this property.

Apply (2) to [2^j M,2^(j+1) M), for j>=0 and integer M>=1.
Every orbit value occurs once. Summing the resulting majorants gives

\[
 \sum_{t:x_t\ge M}\frac1{x_t}
 \le A_1\sum_{j\ge0}(2^jM)^{-\gamma}
 =\frac{A_1}{1-2^{-\gamma}}M^{-\gamma}.              \tag{3}
\]

Put K=A_1/(1-2^(-gamma)). This proves the uniform value-cutoff
bound. It also bounds every finite actual segment whose values are
at least M; no temporal recurrence assumption is used.

## The same actual bridge and its primitive cores

Use the run and separator notation on the statement.
[[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_index|L882's
positive-deposit identity]] gives H-D=Q>0. The integer g=gcd(H,D)
is odd because D is odd. In the coordinate U=x+1, an odd step
multiplies U by 3/2 and an even step sends U to (U+1)/2.
Multiplying the actual ratios along the separator yields

\[
 \frac H D=\prod_{\substack{a+d\le t<b\\x_t\ {\rm even}}}
       \left(1+\frac1{x_t+1}\right),
 \qquad
 \chi=1-\prod_{\substack{a+d\le t<b\\x_t\ {\rm even}}}
       \left(1-\frac1{x_t+2}\right).
                                                               \tag{4}
\]

For factors in [0,1], one minus their product is at most the sum
of their deficits. In particular, with the same actual minimum M,

\[
 0<\chi\le\sum_{a+d\le t<b}\frac1{x_t}
       \le K M^{-\gamma}.                           \tag{5}
\]

For every prime p other than 2 and 3, the valuations of H and D
are those of m' and m, respectively. Consequently

\[
 r:=R(g)=\gcd(R(m),R(m')),
 \quad A=R(m)/r,\quad B_1=R(m')/r,\quad
 \gcd(A,B_1)=1.                                    \tag{6}
\]

The quantity called B on the statement is the integer A B_1.
It measures the numerator times denominator of the reduced ratio
R(m)/R(m'). It is not the size of either original core alone.

Apply [[../library/evertse_1984_sums_of_s_units/_index|Evertse's
published Theorem 2]], page 228 (14), over the rationals with
S={infinity,2,3}, T={infinity}, and vector (H/g,-D/g).
Every nonempty subsum is nonzero: both terms are nonzero and their
sum is Q/g>0. Its height in that theorem is H/g, since H>D>0.
The product of the S-valuations of each term equals its part
outside 2 and 3, namely B_1 and A. Thus for every fixed epsilon>0,

\[
 B\frac Qg\ge c'_{\epsilon}(H/g)^{1-\epsilon},
 \qquad B\chi\ge c'_{\epsilon}(H/g)^{-\epsilon}.     \tag{7}
\]

The terms need not be S-units. Dropping the factor B would be a
different, unsupported source application. Combine (5) and (7):

\[
 B\ge c_{\epsilon}M^\gamma\mathcal H^{-\epsilon},
 \qquad \mathcal H=H/g,
 \quad c_{\epsilon}=c'_{\epsilon}/K>0.              \tag{8}
\]

All quantities in (8) belong to the same physical separator.
There is no residue reduction, change of orbit, or changed source shift.

## Quantifiers and the cofinal consequence

Fix A>0 and 0<beta<gamma. Choose once
epsilon=(gamma-beta)/(2A)>0. If mathcal_H<=M^A, then (8) gives

\[
 B\ge c_{\epsilon}M^{(\gamma+\beta)/2}.
\]

For sufficiently large M this is at least M^beta. The threshold
depends on A,beta and the fixed source constants, not on the orbit
or pair. Epsilon is fixed before taking M to infinity.

If a sequence of pair starts tends to infinity on one divergent
orbit, every state in each corresponding separator lies beyond those
starts, so its minimum M tends to infinity. If B is bounded and
mathcal_H<=M^A held infinitely often for some fixed A, the preceding
bound would contradict that boundedness. This proves the claimed
eventual escape beyond every fixed power.

Under H2_V and unbounded odd depths, L882 supplies actual cofinal
run pairs with increasing depths and a shallow pd checkpoint in each
separator. They therefore satisfy (8) and the same alternatives.
H2 is used for this selection, not for a bound on B or mathcal_H.
Global NT supplies no extra estimate in this proof. Nothing proves
that either unfavorable alternative is absent.

## Reading and standing of the source use

The Garcia--Tal holding is the journal PDF, *Acta Arithmetica* 90
(1999), 245--250. The full held transcription, including Lemmas 1--3,
Propositions 1--2 and Theorem 1's proof, was read. Printed pages
248--249 were inspected for Proposition 1, Lemma 3 and display (6).
The specialization satisfies 3<2^2. The two elementary details
already disclosed on the source card are retained: the translating
integer in Lemma 3 may be zero, and its translated subset keeps
witnesses in the original interval. Its stated bound (1) is used
with those details, not the incorrect uniform-in-every-window sentence
preceding Lemma 3. Positive Banach density is not used to assert a
lower count in every window.

Proposition 1 is
[[../library/heppner_1978_bemerkung_hasse_syracuse_algorithmus/satz_1|Heppner's Satz 1]],
*Archiv der Mathematik* 31 (1978), 317--320, printed page 318, read in
print at claims-checked status. For m=3, d=2 and Heppner's residue
system {1} his map is the shortcut T, and 3<2^2. Satz 1 bounds the same
exceptional set by O(x^(1-delta)) with delta>0, so the delta_2 of
Proposition 1 is one minus Heppner's second constant. Heppner states
his two constants as positive; each may be lowered, which gives the
range (0,1) of Proposition 1. His proof, printed pages 318--320, was
read once and is not independently verified; it prints no value of
either constant.
The separate classical census replacement recorded with L683 was not
re-examined here and is not asserted as a newly checked dependency.
This argument uses the published qualitative specialization, and claims
no numerical choice of delta_1,delta_2 or gamma.

Evertse's Theorem 2, its valuation and height definitions and its
complete section 2 proof were read in the held transcription. The
printed statement and linear-form definition were inspected as
disclosed in [[theory/g2_divergence/L925_large_power_bridge_separation/_proof|L925's
source-boundary record]]. The original Schlickewei Subspace Theorem
proof remains unread. No independent source audit, source repair or
effective constant is claimed. All downstream conclusions retain
these source qualifications and author standing.
