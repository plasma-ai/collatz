---
name: theory/g1_tower/L1454_bounded_increment_cluster_obstruction/_proof
desc: |
  Proof of L1454: Every fixed-size skipped-anchor score stays bounded on H1 words with
  unbounded nondecreasing depths and bounded increments on the g=1 face.
tags: []
sources: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:10:00Z
---

# theory/g1_tower/L1454_bounded_increment_cluster_obstruction/_proof

***

For any parity word, write its prefix affine map as
x_t=(3^O_t M+C_t)/2^t, and put

```
P_t=3^O_t/2^t,  S_t=C_t/3^O_t,  H_t=P_t(1+S_t),
W_c=(H_c+1)/2^d_c,  delta_c=log2 W_c,  delta_c^+=max(delta_c,0).
```

For any positive-integer realizer M>=1, its anchor bank satisfies
m_c<=M W_c. For k selected stretches starting at c, let their carries
be A_l, their lengths G_l, their subsequent depth sum F, and their composed
row be 2^K m'=3^D m+E as in L1452. Define

```
Phi_eta = F-sum_l log2(A_l/2^G_l)
          -(1+eta)delta_c^+-eta log2(3^D+E).            (1)
```

Because m>=1, one has 3^D m+E<=m(3^D+E). L1452's fixed-term budget
therefore implies, on a realizer of the entire word,

```
Phi_eta <= (1+eta)log2 M+c(k,eta).                    (2)
```

This interpretation of the score uses integrality and one fixed M.
The following construction proves its qualitative boundedness on a
class of words without claiming that they have such a realizer.

## Positional properties

Let c_i be the anchors of the word in the statement. Its depth stream
decreases by one through each run and is zero at each separating even
letter. Put B_t=3a_t-2t. Consecutive anchor scores satisfy

```
B_(c_(i+1))-B_(c_i)=3(d_(i+1)-d_i)-2(d_i+1)<0
```

eventually. Hence every sufficiently late anchor is pd, the future maximum
at its exit is given by the next anchor, and its clearance is
Q_i=3d_(i+1)-2. Within its run B drops by 5 per step, so the minimum pd
depth is ceil(Q_i/5), tending to infinity. The zero gap is not pd.
This proves positional H1 with an attained future maximum.

At c_i the multiplier is 2^(a sum_(j<i)d_j-i), where a=log2(3/2)>0.
Since d_j tends to infinity this tends to infinity. Inside a run the
multiplier increases, and a separating zero loses only a factor of two.
Thus P_t tends to infinity on the full word.

## Uniform control of all skips

For i<j the stretch from the exit of i to the anchor j is
0 1^d_(i+1) 0 ... 1^d_(j-1) 0. Retain only the first even letter's
positive contribution in the y-map. This gives

```
A_(i,j)/2^G >= 2^(-(j-i)) (3/2)^(sum_(i<l<j)d_l).     (3)
```

Take any chain i=i_0<i_1<...<i_k=j and write J=j-i. There are k selected
future runs and J-k omitted runs. Selected depths are at most d_i+hJ;
omitted depths are at least d_i. With alpha=log2 3 and a=alpha-1, (3) yields

```
F-sum_l log2(A_l/2^G_l)
 <= alpha*k*d_i+J(kh+1-a*d_i).                        (4)
```

For fixed k and sufficiently late i the coefficient of J is negative.
Using J>=k, the right side is at most k*d_i+k(kh+1), independently of
the endpoint and every skipped-anchor choice.

Meanwhile H_(c_i)>=P_(c_i), so

```
delta_(c_i) >= a sum_(j<i)d_j-i-d_i.                  (5)
```

The average of the d_j tends to infinity. Also
sum_(j<i)d_j/d_i tends to infinity: the last approximately d_i/(2h)
terms are all at least d_i/2, with harmless changes for the fixed initial
segment. Thus delta_(c_i)/d_i tends to infinity. Drop the nonpositive
last term of (1) and combine (4)-(5). For fixed k,eta the score tends to
minus infinity uniformly over all chains starting at i as i tends to infinity.

For any one of the finitely many remaining starting indices, (3) instead gives

```
F-sum_l log2(A_l/2^G_l)
 <= alpha*k*d_j-a sum_(i<l<=j)d_l+(j-i).               (6)
```

The sum divided by d_j tends to infinity, and its average over j-i tends
to infinity. Hence (6) tends to minus infinity as j tends to infinity.
There are only finitely many chains with bounded start and endpoint.
This proves the finite global supremum in the statement.

## Scope of the obstruction

The proof defeats fixed-size positional selection even with arbitrary skips.
It does not prove that these words satisfy the specific constants c(k,eta)
valid on integer orbits, or that they admit one positive-integer seed. It
therefore refutes no arithmetic exclusion using that missing hypothesis.
The positive-offset carry lower bound is essential to (3). A signed
control need not satisfy it. All bounded-depth cyclic controls are outside
the assumed unbounded-depth class; no cycle exclusion is inferred.
