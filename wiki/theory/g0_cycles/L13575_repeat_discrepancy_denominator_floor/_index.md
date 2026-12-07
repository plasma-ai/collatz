---
name: theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor
desc: |
  Master repeat-discrepancy denominator floor for primitive binary words of any
  gcd(n, K) and either sign of 2^n - 3^K, with universal low-complexity linear
  floors and Hamming-2r and signed unit-seam exclusions on balanced words.
tags: []
sources: []
id: L13575
statement: |
  T is the shortcut map on Z_(2): T(x) = x/2 for even x and (3x + 1)/2 for odd
  x. Fix integers n > K >= 1 with Delta = 2^n - 3^K != 0 (either sign), theta =
  log2 3, g = gcd(n, K), p = n/g, k = K/g, and t = 2^(p/k)/3. A primitive
  binary word w in {0, 1}^n of weight K has ones at 0 <= P_0 < ... < P_(K-1) <
  n (extended by P_(i+K) = P_i + n), numerator rho(w) = sum_(r=0)^(K-1)
  3^(K-1-r) 2^(P_r), states x_s = rho(sigma^s w)/Delta, denominator q(w) =
  |Delta|/gcd(|Delta|, rho(w)), height H(w) = max_s |x_s|, one-sided staircase
  discrepancy D_+(w) = max_(0<=i<K, 1<=j<=K) (P_(i+j) - P_i - j n/K) >= 0,
  forward repeat length l_rep(w) = max_(0<=s<s'<n) L_(s,s'), and combined
  separation l_sep(w) = max_(0<=s<s'<n) (L_(s,s') + theta b_(s,s')), where
  L_(s,s') is the longest common forward prefix length and b_(s,s') the number
  of ones in the longest common backward suffix preceding s and s'.
  (1) Exact g-free height ceiling and master denominator floor: H(w) <=
  2^(D_+(w) - 1) t/|t - 1| < 2^(D_+(w) - 1) (1 + 1/((ln 2)|p/k - theta|)), and
  q(w) > 2^(l_sep(w))/H(w) >= 2^(l_rep(w))/H(w). Under L328, H(w) < 261
  2^(D_+(w)) (K/g)^(143/10) and log2 q(w) > l_sep(w) - D_+(w) - (143/10)
  log2(K/g) - 8.03.
  (2) Universal low-complexity floor (under L328): let p_w(l) be the number of
  distinct cyclic factors of w of length l. If p_w(L) < n for some L >= 1, then
  l_rep(w) >= L and log2 q(w) > L - D_+(w) - (143/10) log2(K/g) - 8.03. For
  any C > 0, B >= 0, and 0 <= delta < 1/C, if p_w(l) <= C l + B for all l >= 1
  and D_+(w) <= delta n, then log2 q(w) > (1/C - delta) n - (143/10) log2(K/g)
  - (B + 1)/C - 9.03.
  (3) Perturbations of balanced words (coprime n > K >= 1, w_bal having ones at
  P_i = floor(i n/K), under L328): (3a) if w has weight K and differs from
  w_bal in at most 2r positions (r >= 0, arbitrary displacement magnitudes),
  then l_rep(w) >= ceil((n - 1)/(2r + 1)) - 1, D_+(w) < (r + 1) n/K, and
  log2 q(w) > ceil((n - 1)/(2r + 1)) - 1 - (r + 1) n/K - (143/10) log2 K -
  8.03; (3b) if w is obtained from w_bal by moving at most r ones by +-1
  preserving strict order P'_i < P'_(i+1), then l_rep(w) >= ceil(n/(r + 1)) -
  2, D_+(w) < 3, and log2 q(w) > ceil(n/(r + 1)) - 2 - log2(4 t/|t - 1|) >
  n/(r + 1) - (143/10) log2 K - 13.028, so q(w) > 1 whenever r + 1 <=
  n/(14.3 log2 K + 13.028).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-07T08:02:00Z
updated: 2026-12-07T08:23:06Z
---

# theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_proof|_proof]]: Proof of the g-free height ceiling, forward-backward repeat separation,
universal low-complexity denominator floor, and Hamming-2r and signed
unit-seam bounds on balanced words.

[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/evidence/_index|evidence/]]: Exact integer and 100-digit checks of L13575: height ceiling, L328
bound, master denominator floor across ten test words (coprime,
composite gcd, both signs of Delta), and perturbation constants.

***

**Every primitive binary word has a reduced denominator bounded below by
its repeat separation minus its one-sided staircase discrepancy and a
logarithmic height term depending only on $K/\gcd(n,K)$, yielding linear
denominator floors on all low-complexity and bounded-Hamming
perturbations of balanced words.**

## Statement

