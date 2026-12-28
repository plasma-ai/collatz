---
name: research/models_computation/nine_row_independence_l11447/stage_d
title: A common spacing rule for relations of any fixed support size
desc: "A diagonal-class argument extends the sparse-relation restrictions of stage C."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# A common spacing rule for relations of any fixed support size

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

Independent working argument for [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. Uses the nine-column result of [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]], including its computer-assisted part. No Lean verification, external review or claim of priority.

## What is ruled out

Fix a support size s ≥ 4. There are explicit integers D and T depending only on s. Suppose the L11447 matrix has at least T columns and some linear relation with exactly s nonzero row coefficients, at a prime p > 3 with R = ord_p(8/9) > 2n. Then the participating rows split into groups of at least four. **One and the same integer d between 7 and D works in every group.** For any two positions in one group at distance h, some positive integer b satisfies

    |d h − b R| ≤ min(d,h).                                         (1)

In particular h ≥ R/(D+1), and every group contains at most ceil(d/2) rows. Also 3R ≤ d n. These conclusions apply even without the strict bit condition.

The groups carry separate relations on a common local interval, possibly shorter than the original matrix. It is the positions of the support of the original relation that obey (1). We do not claim that the original dependence splits on every column.

| s | D | Sufficient n for the conclusion |
|---:|---:|---:|
| 4 | 1,575 | 793 |
| 5 | 330,324,188 | 165,162,097 |
| 6 | 28 digits | 27 digits |
| 7 | 88 digits | 87 digits |
| 8 | 300 digits | 300 digits |

For five, six or seven rows there can only be one group. Thus at n ≥ 165,162,097 a five-row dependence containing neighbours is impossible, since R > 2n > D+1. For more rows two neighbours might belong to different groups. The bounds are sufficient and very loose.

### Counting consequence, uniform over every word and prime

For each fixed s the number of size-s row sets that **could possibly support** a relation with every coefficient nonzero, even allowing the binary window and eligible prime to vary with the set, is

    O_s(n^(floor(s/4)+1)).

At a specified order R the exponent drops to floor(s/4). To see this, choose d and a partition of the s ordered positions. Each group has at most n choices for its first row. Each later row has displacement from its first row within 1 of bR/d, where 1 ≤ b < d/2 by the outer-row bound proved below. Hence at most 3D possibilities per later row. Finally 3R ≤ Dn leaves only O_s(n) possible integer orders. This counts row supports, not binary windows, and the constants depend on s. The proportion among all binom(n,s) supports tends to zero. One exceptional support could still cause rank loss.

## 1. Input and notation

Put q = 8/9 in the field with p elements. The original entries are q raised to h(h−1)/2 + C_h − C₀ at h = i−k, for 1 ≤ i ≤ n, 2 ≤ k ≤ 2n and C_{h+1}−C_h = ε_h in {0,1}. Reverse the columns and put x_t = ε_{1−2n+t}. Up to multiplying rows and columns by units the entries become a_{j+t} where

    a₀ = 1,     a_{l+1} / a_l = q^(l+x_l),
    0 ≤ j ≤ n−1,     0 ≤ t ≤ 2n−2.

The removed factors are constant times a geometric progression in j+t. On the selected s rows let v_t denote column t. Every coordinate is nonzero. Throughout, c is a relation on these rows with all c_i nonzero. Thus c is orthogonal to every v_t.

Over d steps the ratio of the entries in any two rows at distance h changes by q^E, where

    E = d h + sum_{l=0}^{d−1} (x_{t+j+h+l} − x_{t+j+l}).

Cancellation of the overlap gives |E−dh| ≤ min(d,h). For d ≥ 2 the exponent is positive. For d = 1 it is in [0,n], with zero possible only for a neighbouring pair at a drop 10. Thus any two consecutive columns on our s rows are independent. Any two rows are independent on three consecutive columns, since successive drops are impossible.

We use one additional input from [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]]. **Every three rows are independent on any nine consecutive columns** for n ≥ 5 and R > 2n. This was obtained from the seven relative step letters on three rows and two integer certificates for 2,400 cycles. The present thresholds all imply n ≥ 5.

## 2. A small set of coordinates detects diagonal changes

Suppose on an interval I the column span W has dimension k, and every three row coordinates restrict to independent functionals on W. This holds whenever I contains at least nine columns. Select k row coordinates forming a basis of the dual space of W. Express every other coordinate as a linear combination of these anchors. Each such expression uses at least three anchors.

Start with the k anchors separate. Whenever an extra expression joins previously separate classes of anchors, retain that coordinate and merge all classes touched by it. Continue until every expression is contained in one class. There is at least one extra row since k ≤ s−1. The first merge reduces the number of classes by at least two, each later one by at least one. Thus the retained set P, including the anchors, has at most min(s,2k−2) coordinates. Projection to P is injective on W.

Suppose two ordered column bases of W, starting at t and u, agree on P up to nonzero individual column scalings and one diagonal row scaling. The diagonal scaling preserves the projected W, and can be chosen to have entries v_u(i)/v_t(i) on P by adjusting its common factor. For every retained expression, comparison of coefficients on the independent anchors forces its diagonal entry to equal the entry of **each** anchor used. Hence the diagonal is constant on the merged classes. All omitted expressions use just one class, so this scaling extends to W on the full support, acting on each omitted coordinate by its class value. Since the resulting scaled v_t agrees with v_u on P and projection is injective, the extension is exactly

    A = diag(v_u(i)/v_t(i)) on all s rows,     A W = W.              (2)

