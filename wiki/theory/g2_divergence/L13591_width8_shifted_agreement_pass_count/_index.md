---
name: theory/g2_divergence/L13591_width8_shifted_agreement_pass_count
desc: |
  Three-variable Subspace Theorem bound on width-8 triples in prescribed
  {2, 3}-power classes (non-effective) and shifted-agreement pass count
  across all shifts |t| <= floor(0.54 n) simultaneously (gamma_shift(0) <
  0.47670249, gamma_shift(9/1000) < 0.49944577 < 1/2), excluding shifted
  agreement on all but o(N) depth-one pd visits of a width-8 witness.
tags: []
sources: []
id: L13591
statement: |
  Put alpha = log2 3, H2(x) = -x log2 x - (1 - x) log2(1 - x),
  h = 136/120, c(rho) = H2(rho) + rho (c(0) = 0), and
  s_c(rho) = (h + c(rho)) / (3h + c(rho)). Use the width-8 lists, labels,
  charts C^-, C^+, D_- = 2^(A_n^-), D_+ = 2^(A_n^+), B = (4/3) n 2^E P
  (P = 3^n), and passing midpoints w in [1, P] with triples (U, w, V)
  satisfying D_- w = P U + C^- and D_+ V = P w + C^+ of L13569 (c).
  (a) Triples in prescribed {2, 3}-power classes (assuming the published
  Corvaja-Zannier (2005) Subspace Theorem in dimension 3 at S = {inf, 2, 3}):
  for every eta > 0 there exist eps_0 > 0 and n_0 (not effective) such that
  whenever n >= n_0, P = 3^n, D_- and D_+ are powers of 2 with
  P^(1 - eps_0) <= D_-, D_+ <= P^(1 + eps_0), 1 <= B <= P^(1 + eps_0), and
  M_0, M_1, M_2 are positive integers of the form 2^i 3^j (M = M_0 M_1 M_2),
  the integer triples (U, w, V) in any fixed residue classes mod M_0, M_1,
  M_2 obeying 1 <= w <= P, |D_- w - P U| <= B, and |D_+ V - P w| <= B
  number at most P^eta (1 + P / M).
  (b) Shifted-agreement pass count: for rho in [0, 1/2), s_0 = s_c(rho),
  and |t| <= floor(0.54 n), put L(t) = ceil((n - |t|)/2) if |t| <= s_0 n
  and L(t) = n - |t| if s_0 n < |t| <= 0.54 n. A pass agrees at shift t
  within rate rho when e^+_(i+t) = e^-_i (for t >= 0) or e^+_i = e^-_(i-t)
  (for t < 0) holds for all but at most rho L(t) indices i in [0, L(t)).
  For every eta > 0 there exist eps_0 > 0 and n_0 (not effective) such that
  whenever n >= n_0 and a pair of lists (a^-, a^+) of length n has
  E <= eps_0 n and, outside at most eps_0 n sites, each list decomposes
  into at most eps_0 n clean phase runs:
  (b1) passes agreeing at some shift |t| <= floor(n/2) with rho = 0 have
  at most P^(gamma_shift(0) + eta) distinct triples (U, w, V) (hence at
  most that many distinct midpoints w and differences Delta = C^+ - m C^-),
  where gamma_shift(0) = (2/3)(136/(120 alpha)) lies in
  (0.47670248, 0.47670249) < 1/2;
  (b2) passes agreeing at some shift |t| <= floor(0.54 n) within rate
  rho = 9/1000 have at most P^(gamma_shift(9/1000) + eta) distinct triples
  (and hence distinct midpoints and differences), where
  gamma_shift(9/1000) lies in (0.49944576, 0.49944577) < 1/2 (and at
  rho = 8/1000, gamma_shift(8/1000) lies in (0.49733903, 0.49733904) < 1/2).
  In particular the same P^(gamma_shift(rho) + o(1)) bounds hold uniformly
  for every admissible sequence of pairs of lists; neither the depth tests
  nor the disagreement test is used.
  (c) Consequence for a witness of eightfold square-root residence: for
  every c > 0 and kappa > 0 there exist delta > 0 and X_0 (not effective)
  such that for every X >= X_0, every width-8 band system below X, and
  every stretch of N >= c sqrt(X) pairwise distinct odd values with
  D_0 <= delta N, at most kappa N values z_i (with i >= n, clock
  n = ceil(log3(8Y)) for 2-power Y <= z_i < 2Y) have past and future
  halving-exponent strings agreeing at some shift |t| <= floor(0.54 n)
  within rate rho = 9/1000. Consequently, in any such witness stretch,
  all but o(N) of the depth-one pd visits kept by L13569 (b2) fail shifted
  agreement within rate 9/1000 at every shift |t| <= floor(0.54 n).
  [map: width-8 Syracuse band charts]
status: proved
tier: 0
depends_on: [L13569, L13590]
created: 2026-12-07T09:24:43Z
updated: 2026-12-09T06:13:26Z
---

