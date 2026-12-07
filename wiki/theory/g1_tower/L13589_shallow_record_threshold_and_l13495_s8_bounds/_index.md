---
name: theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds
desc: |
  Verified and sharpened shallow-record reduction for quadratic H1 residence
  (raising the weight-1 depth-<4 drop threshold by 20.8% from 0.03052533...
  to 0.03687388... via (b, v) = (9055/10000, 2874/10000)), plus exact
  integer disjoint-CRT counterexamples forcing B_0 > 1433 in L13495 section
  8 and a universal 2^(0.4875 B) asymptotic expectation bound.
tags: []
sources: []
id: L13589
statement: |
  Use the shortcut map T(x) = x/2 (even x), (3x + 1)/2 (odd x) on positive
  integers, x_t = T^t(n), d_t = v2(x_t + 1), alpha = log2 3, p = 1/alpha,
  and R_n(X) the longest run of consecutive values x_s, ..., x_(s+N-1) at
  most X. For weight mu in (0, 3/2], put D^mu_t = max_(h >= 0) (mu d_(t+h) - h)
  (an attained maximum) and e^mu_t = D^mu_t + 1 - D^mu_(t+1) in [0, 1 + mu].
  For an interval I of N times and integer r >= 2, put
  Z^mu_r(I) = (1/N) sum_(t in I, d_t < r) e^mu_t, and let the upper Banach
  mean of Z^mu_r be limsup_(N -> infinity) sup_b Z^mu_r([b, b + N)).
  (a) For any integer r >= 2 and reals b > 0, v in (0, 1), let lambda > 1
  be the unique root of
  sum_(h=0)^(r-2) b v^h / lambda^(h+1) + b (v/lambda)^(r-1) / (lambda - 1) = 1,
  and put U_r(b, v) = p - (1/2 - (3/5) log2 lambda + (1 - p) log2 b)/(-log2 v).
  On any divergent orbit satisfying H1:
  (a1) If intervals I_i of lengths N_i -> infinity have all values at most
  C N_i^2 (fixed C > 0), then liminf_i Z^mu_r(I_i) >= 1 - (1 + mu) U_r(b, v).
  (a2) If the upper Banach mean of Z^mu_r is at most z_0 with
  z_0 < 1 - (1 + mu) U_r(b, v), then
  limsup_(X -> infinity) (log2 R_n(X)) / log2 X
  <= (3/5) log2 lambda - (1 - p) log2 b - (p - (1 - z_0)/(1 + mu)) log2 v < 1/2,
  so quadratic residence holds.
  In particular, for (r, mu) = (4, 1): at (b, v) = (1, 1/4),
  lambda_4 in (1.2710539503, 1.2710539504) < 12711/10000 and
  1 - 2 U_4 in (0.0305253324, 0.0305253325); at the rational witness
  (b, v) = (9055/10000, 2874/10000), lambda in (1.2289464014, 1.2289464015),
  U_4 in (0.4815630559, 0.4815630560), and
  1 - 2 U_4 in (0.03687388, 0.03687389) > 368/10000 (so upper Banach mean
  of Z^1_4 at most 368/10000 forces quadratic residence). For
  (r, mu) = (10, 6/5) at (b, v) = (2/3, 1/3), the root equation reduces to
  (lambda - 1)^2 = (4/9) (3 lambda)^(-9) with
  lambda_10 in (1.0046536051, 1.0046536052) and
  1 - (11/5) U_10 in (0.0007305978, 0.0007305979) > 6/10000.
  (b) In the finite lemma of L13495 section 8 (X = 2^B, r = 128,
  k = 128 floor(5B/1024), P(uv) the product of block laws
  Q(z) = (1/2)[z = 1^128] + (1/2)(3/8)^(|z|_1)(5/8)^(128 - |z|_1),
  J(u, v) = log2(2^k 3^(|u|_1) P(uv)), x in [1, X] passing if some (u, v)
  in {0, 1}^k x {0, 1}^k has J(u, v) >= (41/50) k,
  2^k x = C_u (mod 3^(|u|_1)), and 3^(|v|_1) x + C_v = 0 (mod 2^k)),
  explicit disjoint-CRT families strictly exceed 2^(B/2) passing integers
  at every worst-case block boundary B in {409, 614, 819, 1023, 1228, 1433}
  (k/128 in {1, ..., 6}). Hence any valid threshold B_0 in L13495 section 8
  must satisfy B_0 > 1433 unconditionally.
  (c) For every integer B >= 1 with k = 128 floor(5B/1024) >= 128, the
  sum of expected hits X / (2^k 3^(|u|_1)) over all pairs (u, v) in
  {0, 1}^k x {0, 1}^k with J(u, v) >= (41/50) k satisfies
  sum_(J(u,v) >= (41/50) k) X / (2^k 3^(|u|_1)) <= 2^(B - (41/50) k).
  At B = 8k/5 this bound equals 2^((39/80) B) = 2^(0.4875 B) < 2^(B/2),
  and over all B >= 8192 it stays strictly below 2^(B/2).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:15:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_proof|_proof]]: Self-contained proof of L13589: drop telescope, shift-invariant word law
