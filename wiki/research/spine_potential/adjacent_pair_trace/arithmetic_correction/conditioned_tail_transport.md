---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/conditioned_tail_transport
desc: "Exact binary-depth transport, failed monotone and model-count payments, and the literal height cutoff still needing a signed estimate."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T00:00:00Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/conditioned_tail_transport

***

The target is convergence of every positive integer through the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments|least-bad
adjacent pair]]. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport|full-unit
analysis]] leaves an arithmetic count at late horizons unpaid. These
tests retain frequencies that grow with the horizon and then the full
affine intercept. They produce exact identities and concrete failures,
not a uniform survivor estimate. All results have author standing.

## Conditional projections at increasing binary depth

Fix a dyadic N>=2, a horizon t with Q=2^t>2N, and the original interval
I_N={N+1,...,2N}. Let R^+ be the parity residues of the length-t words
whose odd counts satisfy

~~~text
(3+1/N)^A_i > 2^i,          1<=i<=t.                   (1)
~~~

Use these same words for the shortcut 3x-1 map; their residues form
R^-=-R^+ modulo Q. This is a necessary word condition for actual
positive first-descent survivors, not an exact characterization.

For 0<=j<=t and r modulo 2^j define

~~~text
n_j^+(r)=#{a in R^+: a=r mod 2^j},
n_j^-(r)=#{a in R^-: a=r mod 2^j},
s_j(r)=n_j^+(r)-n_j^-(r),
g_j(r)=#{m in I_N: m=r mod 2^j},
C_j^+/-=2^(j-t) sum_r n_j^+/-(r)*g_j(r),
D_j=C_j^+-C_j^-.                                      (2)
~~~

Thus C_0^+=C_0^-=N*|R^+|/Q, whereas C_t^+/- are the actual
interval counts of these word sets. The original interval does not
change. For j<t the normalization averages possible finite lifts; it
does not make the actual integer's future random.

The exact binary transport is

~~~text
D_(j+1)-D_j
 =2^(j-t) sum_(r mod 2^j)
   [s_(j+1)(r)-s_(j+1)(r+2^j)]
   *[g_(j+1)(r)-g_(j+1)(r+2^j)].                      (3)
~~~

To prove (3), replace each parent s_j and g_j by the sum of its
two children in (2), and use
2(ac+bd)-(a+b)(c+d)=(a-b)(c-d). In Fourier terms, (2) retains
frequencies divisible by 2^(t-j), so it addresses frequencies missed
by a fixed low-frequency truncation. No sign for (3) follows from
this identity.

The first finite test refutes either monotone sign. At N=4,t=16,

~~~text
D_2=0, D_3=2037/8192, D_4=0, D_16=-1.                 (4)
~~~

At N=16,t=12 the final depths give

~~~text
D_9=1/2, D_10=5/4, D_11=3/2, D_12=1.                 (5)
~~~

Thus the signed projection can increase, decrease and overshoot its
terminal value. This refutes monotone-depth payment; it does not
refute a cumulative signed bound that pays both directions.

For fixed j, C_j^+/-<=2^j*N*p_t, p_t=|R^+|/Q. At N=4 the
full-unit analysis proves p_t tends to zero, while D_t=-1 for every
t>=16 because the negative cycle start 5 persists. Consequently
fixed binary depth also loses this control as t increases. The depth
must grow, and (3)'s newly exposed signed correlations remain unpaid.

## Exact suffix counts and their limitation

For dyadic N put v(i,a)=1 when i=0 or (3+1/N)^a>2^i, and zero
otherwise. The following integer backward recurrence counts admissible
suffixes:

~~~text
B_t(a)=v(t,a),
B_j(a)=v(j,a)*(B_(j+1)(a)+B_(j+1)(a+1)), 0<=a<=j.    (6)
~~~

Let A_j^+/-(m) be the odd count of the actual plus/minus trajectory
of m, and V_j^+/-(m) the indicator that its first j prefixes satisfy
(1). Then

~~~text
C_j^+/- = sum_(m in I_N)
 V_j^+/-(m)*B_j(A_j^+/-(m))/2^(t-j).                   (7)
~~~

Every fixed parity prefix has exactly 2^(t-j) extensions. The
parity-residue bijection identifies them with the lifts of its residue;
after a valid prefix their admissibility depends only on its current
odd count. This proves (6)-(7), including the multiplicities when
several original integers share a residue. It gives a finite exact
method using the actual prefixes without enumerating all 2^t words.
It does not estimate their aggregate at unbounded horizons.

At N=16,t=60 this calculation gives

~~~text
C_56^+=15/16, C_58^+=3/2, C_60^+=2, C_60^-=1.          (8)
~~~

The two positive members are 27 and 31. Both have already descended:

| Original start | First descent | First failure of (1) |
| ---: | ---: | ---: |
| 27 | 59 | 65 |
| 31 | 56 | 62 |

