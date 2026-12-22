---
name: theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy
desc: |
  The ternary law for geometric gaps of mean between
  20/11 and 19/4 is equivalent to Haar measure on units
  by an elementary entropy estimate. The estimate also
  compares conditional digit errors at any two depths.
tags: []
sources: []
id: L14048
statement: |
  Use binary logs and entropy in bits. Let theta=log 3,
  s>theta, C=s/theta-1 and g=s log s-(s-1)log(s-1).
  Take independent geometric gaps on 1,2,... of mean s,
  with partial sums h_j. Put B_j=sum_{i=1}^j 3^(i-1)2^(-h_i)
  in the ternary integers. Let f_j be the mean squared
  modulus of the first Fourier coefficient of the law
  of digit j (least significant first), conditional on h_j
  and the lower digits of B_j. Put d(y)=4y/3 for 0<=y<=1/4
  and otherwise theta minus the entropy of the probability
  vector (1+2sqrt(y),1-sqrt(y),1-sqrt(y))/3 for y<=1.
  If r>0 and the integral of d((u/(1+u))^r) on [0,C]
  exceeds s-g, then f_N=O_(s,r)((L/N)^r f_L)
  uniformly for 1<=L<=N. If this holds for some r>1,
  as it does for 20/11<=s<=19/4, the law of the
  ternary limit of B_j is equivalent to Haar measure
  on the units and has finite relative entropy there.
status: proved
tier: 0
depends_on: []
created: 2026-12-17T10:54:00Z
updated: 2026-12-17T10:56:32Z
---

# theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_proof|_proof]]: Bound entropy loss through all the trits needed to read
the numerator. Average a product inequality over splits
with shifted harmonic weights. The cost of each change
is bounded by an integral independent of its location.

***

**A comparison between any two depths gives a summable
bound on digit errors for a range of geometric laws.**
The proof uses the integer numerator and entropy.

## Statement

Write $\log$ for binary logarithms, $\ln$ for natural
logarithms and $H$ for entropy in bits. Put
$$
 \theta=\log 3,\quad s>\theta,\quad C=s/\theta-1,\quad
 g=s\log s-(s-1)\log(s-1).
$$
Let $a_i$ be independent with
$\Pr(a_i=k)=s^{-1}(1-1/s)^{k-1}$ for $k\ge1$. Form
$$
 h_j=\sum_{i=1}^j a_i,\qquad
 B_j=\sum_{i=1}^j 3^{i-1}2^{-h_i},\qquad
 B_\infty=\lim_{j\to\infty}B_j\ \text{in }\mathbb Z_3 .
$$
Number trits from one, starting at the least significant.
Given $h_j$ and the first $j-1$ trits of $B_j$, let $p$
be the conditional law of trit $j$. Define
$$
 Y(p)=\left|\sum_{a=0}^2p_a e^{2\pi i a/3}\right|^2,\qquad
 f_j=\mathbb E Y(p).
$$
For $0\le y\le1$ put $v=\sqrt y$ and
$$
 d(y)=
 \begin{cases}
   4y/3 & y\le 1/4,\\
   \theta-H((1+2v,1-v,1-v)/3)&y>1/4.
 \end{cases}
$$
For any fixed $r>0$ satisfying
$$
         \int_0^C d\big((u/(1+u))^r\big)\,du>s-g,             \tag{1}
$$
one has
$$
        f_N\ll_{s,r}(L/N)^r f_L\qquad(1\le L\le N).          \tag{2}
$$
If (1) holds for some $r>1$, the law of $B_\infty$ is
equivalent to normalized Haar measure on the units
$\mathbb Z_3^\times$ and has finite relative entropy
with respect to it. This applies throughout
$$
                         20/11\le s\le19/4.                  \tag{3}
$$

## Related result

The [[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_proof|argument for strict arrivals, Sections 2–3]]
proves equivalence on the larger range $g>\theta$ using
the finite-place rational Subspace Theorem. The proof
here uses no Diophantine estimate.

## How to verify

Check the Fourier modulus normalization and the sign
of the tangent in the comparison of depths. For each
change of the logarithmic error, sum over the integer
splits containing that change. Check the four endpoint
bounds with the log intervals in Section 5.

## Roadmap

- [x] Obtain the comparison and an explicit interval.
- [ ] Independent adversarial verification for tier 1.
- [ ] Extend the elementary argument to every mean
  above the entropy threshold.