under H1, transfer-matrix Perron equation (R) and Gibbs bound (PR),
sharpened rational witness at r = 4, exact integer disjoint-CRT
counterexamples for m = 1..6 (B_0 > 1433), and universal expectation
bound 2^(B - (41/50) k).

[[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/evidence/_index|evidence/]]: Pure-Python evidence for L13589: 100-digit Decimal certification of the
r = 4 (original and sharpened rational witness) and r = 10 Perron roots
and drop thresholds, exact integer verification of all 6 disjoint-CRT
counterexamples (B <= 1433), and exact check of B >= 8192.

***

**Independently proves and sharpens the shallow-record reduction for
quadratic `H1` residence (raising the weight-1 depth-$<4$ threshold by
$+20.8\%$ to `Z^1_4 <= 368/10000`), and establishes both exact finite-$B$
counterexamples forcing $B_0>1433$ and a universal $2^{(39/80)B}$
asymptotic expectation bound for section 8 of `L13495`.**

## Statement

Use the shortcut map $T(x)=x/2$ for even $x\ge1$ and $T(x)=(3x+1)/2$ for
odd $x\ge1$, $x_t=T^t(n)$, $d_t=v_2(x_t+1)$, $\alpha=\log_2 3$,
$p=1/\alpha$, and $R_n(X)$ the longest run of consecutive values
$x_s,\dots,x_{s+N-1}\le X$. For weight $\mu\in(0,3/2]$, put
$D^\mu_t=\max_{h\ge0}(\mu d_{t+h}-h)$ (an attained maximum) and
$e^\mu_t=D^\mu_t+1-D^\mu_{t+1}\in[0,1+\mu]$. For an interval $I$ of $N$
times and an integer $r\ge2$, put
$Z^\mu_r(I)=\frac{1}{N}\sum_{t\in I,\,d_t<r} e^\mu_t$, and let the
**upper Banach mean** of $Z^\mu_r$ be
$\limsup_{N\to\infty}\sup_{b\ge0} Z^\mu_r([b,b+N))$.

**Claim.**

