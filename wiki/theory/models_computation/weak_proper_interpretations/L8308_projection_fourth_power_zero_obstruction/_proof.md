---
name: theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/_proof
desc: "Literal PSD kernel restrictions and four rational covariance identities make the actual odd orbit readout constant."
tags: []
sources: []
created: 2026-10-28T05:00:00Z
updated: 2026-10-28T05:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/_proof

This is an author-derived finite-certificate proof. No independent review
or formal proof is claimed. Let L(n)=floor(log2 n), and let T be the
shortcut 3x+1 map.

## Formal initialized states

The state of a positive integer starts at its actual leading one s.
Appending zero sends x to Px+c0; appending one sends x to x+Nx+c1.
Expand these expressions in the formal vectors w s,w c0,w c1, where w
is an operator word in P,N. The only operator reductions are PP=P and
NNNN=0. Alternating words of arbitrary length remain distinct. Write f(n)
for the resulting finite integer coordinate vector.

For any actual P,N satisfying the hypotheses, evaluation of those formal
vectors gives the actual state z(n). Thus an identity between formal
outer products can be evaluated in every permitted state space and then
contracted with any quadratic form Q.

Set

    H4=N^3 c1,
    H3=N^3 s+N^2 c1,
    H2=N^2 s+N c1,
    H1=N s+c1.

Positive semidefiniteness gives Q(v)=0 only if the associated bilinear
form annihilates v against every vector. Therefore a literal relation
v=0 may then be used inside Q. This does not imply Q(Pv)=0 or Q(Nv)=0.
The substitutions below never discard such images without a separately
proved literal relation or one of the two stated operator identities.

## Four finite identities

The retained file `evidence/assets/covariance_weights.json` contains the
following ordered lists. Each coefficient is a strictly positive rational.

| Order | Previously established literal relations | Target | Support size | Largest start |
| --- | --- | --- | --- | --- |
| 4 | None | H4 | 335 | 2047 |
| 3 | N^3 c1=0 | H3 | 324 | 2046 |
| 2 | Also N^2 c1=-N^3 s | H2 | 293 | 2021 |
| 1 | Also N c1=-N^2 s | H1 | 282 | 1985 |

For order j let f_j(n) mean f(n) after exactly the preceding literal
readout substitutions, and let h_j be the formal coordinate vector of Hj.
The identities, checked as integers after clearing a common denominator,
are

    sum_n lambda_(j,n) [L(Tn)-L(n)] = 0,
    sum_n lambda_(j,n)
        [f_j(n) f_j(n)^T-f_j(Tn) f_j(Tn)^T] = -h_j h_j^T.       (1)

Every start n is at least three. Every target is its actual shortcut
successor, whose state is separately decoded from its own leading one.
No density, arbitrary prefix pairing or 2-adic tail replaces those edges.
The common denominators have respectively 38,37,35,34 decimal digits;
their full exact values are carried by the rational weights.

Assume every native comparison for W=L+Q(z) were weak. Multiplying those
comparisons by the order-four weights and summing, (1) gives

    0 <= sum_n lambda_(4,n) [W(n)-W(Tn)] = -Q(H4).

Since Q is semidefinite, Q(H4)=0. Its literal readout substitution now
licenses the order-three identity. That identity similarly gives Q(H3)=0.
The order-two and order-one identities then give Q(H2)=Q(H1)=0. This is a
finite induction on readout relations; no invariant quotient is taken.

The evidence reconstructs all four initialized formal expansions and
every entry of (1), including entries which should cancel to zero. A
numerical optimization status, residual or approximate eigenvalue is not
a premise of the argument.

## Actual all-ones consumer

The binomial formula and N^4=0 give, for every integer k>=0,

    G1^k s=s+k H1+binom(k,2)H2+binom(k,3)H3+binom(k,4)H4.

Every Hj is in the Q-kernel, so Q(G1^k s)=Q(s). The positive integer
n_k=2^(k+1)-1 has precisely k appended ones. Its first k shortcut steps
are odd and end at 2*3^k-1; every start on that finite segment exceeds two.
Weakness along the segment and Q>=0 would give

    k+Q(s) >= L(2*3^k-1) = k log2(3)+O(1).

This fails for sufficiently large k. Hence at least one actual native
edge fails. The argument refutes an interpretation format, not a Collatz
orbit: the growing endpoints come from different finite starting integers.

## Exact face example and limits of reuse

The evidence also retains a fixed initialized five-coordinate example
with N the size-four Jordan increment plus a zero coordinate. Its fifth
coordinate is constantly -1. On that actual affine hull the zero map is
a translation by (0,2,0,0), even though its ambient linear part is a
rank-four projection. Four explicit positive native combinations at
starts no larger than 255 force the first four coordinate vectors into
the PSD kernel. The remaining readout is constant, and the edge 3->5
contradicts weakness. This illustrates exact face reduction where
successive directional PSD approximations can be misleading. It is not
needed as a premise of the general proof.

For a limit of the general certificate, take dimension five, P=0,
N e_i=e_(i-1) for i=1,...,4, N e_0=0, s=e_4 and c0=c1=0.
This has N^5=0 but N^4!=0. With Q(x)=x_0^2, the first list's weighted
covariance is

    sum_n lambda_(4,n) [Q(z(n))-Q(z(Tn))]
      = 4153048176070803889851910817449
        /50478125301206868534347143399040 > 0.

Thus those weights do not even give a negative semidefinite covariance
at order five. This does not show that new weights or a different
all-order mechanism are impossible. No such mechanism is proved here.

## Controls and remaining whole-target gap

The first list has length balance zero for 3x+1, -1/70 for 3x-1, and
158099268447168284707444743760017/15323716609294942233641097103280
for 5x+1. The recorded identities do not transfer unchanged to either
control. Bounded 3x-1 cycles are allowed by weak properness, and no finite
growing prefix is used to claim 5x+1 divergence.

The whole-target link still needs an actual proper weak value, including
all four comparison invariant sets in the specified affine construction.
The result removes the fourth-power-zero idempotent subclass only.
