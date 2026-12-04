---
name: theory/g1_tower/pointwise_slack/L8854_equal_clock_place_separation/_proof
desc: |
  Complete author argument for L8854.
tags: []
sources: []
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# theory/g1_tower/pointwise_slack/L8854_equal_clock_place_separation/_proof

***

## Ordinary sources and the real place

Put B_j=sum_(i<j)K_i. Each allowed toll satisfies 0<C_i<2^K_i.
Starting with a positive ordinary M, the recurrence gives positive
integer banks. Oddness is required by the transition, and reduction
modulo three gives 2^K_i m_(i+1)=C_i modulo three, so later banks
are prime to three. Conversely every ordinary equal-clock path has
exactly this residue and odd-child condition.

For any finite or infinite accepted integer path, the positive tail
at time j is bounded by

```text
r_j=sum_(i>=j) C_i 2^(B_i-B_j)/3^(B_(i+1)-B_j)
   <sum_(l>=1) (4/9)^l=4/5.
```

The finite version stops at the horizon. Hence the infinite series
eta=M+r_0 exists, and m_j=eta(3/2)^B_j-r_j. In particular
m_j<(M+4/5)(3/2)^B_j<2M(3/2)^B_j, proving the c=1 envelope.
The ordinary integer hypothesis is used here, not in the source count.

## Exact fibres

Let Y_0=0 and Y_(j+1)=3^K_j Y_j+2^B_j C_j. Then

```text
w_j=(3^B_j z+Y_j)/2^B_j.
```

The first j accepted edges and tolls depend only on z modulo
2^(B_j+1). Replacing z by z+2^(B_j+1)s leaves those edges unchanged
and changes w_j by 2*3^B_j*s. As s runs modulo 2^K_j, this is a
bijection of the odd residues modulo 2^(K_j+1).

For each C counted by V(K), exactly one odd residue w satisfies
3^K w+C=2^K modulo 2^(K+1). Thus each accepted depth-j cylinder
has exactly V(K_j) accepted children out of 2^K_j possible children.
Multiplying the conditional proportions proves the first moment.
At depth n there are Q_n=product_(i<n)V(K_i) cylinders, each of
diameter 2^(-(B_n+1)), with a nonempty continuation for every fixed
clock word because C=1 is allowed.

## Nullity with a rigorous tail constant

Counting the two unit residue classes modulo six gives

```text
2^(.951K)/3-1 <= V(K) <= 2^(.951K)/3+2.
```

Put t=2^(-49/1000) and q=966607/1000000. The integer inequality
q^1000*2^49>1 shows t<q, whence

```text
mu_68=sum_(K>=68)V(K)/2^K
 <=q^68/[3(1-q)]+2^-66 < .991332 < 1.
```

The last comparison is rational. For fixed i_0, the expected number
of accepted n-edge words with K_i>=h before i_0 and K_i>=68 after
it is at most mu_h^i_0 mu_68^(n-i_0). This tends to zero, whereas
existence of an infinite such path implies an accepted word at every
depth. Markov's inequality and a countable union over i_0 prove
nullity. The geometric coefficient is 1/[3(1-t)], approximately
9.981862; 9.98 is not a valid upper coefficient.

## Dimension of a fixed word

When K_i tends to infinity, log2 Q_n=.951B_n-o(B_n). The depth-n
cover therefore has vanishing s-content for every s>.951.
Give each accepted depth-n cylinder mass 1/Q_n; these assignments
are compatible because every cylinder has the same number V(K_n)
of accepted children. They define a probability measure on the
nested compact source set.

If B_n+1<=ell<B_(n+1)+1, any dyadic ball of depth ell meets at most
one accepted depth-n cylinder and so has mass at most 1/Q_n.
When K_n=o(B_n), for every s<.951 and all sufficiently large n,
log2 Q_n>=s(B_(n+1)+1). Thus the ball's mass is at most 2^(-s ell).
Summing over a fine cover shows its s-content is at least one.
Arbitrary sets in this ultrametric can be enclosed in dyadic balls
of comparable diameter. This proves the lower dimension bound and
hence equality. Both growth hypotheses in the statement are used.

## Dimension when the word is allowed to vary

For s>.951 choose k so large that
q_s(k)=sum_(K>=k)V(K)2^(-sK)<1. This is possible by the displayed
count bound. The depth-n cover of sources admitting clocks at least
k after a fixed i_0 has s-content at most
2^-s q_s(h)^i_0 q_s(k)^(n-i_0), which tends to zero. The maximum
cylinder diameter tends to zero. Every path with K_i tending to
infinity belongs to one such tail restriction, so the countable union
over i_0 has dimension at most s. Let s decrease to .951.
The fixed word K_i=h+i supplies the matching lower bound.

## Scope controls

The word K_i=2 has V(2)=1 and the single source z=-1/5, because
4z=9z+1. Its dimension is zero even though K_n=o(B_n); the
hypothesis K_i tending to infinity cannot be dropped. Nondecreasing
subexponential clocks also need not have K_n=o(B_n): the epochs
4^j<=n<4^(j+1), K_n=2^(2^j), violate that latter condition.

The [[research/spine_potential/pointwise_slack/places|fixed-source
controls]] show why neither nullity nor dimension excludes ordinary
sources. A changed odd multiplier can have the same fibre count and
an increasing-clock path through every positive unit source.
That control is not a counterexample for multiplier 3^K.