# theory/g2_divergence/L13591_width8_shifted_agreement_pass_count

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_proof|_proof]]: Complete proof of L13591: quantitative 3-variable Corvaja-Zannier
Subspace Theorem proof for {2, 3}-power modular triples (clause (a)),
four-case shifted-agreement pass count using L13590 Cert 1a (clause (b)),
and witness exclusion via L13569 kept windows (clause (c)).

[[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/evidence/_index|evidence/]]: Pure-Python evidence for L13591: 100-digit Decimal certification of
gamma_shift(0), gamma_shift(9/1000), gamma_shift(8/1000), s_c, E_2(54/100),
monotonicity inequalities, the exponential-weight mismatch identity, and
concrete modular reductions of Cases 1-4 on sample width-8 passes.

***

**Extends width-8 agreement exclusion from split shifts ($0$ and
$\pm n/2$) to every shift $|t|\le\lfloor 0.54 n\rfloor$ simultaneously
at mismatch rate $\rho=9/1000$, proving at most
$P^{0.49944577+o(1)}\ll P^{1/2}$ passing triples per admissible pair of
lists and eliminating shifted agreement on all but $o(N)$ depth-one pd
visits of any eightfold square-root witness.**

## Statement

Put $\alpha=\log_2 3$, $H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$,
$h=136/120$, $c(\rho)=H_2(\rho)+\rho$ (with $c(0)=0$), and
$s_c(\rho)=(h+c(\rho))/(3h+c(\rho))$. Adopt the width-8 lists, legal
labels $b_0,\dots,b_n\in\{0,1,2\}$ ($e_i=a_i+b_i-b_{i+1}\ge1$), charts
$C^-,C^+$, $D_-=2^{A_n^-}$, $D_+=2^{A_n^+}$, $P=3^n$,
$B=\frac{4}{3}n 2^E P$, and passing midpoints $w\in[1,P]$ with triples
$(U,w,V)$ obeying $D_- w=P U+C^-$ and $D_+ V=P w+C^+$ of
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (c)]].

**Claim.** Assuming the published finite-place rational Subspace Theorem
of
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier (2005)]]
in dimension $3$ at $S=\{\infty,2,3\}$:

- **(a) Triples in prescribed $\{2,3\}$-power classes.** For every
  $\eta>0$ there exist $\varepsilon_0>0$ and $n_0$ (not effective) such
  that whenever $n\ge n_0$, $P=3^n$, $D_-$ and $D_+$ are powers of $2$
  with $P^{1-\varepsilon_0}\le D_-,D_+\le P^{1+\varepsilon_0}$,
  $1\le B\le P^{1+\varepsilon_0}$, and $M_0,M_1,M_2$ are positive
  integers of the form $2^i 3^j$ ($M=M_0 M_1 M_2$), the integer triples
  $(U,w,V)$ in any fixed residue classes modulo $M_0,M_1,M_2$ satisfying

  $$
  1\le w\le P, \qquad |D_- w - P U|\le B, \qquad |D_+ V - P w|\le B
  $$

  number at most $P^\eta(1+P/M)$ (uniformly in the moduli and classes;
  $U,V$ may be negative).

- **(b) Shifted-agreement pass count.** For $\rho\in[0,1/2)$,
  $s_0=s_c(\rho)$, and an integer shift $|t|\le\lfloor 0.54 n\rfloor$,
  define the overlap length

  $$
  L(t) := \begin{cases}
  \lceil(n-|t|)/2\rceil & \text{if } |t|\le s_0 n, \\
  n-|t| & \text{if } s_0 n < |t|\le 0.54 n.
  \end{cases}
  $$

  Say that the labels of a pass **agree at shift $t$ within rate $\rho$**
  when:

  - for $t\ge0$: $e^+_{i+t}=e^-_i$ for all but at most $\rho L(t)$
    indices $i\in[0,L(t))$;
  - for $t<0$ (putting $u=-t>0$): $e^+_i=e^-_{i+u}$ for all but at most
    $\rho L(t)$ indices $i\in[0,L(t))$.

  For every $\eta>0$ there exist $\varepsilon_0>0$ and $n_0$ (not
  effective) such that whenever $n\ge n_0$ and a pair of lists
  $(a^-,a^+)$ of length $n$ has $E\le\varepsilon_0 n$ and, outside at
  most $\varepsilon_0 n$ sites, each list decomposes into at most
  $\varepsilon_0 n$ clean phase runs:

  1. *(Exact shifted agreement, $\rho=0$):* passes agreeing at some
     shift $|t|\le\lfloor n/2\rfloor$ with $\rho=0$ have at most
     $P^{\gamma_{\mathrm{shift}}(0)+\eta}$ distinct triples $(U,w,V)$
     (hence at most that many distinct midpoints $w$ and distinct
     differences $\Delta=C^+-m C^-$), where
     $\gamma_{\mathrm{shift}}(0)=\frac{2}{3}\cdot\frac{136}{120\alpha}\in(0.47670248,0.47670249)<1/2$.
  2. *(Approximate shifted agreement, $\rho=9/1000$):* passes agreeing
     at some shift $|t|\le\lfloor 0.54 n\rfloor$ within rate
     $\rho=9/1000$ have at most $P^{\gamma_{\mathrm{shift}}(9/1000)+\eta}$
     distinct triples (hence midpoints and differences), where
     $\gamma_{\mathrm{shift}}(9/1000)\in(0.49944576,0.49944577)<1/2$
     (at $\rho=8/1000$, the uniform exponent drops to
     $(0.49733903,0.49733904)<1/2$).

  In particular, the same $P^{\gamma_{\mathrm{shift}}(\rho)+o(1)}$
  bounds hold uniformly for every admissible sequence of pairs of lists;
  neither the depth tests nor the disagreement test is used.