$T$ is the shortcut map on $\mathbb{Z}_{(2)}$: $T(x)=x/2$ for even $x$
and $(3x+1)/2$ for odd $x$. Fix integers $n>K\ge1$ with
$\Delta=2^n-3^K\ne0$ (both $\Delta>0$ and $\Delta<0$ are included). Put
$\theta=\log_2 3$, $g=\gcd(n,K)$, $p=n/g$, $k=K/g$, and
$t=2^{p/k}/3=2^{n/K}/3\ne1$.

A primitive binary word $w=w_0\cdots w_{n-1}\in\{0,1\}^n$ of weight $K$
has ones at $0\le P_0<\cdots<P_{K-1}<n$, extended periodically by
$P_{i+K}=P_i+n$. Its cycle numerator, states, reduced denominator, and
height are

$$
\rho(w)=\sum_{r=0}^{K-1}3^{K-1-r}2^{P_r},\qquad
x_s=\frac{\rho(\sigma^s w)}{\Delta},\qquad
q(w)=\frac{|\Delta|}{\gcd(|\Delta|,\rho(w))},\qquad
H(w)=\max_{0\le s<n}|x_s|,
$$

where $\sigma^s w$ is the cyclic rotation starting at index $s\pmod n$.
Define the one-sided staircase discrepancy

$$
D_+(w):=\max_{\substack{0\le i<K\\1\le j\le K}}
\left(P_{i+j}-P_i-j\frac{n}{K}\right)\ge0,
$$

and for distinct $0\le s<s'<n$, let $L_{s,s'}$ be the length of the
longest common forward prefix of $\sigma^s w$ and $\sigma^{s'} w$, and
$b_{s,s'}$ the number of ones in the longest common backward suffix
immediately preceding $s$ and $s'$. Put

$$
\ell_{\mathrm{rep}}(w):=\max_{0\le s<s'<n} L_{s,s'},\qquad
\ell_{\mathrm{sep}}(w):=\max_{0\le s<s'<n}
\bigl(L_{s,s'}+\theta b_{s,s'}\bigr)\ge\ell_{\mathrm{rep}}(w).
$$

**Claim.**

- **(1) Exact $g$-free height ceiling and master denominator floor.**
  For every primitive word $w\in\{0,1\}^n$ of weight $K$ ($1\le K<n$,
  $\Delta\ne0$),

  $$
  H(w)\le 2^{D_+(w)-1}\frac{t}{|t-1|}
  <2^{D_+(w)-1}\left(1+\frac{1}{(\ln 2)\,|p/k-\theta|}\right),
  \qquad
  q(w)>\frac{2^{\ell_{\mathrm{sep}}(w)}}{H(w)}
  \ge\frac{2^{\ell_{\mathrm{rep}}(w)}}{H(w)}.
  $$

  Under
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]],
  $H(w)<261\cdot 2^{D_+(w)}(K/g)^{143/10}$ and

  $$
  \log_2 q(w)>\ell_{\mathrm{sep}}(w)-D_+(w)
  -\frac{143}{10}\log_2(K/g)-8.03.
  $$

- **(2) Universal low-complexity floor (under L328).** Let $p_w(l)$ be
  the number of distinct cyclic length-$l$ factors of $w$. If
  $p_w(L)<n$ for some integer $L\ge1$, then
  $\ell_{\mathrm{rep}}(w)\ge L$, so
  $\log_2 q(w)>L-D_+(w)-\frac{143}{10}\log_2(K/g)-8.03$. For any
  constants $C>0$, $B\ge0$, and $0\le\delta<1/C$, every primitive word
  $w$ with $p_w(l)\le Cl+B$ for all $l\ge1$ and $D_+(w)\le\delta n$
  satisfies

  $$
  \log_2 q(w)>\left(\frac{1}{C}-\delta\right)n
  -\frac{143}{10}\log_2(K/g)-\frac{B+1}{C}-9.03.
  $$

- **(3) Perturbations of balanced words (coprime $n>K\ge1$, under L328).**
  Let $w_{\mathrm{bal}}(n,K)\in\{0,1\}^n$ have its $K$ ones at
  $P_i=\lfloor in/K\rfloor$ ($0\le i<K$).
  - **(3a) Arbitrary-magnitude Hamming-$2r$ perturbations.** If $w$ has
    weight $K$ and differs from $w_{\mathrm{bal}}(n,K)$ in at most $2r$
    positions ($r\ge0$, with no bound on displacement magnitudes), then
    $\ell_{\mathrm{rep}}(w)\ge\lceil(n-1)/(2r+1)\rceil-1$,
    $D_+(w)<(r+1)n/K$, and

    $$
    \log_2 q(w)>\left\lceil\frac{n-1}{2r+1}\right\rceil-1
    -(r+1)\frac{n}{K}-\frac{143}{10}\log_2 K-8.03.
    $$

  - **(3b) Signed unit seam moves.** If $w$ is obtained from
    $w_{\mathrm{bal}}(n,K)$ by moving at most $r$ ones by $\pm1$
    ($P'_i=P_i+d_i$, $d_i\in\{-1,0,1\}$, preserving $P'_i<P'_{i+1}$ for
    all $i$), then $\ell_{\mathrm{rep}}(w)\ge\lceil n/(r+1)\rceil-2$,
    $D_+(w)<3$, and

    $$
    \log_2 q(w)>\left\lceil\frac{n}{r+1}\right\rceil-2
    -\log_2\!\left(\frac{4t}{|t-1|}\right)
    >\frac{n}{r+1}-\frac{143}{10}\log_2 K-13.028.
    $$

    In particular $q(w)>1$ whenever
    $r+1\le n/(14.3\log_2 K+13.028)$.

## What it says

**$g=\gcd(n,K)$ cancels from the height ceiling.** Because
$t=2^{n/K}/3=2^{p/k}/3$ depends only on the reduced cell $(p,k)$, the
geometric sum in the height bound reduces to $2^{D_+(w)-1}t/|t-1|$ with
no $g$-dependence. Combining this with the exact $2^L 3^b$ divisibility
of state differences $X_s-X_{s'}$ upgrades
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519]]
from integer cycles ($q=1$) to a quantitative denominator floor for all
primitive words of either sign of $\Delta$.