Thus the actual survivor count at time 60 is zero although the
word majorant still counts two. At time 80 its positive count is
zero and its negative count is one. Neither monotonicity in revealed
depth nor identifying the majorant with actual descent survives this
test. This is a finite failure, not an obstruction to every
height-conditioned suffix estimate.

## Retaining the literal height cutoff

For a parity word w with prefix affine data

~~~text
T^i(m)=(P_i*m+B_i)/2^i,       P_i=3^A_i, B_i>=0,
U_w=min_(1<=i<=t, P_i<2^i) floor(B_i/(2^i-P_i)),        (9)
~~~

take U_w=infinity if there is no contracting prefix. For every
ordinary positive integer m realizing w,

~~~text
T^i(m)>=m for every i<=t    if and only if    m<=U_w.   (10)
~~~

Indeed each prefix inequality is (P_i-2^i)m+B_i>=0.
An expanding prefix imposes no restriction for m>0. A contracting
prefix is exactly the corresponding upper bound in (9). Equality
P_i=2^i cannot occur for i>=1 by unique factorization.

This gives a concrete transport state: retain the word's residue r_j,
its P_j,B_j, and its running ceiling U. For an appended parity bit b,
write q_j=(P_j*r_j+B_j)/2^j. The next residue is

~~~text
r_(j+1)=r_j+epsilon*2^j,       epsilon=b-q_j mod 2.     (11)
~~~

Since P_j is odd, the endpoint of either lift has parity q_j+epsilon.
On an odd extension P becomes 3P and B becomes 3B+2^j; on an even
extension P,B stay fixed. Double the denominator and update (9).
The test checks (11) against the independently computed affine
residue of every enumerated word.

The exact ceilings at the first descents of 27 and 31 are respectively
8 and 4, rejecting those original starts at times 59 and 56. Replaying
every start in (16,32] through time 80 confirms (10) with the original
threshold. In particular this repair detects the descents missed by
the exponent-only majorant.

At Q>2N, every original start in I_N is itself its least nonnegative
residue modulo Q. Hence the exact survivor set consists of words with

~~~text
r_w in I_N and r_w<=U_w.                              (12)
~~~

The pair (r_w,U_w), not just A_t, is needed. Recurrences (9)-(11)
do not provide a decaying bound on the number or energy of the
members in (12). This is the precise missing input for the proposed
repair: a signed estimate of the binary lifts retaining their full
height cutoff at growing depth, with the same positive interval and
weights for every horizon. Restating (12) alone does not move that
estimate or make it weaker than convergence.

## A specified square-root model fails

Let P(t) be the fair-bit probability that every prefix satisfies
3^A_i>2^i. This model is distinct from (1). Let S_N(t) count actual
starts in (N,2N] with no descent through t. Exact trajectories give

~~~text
N=2^27, S_N(231)=115, S_N(259)=57,
mu=115*P(259)/P(231),
57>mu and (57-mu)^2>9*mu.                             (13)
~~~

Thus the specific prediction S_N(259)<=mu+3*sqrt(mu) is false.
The probabilities in (13) are obtained by an integer prefix recurrence
and the inequalities by exact rational arithmetic. This does not
refute a larger uniform coefficient, another conditional model, or
an estimate retaining the actual surviving heights.

The general extinction implication remains valid: if integer counts
obey S_(k+1)<=p*S_k+C*sqrt(p*S_k) with p+C*sqrt(p)<1, every
positive count strictly decreases. The open step is obtaining such a
quantitative estimate for the actual positive survivors, not that
elementary integer argument.

## Controls, standing and remaining input

The sign is retained literally in (9). For 3x-1 the intercept is -B_i.
Survival requires every prefix to be expanding and instead imposes
the lower cutoff

~~~text
m>=max(1, max_i ceil(B_i/(P_i-2^i))).                  (14)
~~~

The negative cycle start 5 satisfies this condition forever. It is
checked through 80 steps as a finite test of the transport. Thus
reflecting residues while discarding intercept signs would lose
essential arithmetic. With multiplier five, the necessary odd-count
threshold is below one half, so the rare-word decay used for three
does not apply. The stopped quadratic-growth controls remain intact.

The same original ordinary integers occur in all these tests. No
choice of a new finite lift, new annulus, density limit or 2-adic
orbit replaces them in the convergence sketch. Formula (12) is an
exact reformulation, not a proof that the last survivor disappears.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/conditioned_tail/_index|retained
evidence]] recomputes the census, projections, backward counts and
cutoffs. No independent review or whole-target proof is claimed.
The proposed continuation is transport of the cutoff-marked residues
with a signed cumulative estimate. Its first tests establish the
exact state and refute the simple monotonicity closure; the needed
uniform arithmetic cancellation is unknown. No derivation of that
estimate is supplied here.