- **(c) Consequence for an eightfold square-root witness.** For every
  $c>0$ and $\kappa>0$ there exist $\delta>0$ and $X_0$ (not effective)
  such that for every real $X\ge X_0$, every width-8 band system below
  $X$, and every stretch of $N\ge c\sqrt{X}$ pairwise distinct odd
  values $z_0,\dots,z_{N-1}$ with $D_0\le\delta N$, at most $\kappa N$
  values $z_i$ (with $i\ge n$, where $n=\lceil\log_3(8Y)\rceil$ for the
  power of $2$ satisfying $Y\le z_i<2Y$) have past and future
  halving-exponent strings agreeing at some shift
  $|t|\le\lfloor 0.54 n\rfloor$ within rate $\rho=9/1000$. In
  particular, all but $o(N)$ of the depth-one pd visits kept by
  `L13569 (b2)` fail shifted agreement within rate $9/1000$ at every
  shift $|t|\le\lfloor 0.54 n\rfloor$.

## What it says

**Closes the intermediate-shift gap of `count_of_centers` Statement 2.**
Statement 2 of
[[research/g2_divergence/band_residence/count_of_centers|the count-of-centers report]]
ruled out split agreement, which corresponds only to shifts $t=0$ and
$t=\pm n/2$. Clause (b) chooses the record intervals adaptively across
four shift regimes—combining $2$-adic prefix congruences with $3$-adic
suffix congruences when $|t|>s_c(\rho)n$—so that every shift
$|t|\le\lfloor 0.54 n\rfloor$ stays strictly below $P^{1/2}$ even at
mismatch rate $\rho=9/1000$.

**Self-contained tier-0 foundation for `count_of_centers` Statement 1.**
Clause (a) brings Statement 1 of `count_of_centers` into the claim
ledger with explicit quantitative $(\varepsilon_0,\eta)$ tolerances,
allowing clause (c) to connect directly to `L13569`'s kept-window
reduction without depending on any untiered research page.

## What it does not give

- **Does not exclude large shifts $|t|>0.54 n$ or completely uncorrelated
  past/future labels.** At larger shifts, the overlap $n-|t|$ shrinks
  below $0.46 n$, and $E_2(s,\rho)$ crosses $1/2$ past $s\approx 0.62$;
  eliminating generic passes still requires a coupled four-congruence
  bound (such as Statement 6 of `count_of_centers`).
- **No effective thresholds $n_0$ or $X_0$.** Inherited from the
  three-variable Corvaja–Zannier Subspace Theorem in clause (a).

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (b2),(c2)]]
  excluded offset agreement ($S^+_i-S^-_i=k$, shift $t=0$ only), and
  [[research/g2_divergence/band_residence/count_of_centers|the count-of-centers report]]
  stated Statement 1 and excluded split agreement (shifts $0$ and
  $\pm n/2$) as unreviewed reports.
- **New here:** formal quantitative proof of Statement 1 as clause (a),
  the four-case shifted-agreement exclusion across all
  $|t|\le\lfloor 0.54 n\rfloor$ simultaneously at $\rho=9/1000$ (clause
  (b)), and its witness consequence integrated directly with `L13569`
  (clause (c)).

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g2_divergence/`, and
`wiki/research/g2_divergence/band_residence/` for `0.499445`,
`0.476702`, `0.349236`, and shifted-agreement pass counts. Only split
agreement (shifts $0$ and $\pm n/2$) was previously recorded.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited all four shift cases, the modular reductions, the
3-variable Subspace Theorem argument, and the numerical enclosures on
2026-12-07 (`refutation-failed`).

**Dependency roles.**

- [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier (2005)]]
  (published import, dim 3 at $S=\{\infty,2,3\}$; library status: claims
  checked, proof not verified): used in clause (a) to confine difference
  vectors $(P^2 dU, P D_- dw, D_- D_+ dV)$ to finitely many proper
  rational subspaces.
- [[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590 (tier 0)]]:
  Cert 1a (clause (a1), $<2^{136}$ `L13504` words per length-120 phase
  cell) supplies the label-count entropy rate $h=136/120$ in clause (b).
- [[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0)]]:
  supplies the kept-window reduction (`L13569` section 11 and Lemma 5.2)
  and the depth-one pd visit share (clause (b2)) used in clause (c).

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (subject to the published-import standing of Corvaja–Zannier
  2005).
- [ ] Investigate whether coupled four-congruence bounds can exclude the
  remaining non-agreeing passes in `count_of_centers` Statement 6.