- **(a) General and sharpened shallow-record drop thresholds.** Fix an
  integer $r\ge2$ and reals $b>0$, $v\in(0,1)$. Let $\lambda>1$ be the
  unique root of

  $$
  \sum_{h=0}^{r-2}\frac{b v^h}{\lambda^{h+1}} +
  \frac{b(v/\lambda)^{r-1}}{\lambda-1} = 1,
  $$

  and put
  $U_r(b,v):=p-\frac{1/2-(3/5)\log_2\lambda+(1-p)\log_2 b}{-\log_2 v}$.
  On any divergent orbit of $T$ satisfying `H1`:

  1. If intervals $I_i$ of lengths $N_i\to\infty$ have all values at most
     $C N_i^2$ (for a fixed $C>0$), then
     $\liminf_i Z^\mu_r(I_i)\ge 1-(1+\mu)U_r(b,v)$.
  2. If the upper Banach mean of $Z^\mu_r$ is at most $z_0$ with
     $z_0<1-(1+\mu)U_r(b,v)$, then

     $$
     \limsup_{X\to\infty}\frac{\log_2 R_n(X)}{\log_2 X}
     \le \frac{3}{5}\log_2\lambda-(1-p)\log_2 b
         -\left(p-\frac{1-z_0}{1+\mu}\right)\log_2 v < \frac{1}{2},
     $$

     so quadratic residence ($R_n(X)=o(X^{1/2})$) holds.

  In particular:

  - At $(r,\mu)=(4,1)$ with $(b,v)=(1,1/4)$:
    $\lambda_4\in(1.2710539503,1.2710539504)<12711/10000$,
    $U_4\in(0.4847373337,0.4847373338)$, and
    $1-2U_4\in(0.0305253324,0.0305253325)$.
  - At $(r,\mu)=(4,1)$ with the sharpened rational witness
    $(b,v)=(9055/10000,2874/10000)$:
    $\lambda\in(1.2289464014,1.2289464015)$,
    $U_4\in(0.4815630559,0.4815630560)$, and
    $1-2U_4\in(0.03687388,0.03687389)>368/10000$ ($+20.8\%$ above the
    original witness; upper Banach mean of $Z^1_4$ at most $368/10000$
    gives residence exponent in $(0.49993354, 0.49993355)<1/2$).
  - At $(r,\mu)=(10,6/5)$ with $(b,v)=(2/3,1/3)$: the root equation
    reduces algebraically to $(\lambda-1)^2=(4/9)(3\lambda)^{-9}$, with
    $\lambda_{10}\in(1.0046536051,1.0046536052)$,
    $U_{10}\in(0.4542133645,0.4542133646)$, and
    $1-\frac{11}{5}U_{10}\in(0.0007305978,0.0007305979)>6/10000$.

- **(b) Exact finite-$B$ counterexamples to `L13495` section 8 forcing
  $B_0>1433$.** In the finite lemma of
  [[theory/g1_tower/L13495_h1_residence_exponent/_proof|L13495 section 8]],
  let $X=2^B$, $r=128$, $k=128\lfloor 5B/1024\rfloor$, $P(uv)$ be the
  product over the $2k/128$ blocks of length $128$ of
  $Q(z)=\frac{1}{2}[z=1^{128}]+\frac{1}{2}(3/8)^{|z|_1}(5/8)^{128-|z|_1}$,
  and $J(u,v)=\log_2(2^k 3^{|u|_1} P(uv))$. An integer $x\in[1,X]$ is
  **passing** if some $(u,v)\in\{0,1\}^k\times\{0,1\}^k$ has
  $J(u,v)\ge\frac{41}{50}k$, $2^k x\equiv C_u\pmod{3^{|u|_1}}$, and
  $3^{|v|_1}x+C_v\equiv 0\pmod{2^k}$. At every worst-case block boundary
  $B\in\{409,614,819,1023,1228,1433\}$ (corresponding to
  $m=k/128\in\{1,\dots,6\}$), explicit disjoint Chinese Remainder Theorem
  families produce strictly more than $2^{B/2}$ passing integers in
  $[1,2^B]$. Hence any valid threshold $B_0$ in `L13495` section 8 must
  satisfy $B_0>1433$ unconditionally.

- **(c) Universal asymptotic expectation bound for `L13495` section 8.**
  For every integer $B\ge1$ with $k=128\lfloor 5B/1024\rfloor\ge128$,

  $$
  \sum_{\substack{(u,v)\in\{0,1\}^k\times\{0,1\}^k \\ J(u,v)\ge\frac{41}{50}k}}
  \frac{X}{2^k 3^{|u|_1}} \le 2^{B - \frac{41}{50}k}.
  $$

  When $B=8k/5$, the right-hand side equals $2^{(39/80)B}<2^{B/2}$
  ($39/80$ is $0.4875$), and for every integer $B\ge8192$ the exponent
  $B-\frac{41}{50}k$ lies strictly below $B/2$.