## 3. Finding the two bases

Use the following bounds for the specified s. Define T₂ = 9, T₃ = 1584 and D₃ = 1575. For 4 ≤ k ≤ s−1 define

    a = 2^min(s,2k−2) − 1,
    N_k = 7 a^(k−1) product_{r=3}^{k−2} (T_r − r)^r,
    T_k = (N_k+1) T_{k−1},      D_k = T_k − k.

An empty product is 1. Take T = T_{s−1}, D = D_{s−1}. These sequences increase with k. Choose the smallest k ≥ 3 for which some interval I of exactly T_k columns has rank at most k. This exists because the original relation gives rank ≤ s−1 everywhere. The rank on I equals k by minimality and the nine-column input. For every 2 ≤ r < k every T_r consecutive columns in I have rank at least r+1.

A single step on P, up to a scalar, is diagonal multiplication by q^(j+x_{t+j}) on each retained row j. At most a relative step patterns are available, because the two constant bit patterns agree projectively. In what follows, scale each coordinate by its starting entry's inverse. In these coordinates the first column is all ones, and the step multipliers are unchanged. A repeated description of an ordered basis therefore gives the equivalence required in Section 2.

### Rank three

There are at most four retained coordinates. Among every seven consecutive triple starts at least one triple has rank three. Otherwise the rank-two triples share independent pairs and all nine columns lie in one plane. For a rank-three triple, its two relative steps determine the scaled basis. There are at most 15² = 225 descriptions. T₃ provides 226 disjoint groups of seven starts. Among the first 226 rank-three starts there is a repeated description, at distance at most 225·7 = 1575 because successive such starts are at most seven apart.

### Rank k at least four

Divide I into N_k+1 disjoint blocks of T_{k−1} columns, each of rank k. In each take a shortest consecutive stretch of rank k. Its two endpoints are both essential, so the interior has rank k−2. The first three columns are independent, since the first endpoint is essential and the next pair is independent. Record their two step patterns. Starting with the second and third columns, keep the first subsequent column outside their span, then the first outside the growing span, and so on through the final endpoint. This gives k−1 independent columns after the first endpoint, hence a basis of W when that endpoint is included.

At current rank r of this growing span, 2 ≤ r ≤ k−2, let g be the distance from its most recent pivot to the next pivot. All the columns from the second column up to just before the next pivot have rank r. There are at least r+g−1 of them, so g ≤ T_r−r by the choice of k. Write G = T_r−r.

For r ≥ 3 choose deterministically r coordinates in P giving an injective projection of the growing span, for example the lexicographically first independent set. The column just before the new pivot is in that span. On these r coordinates its entries relative to the previous pivot have factors q^((g−1)j+S_j) up to a common scalar, where S_j counts ones over g−1 steps. Subtracting the smallest count leaves at most g^r−(g−1)^r possibilities. These determine the preceding column up to scalar on all of P by injectivity. One more relative step gives the new pivot. Including the gap as a tag, the total number of choices is at most a G^r by telescoping.

For r = 2 we need only a G choices. Record g and the final relative step. When g = 1 there is no wait. Otherwise the plane contains at least three consecutive columns, so any two coordinates project it injectively by Section 1. From a given point in this plane, two possible successors still in the plane would have coordinatewise ratios in a common multiple of {1,q,1/q}. At least four retained coordinates are available. Two ratios coincide, and injectivity on this pair forces proportional successors. Thus all intermediate steps inside the plane are forced projectively. Here G = 7.

Multiplying the first two step counts by the pivot counts gives N_k. Each description determines the normalized basis on P, since the growing spans and the coordinate choices can be reconstructed from the earlier pivots. Two of the disjoint blocks therefore provide matching descriptions. Their starting positions differ by at most T_k−k. This proves (2) with a positive lag d ≤ D.

## 4. From the diagonal to row groups

Partition the rows by equal diagonal entries of A. For a class with value λ the coordinate projector onto it is the polynomial in A given by the product of (A−μ Id)/(λ−μ) over the other distinct diagonal values μ. It preserves W by (2). Applying c to the projected columns shows the restriction of c to that class is a relation on I. Since all coefficients were nonzero, the class must have at least four members by the nine-column result.

Take a class of size l. The lag cannot be 1 because its outer gap is at least 3. For d ≥ 2 the successive pair exponents are positive multiples of R by equality of the diagonal ratios. They sum to the exponent for the outer rows, at most dn < dR/2. Hence (l−1)R ≤ dn, so d ≥ 7, l ≤ ceil(d/2), and 3R ≤ dn. Applying the same reasoning to any pair gives (1). This finishes the claim.

## 5. Checks, dependency and limits

Run with Python 3.10 or newer and assertions enabled.

    python -B flags.py
    python -B test_flags.py

The retained evidence includes [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]] and its two three-row certificate programs for the input used here. Run cycles3.py and check3.py to reproduce that input. The new scripts compute the recurrence and check small count identities, diagonal extension on a synthetic 16-row example with two groups, and the forced plane transition on a genuine local column configuration modulo 83. The synthetic example checks linear algebra only. These tests do not themselves verify the unbounded proof.

The main unresolved issue is quantitative. Taking s comparable to n makes T far greater than the available 2n−1 columns. Even at fixed s, (1) is a necessary restriction rather than a contradiction. The strongest next improvement would be to force a preserved diagonal on much shorter stretches, or to rule out the resulting groups by exploiting the common binary sequence. The full lemma remains open in this work.