**Magnitude-independent discrepancy on Hamming-$2r$ perturbations.**
Moving $r$ ones of $w_{\mathrm{bal}}$ to arbitrary empty positions alters
the count of ones in any cyclic interval by at most $r$, keeping
$D_+(w)<(r+1)n/K$ regardless of how far each one moves. For every fixed
$r\ge0$, clause (3a) gives a linear coprime denominator floor of slope
$1/(2r+1)$, and excludes integer cycles of either sign up to
$r\sim\sqrt{n/\alpha}-O(\log n)$ in window cells. Clause (3b) sharpens
the unit-seam threshold reported on
[[research/g0_cycles/integer_root_arithmetic/denominator_floor|the denominator-floor research page]]
from $14.3\log_2 n+16$ to $14.3\log_2 K+13.028$ and upgrades $q>1$ to a
linear denominator floor.

## What it does not give

- **No general denominator floor on all window words.** A typical word
  in $W(n,K)$ has $p_w(l)$ growing exponentially in $l$ and
  $\ell_{\mathrm{rep}}(w)=O(\log n)$, where clause (1) gives nothing.
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
  remains open.
- **No exclusion of formal non-letter-valid words.** Clause (3b)
  requires $P'_i<P'_{i+1}$, so words with a nonpositive gap are outside
  its scope.
- **No improvement beyond $\eta^*=1-H(1/\theta)$ on general coprime
  words.** Clause (1) does not rule out coprime cycles with denominator
  near $2^{\eta^* n}$ (such as $q=343$ at $(n,K)=(149,94)$).

## What was on file and what is new

- **On file:**
  [[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 (tier 0)]]
  proves forward repeat separation $2^{\ell_{\mathrm{rep}}}<x_{\max}$
  for integer cycles ($q=1$, $\Delta>0$).
  [[research/g0_cycles/integer_root_arithmetic/denominator_floor|The denominator-floor research page]]
  reports an unreviewed unit-seam exclusion $q>1$ for
  $r+1\le n/(14.3\log_2 n+16)$.
- **New here:** the exact $g$-free height bound in terms of $D_+(w)$,
  the master forward-backward denominator floor for all $g$ and both
  signs of $\Delta$, the low-complexity linear floor (2), the
  arbitrary-magnitude Hamming-$2r$ bound (3a), and the sharpened
  unit-seam linear floor (3b).

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/research/g0_cycles/integer_root_arithmetic/`,
and `wiki/theory/g0_cycles/` for `D_+(w)`, `staircase discrepancy`,
`Hamming`, `14.3 log_2 K + 13.028`, and `l_sep`. No ledger row stated
the $g$-free height ceiling, the Hamming-$2r$ bound, or the sharpened
unit-seam floor.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the proof line by line on 2026-12-07 and verified
all numerical thresholds and test cases in 60-digit arithmetic with
exact integer checks (`refutation-failed`).

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
supplies $|p/k-\theta|>1/(360 k^{143/10})$ for the explicit `L328`
forms in clauses (1)–(3); the exact $t/|t-1|$ forms in (1) and (3b) are
unconditional.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (its sole dependency `L328` is already tier 1).
- [ ] Determine whether a non-tautological word-structure input beyond
  repeat length yields a denominator floor for words of super-linear
  factor complexity.