## What it says

**Promotes and sharpens the unreviewed shallow-record reduction.** The
research report
[[research/g2_divergence/band_residence/l13495_records_words_finite_lemma|on shallow records and L13495's finite lemma]]
recorded the $(r=4,b=1,v=1/4)$ and $(r=10,b=2/3,v=1/3)$ bounds without a
second-reader check. Clause (a) proves the full family `(R)`–`(PR)`–`(DR)`
self-containedly, certifies all original constants to high precision,
and shows that optimizing $(b,v)$ at $r=4$ raises the required shallow
drop mean by $+20.8\%$ (from above $0.030525$ to above $0.036873$).

**Bounds both the finite threshold and the asymptotic expectation of
`L13495` section 8.** Because $k=128\lfloor 5B/1024\rfloor$ lags behind
$\frac{5}{8}B$ just before each block jump $B\approx 204.8(m+1)$,
clause (b) constructs exact integer disjoint-CRT families with strictly
more than $2^{B/2}$ passing integers through $B=1433$, proving
$B_0>1433$ unconditionally. Conversely, clause (c) proves in two lines
that the expected number of passing pairs in $[1,2^B]$ is universally at
most $2^{(39/80)B}<2^{B/2}$ at $B=8k/5$ (and below $2^{B/2}$ for all
$B\ge8192$), showing why no CRT family can refute `L13495` section 8
asymptotically.

## What it does not give

- **No proof that `H1` implies $Z^1_4\le 368/10000$.** Formal words
  satisfying `H1` still exist with $Z^1_4\approx 0.17165>0.03687$ (see
  [[research/g2_divergence/band_residence/l13495_records_words_finite_lemma|the shallow-records report]]).
- **No depth-$<2$ or depth-$<3$ threshold at weight $\mu=1$.** Numerical
  optimization of $(b,v)$ in `(PR)` gives negative maxima for $r=2$
  (about $-0.0969$) and $r=3$ (about $-0.0086$), so $r=4$ is the least
  depth cutoff yielding a positive weight-1 threshold in this scheme.
- **No proof of `L13495` section 8's finite lemma.** Clause (c) bounds
  the sum of expected densities $X/(2^k 3^{|u|_1})$, whereas actual
  integer counts in the sparse regime $2^k 3^{|u|_1}>X$ can exceed
  expectation without a Diophantine two-congruence bound.

## What was on file and what is new

- **On file:**
  [[theory/g1_tower/L13495_h1_residence_exponent/_proof|L13495 section 8]]
  stated the finite lemma, and
  [[research/g2_divergence/band_residence/l13495_records_words_finite_lemma|the shallow-records research page]]
  reported the unreviewed $(b=1,v=1/4)$ and $(b=2/3,v=1/3)$ drop
  thresholds and an asymptotic $0.410256\dots$ passing-integer family.
- **New here:** a self-contained, audited proof of the general
  $(r,\mu,b,v)$ drop reduction; the $+20.8\%$ sharpened rational witness
  $(b,v)=(9055/10000,2874/10000)$ at $r=4$; exact integer disjoint-CRT
  counterexamples through $m=6$ forcing $B_0>1433$ unconditionally; and
  the universal $2^{B-(41/50)k}$ expectation bound (below $2^{B/2}$ for
  all $B\ge8192$).

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g1_tower/`, and
`wiki/research/g2_divergence/band_residence/` for `9055/10000`,
`0.03687`, `1433`, `0.4875`, and `8192`. None of the sharpened witness,
finite-$B$ counterexamples, or universal expectation bound was on file.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited all proofs, verified the rational witnesses to
high precision, and checked every integer inequality on 2026-12-07
(`refutation-failed`).

**Dependency roles.** None; the proof is self-contained.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (zero dependencies).
- [ ] Investigate whether coupled finite-horizon constraints on integer
  parity words can force $Z^1_4\le 368/10000$ under `H1`.
