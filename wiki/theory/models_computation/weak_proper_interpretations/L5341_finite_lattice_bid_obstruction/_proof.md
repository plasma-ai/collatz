---
name: theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction/_proof
desc: "Author argument with exact hypotheses, positive-integer comparisons, and explicit scope."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:07:43Z
---

# theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction/_proof

***

## Hypotheses

Write b(n) for the binary word below its actual leading 1. A scalar U has bounded increment dependence if, uniformly in u,v,w,

    |[U(uw)-U(u)]-[U(vw)-U(v)]| <= D.

Equivalently, U-U(empty) has bounded concatenation defect (with possibly a different bound). Let W=Phi(U_1,...,U_r), where Phi is a finite min/max expression; fixed additive constants are allowed. Assume W is uniformly proper and weak under W(2m)>=W(m), W(2m+1)>=W(3m+2), m>=1.

[[theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word/_index|The bounded-word lemma]] supplies positive fair lattice rate lambda. The other consumed result is [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|the actual unit inverse-period theorem]], used with each depth fixed before the pump parameter tends to infinity.

For each U_i write lambda_i for its fair rate. In expressions for rates,
Phi denotes the homogeneous min/max expression obtained by deleting its
fixed additive constants. This changes the original W by a uniformly
bounded amount. Weak comparisons are always applied to the original W;
the bounded error disappears after division by length. Enlarge D to
absorb the finitely many baseline values U_i(empty).

Let rho_i be the per-letter rate of 1^K. Bounded defect gives
U_i(1^K)=rho_i K+O(1). Block decomposition gives

    U_i(w) = sum over H-blocks U_i(block) + O(D |w|/H + H).

For overlapping H-block frequencies, perform this decomposition at each
of the H offsets and average. Boundary pieces cost O_H(1). Thus for any
epsilon>0, choose H large and then a cylinder-frequency tolerance small
enough that words with those fair frequencies have

    U_i(w)=(lambda_i +- epsilon)|w|+O_H(1)

simultaneously for this finite list. This also applies to long segments
of periodic words whose stationary period measures approach Bernoulli.
It does not assume aligned-block fairness from stationary fairness.

### 4.1 Pump inequality

Fix theta in (0,1). Choose a long word pi whose short-block frequencies
are fair; long repetitions of a de Bruijn period are one way to do so.
Choose a=theta |pi|/(1-theta)+O(1) and v=pi 1^a. Put

    R_theta = Phi((1-theta)lambda_i+theta rho_i : 1<=i<=r).

Bounded defect and homogeneity show that the asymptotic rate of W on
value(1 v^k s), for any fixed s, differs from R_theta by a quantity tending
to zero as the fairness tolerance and |pi|^(-1) tend to zero.

Choose s empty or a single 1 to obtain infinitely many units modulo 3.
Apply L5334 at each fixed inverse depth t. Its x_k make t odd steps and
then j even steps to those unit pumps, so W(x_k)>=W(n_k). Their long
periodic middle has a measure approaching Bernoulli as t increases, and
|b(x_k)|=k|v|+O_t(1). The finite beginning and ending pieces add only
O_t(1) by bounded defect. It follows, by first taking k to infinity,
then t large, then improving pi, that

    R_theta <= lambda.                                (P)

All period denominators are fixed once v is fixed. No uniformity over a
growing v or growing end-piece length is presumed.

### 4.2 A randomized actual odd stretch

Let K grow, M=3K, and choose an integer a in [2^M,2^(M+1)). Put

    x=2^K a-1,          y=3^K a-1.

Then C^i(x)=3^i 2^(K-i)a-1 for 0<=i<=K; all first K states are odd.
For any fixed H and tolerance, there exist choices of a such that both
b(a-1) and b(y) have fair H-block frequencies, at all the finitely many
alignment offsets if desired.

Here are the details of the existence assertion. The low M bits of a-1
are uniform. The endpoint a=2^M is an exponentially small exception to
its usual binary length. The low M bits of y are uniform because 3^K is
odd. Its high part q=floor(y/2^M) ranges from 3^K-1 to 2*3^K-1, with
each fiber having at most ceil(2^M/3^K) elements. Since M=3K, its law
has bounded density relative to uniform integers in that interval. The
interval meets at most two binary-length ranges. Their full sizes sum
to O(3^K), so bounded-density estimates against those full ranges suffice
even if one intersection is short. The elementary concentration bound for uniform
nonoverlapping H-blocks, applied at each offset, makes the probability
of unfairness tend to zero. Fairness of both parts gives fairness of
their concatenation after discarding O(H) crossing blocks. Independence
between the parts is not asserted or needed. This also accounts for the high-part endpoint and all alignment offsets.

The exact word identity is b(x)=b(a-1)1^K. Therefore weakness gives

    (M+K) R_(1/4) + o(K) >= W(x) >= W(y)
       >= lambda (M+K log_2 3) - o(K).

Divide by 4K:

    R_(1/4) >= lambda [1+(log_2 3-1)/4].                (S)

By the bounded-word lemma, lambda>0. Since log_2 3>1, (P) and (S) contradict one
another. This proves the exclusion for every finite lattice combination
of BID values, including one BID value and finite minima.

### 4.3 Exact format consequences

For topical digit maps A_0,A_1 and a topical readout phi, write
x_u=h_u 1 + xhat_u. If the reachable normalized states have finite sup
diameter R, nonexpansiveness implies that the difference of two suffix
increments is at most 2R. Thus their scalar values are BID.

This excludes complete real min-plus with the usual min-plus terminal
readout, regardless of whether normalized control is finite. Arbitrary
nonempty initial and terminal support is permitted when every canonical
scalar is finite: after a first digit the state is finite with uniformly
bounded normalized spread; the finitely many first-digit comparisons
absorb the possibly infinite coordinates of the initial vector into one
constant. The same argument handles complete max-plus. Logarithms of
positive-matrix values with positive boundary vectors are topical with
bounded normalized spread and are excluded too. Finite lattice
combinations of these scalar values are now excluded without a
positive-fair-rate proviso.

Keep the readout qualification: this says **topical readout**, not an
arbitrary nonlinear function of a compact state. Likewise a finite
min/max presentation by itself does not prove bounded normalized spread.
For example A(x0,x1)=(min(x0,x1),max(x0,x1)+1) is topical and uses only
finite constants, but A^n(0,0)=(0,n). For any proposed 'complete min-max'
class the bounded-spread hypothesis must be established from its actual
transition definition. No unrestricted min-max theorem is claimed here.


## Controls and integrality

All weak comparisons in the argument are finite segments of actual positive integers. The inverse families and odd stretches have different starting integers; they are not one divergent orbit. The strict gap uses log_2(3)>1 and the exact affine +1 identities. For the odd A x+1 shortcut the corresponding stretch is

    x_i=(A^i 2^(K-i) B-1)/(A-2),

with 2^K B=1 modulo A-2; the unshifted 3x+1 formula cannot be reused for 5x+1. Bounded cycles of either control map are compatible with the weak proper consumer. No divergence assertion for either is made.
