---
name: research/record_depth_duality/characteristic_hard_factors/source_strata
desc: "Exact first and last correction strata retain absolute gap sources; finite counts and lattice boxes leave the uniform characteristic floor open."
tags: []
sources: []
created: 2026-10-30T08:05:35Z
updated: 2026-10-30T08:05:35Z
---

# research/record_depth_duality/characteristic_hard_factors/source_strata

[[research/record_depth_duality/characteristic_hard_factors/_index|..]]

[[research/record_depth_duality/characteristic_hard_factors/source_strata/evidence/_index|evidence/]]: Recompute finite native survivor sets, first/last correction slices and the held close-pair controls; optional solver probes remain inconclusive.

***

The [[research/record_depth_duality/characteristic_hard_factors/_index|complete boundedness sketch separates hard-factor supply, recurrence, arbitrary-path coverage and matching FAST]].
This page retains the absolute source and image in the arithmetic input.
All derivations and finite evidence here have author standing only.

## The precise missing floor

Let $S_n$ be the standard words of slope $\log_2(3)-1$, with
$S_1=B,S_2=BA,S_n=S_{n-1}^{a_n}S_{n-2}$. The lengths at the indicated
characteristic scales are 12,41,53,306,665. The separately anchored
initial B is not absorbed into this recursion.

[[theory/models_computation/L9536_dyadic_standard_power_floor/_index|The open dyadic floor]] asks for some $\eta>0,n_0$ such that

$$
\mu(S_n^j)\ge2^{\eta(j-1)q_n}\qquad(n\ge n_0),
$$

for every $j\in\{2\}\cup\{2^r:r\ge1,\ 2^r\le a_{n+1}\}$.
The square is required even when $a_{n+1}=1$.
The [[theory/models_computation/L9533_characteristic_factor_recurrence/_index|characteristic recurrence price]] and
[[theory/models_computation/L9537_dyadic_characteristic_floor_transfer/_index|conditional floor transfer]] yield restricted depth
at most $(144/\eta)\log_2 y+O(1)$ from this premise. They do not supply
arbitrary sub-record coverage. The general all-factor recurrence retains
its qualified $O(k^{133/10})$ price, requiring FAST at the resulting
cutoff rather than just at some positive exponential rate.

## Signed residues and the positive zero class

Use $G_A(d)=2d/3$ guarded by $3\mid d$ and
$G_B(d)=(4d-\epsilon)/3$, where $\epsilon\in\{-1,0,1\}$ is the
balanced residue of d modulo 3. For a length-k word put
$s_j=\sum_{i<j}(1+1_{w_i=B})$. The
[[theory/models_computation/L7960_gap_residues_and_visit_bound/_index|held residue description]] and
[[theory/models_computation/L9541_exact_guarded_composition_certificates/_index|exact guarded composition]] give

$$
2^{s_k}d\equiv\sum_{i:w_i=B}\epsilon_i3^i2^{s_k-s_{i+1}}
 \pmod {3^k}.
$$

Reduction modulo 3 and successive division recover every guard and the
unique correction row. The $3^{\#B(w)}$ correction rows give distinct
classes. The positive representative of the zero class is $3^k$, not an
excluded candidate: $\mu(A)=3$. All positive lifts must remain in counts.
If $N_w(Y)$ counts positive survivors, then exactly

$$
N_w(h3^k+r)=h3^{\#B(w)}+N_w(r),\qquad0\le r<3^k.
$$

An unrestricted sublinear-in-Y estimate with only a zero-class tail
therefore misses the positive density $3^{\#B-k}$. A bounded first-period
clustering estimate is a separate open possibility.

For critical mechanical words, each suffix exponent sum differs from its
length times $\log_2 3$ by less than one. Consequently the displayed
signed weights lie strictly between $\tfrac12 3^{k-1}$ and $2\cdot3^{k-1}$.
This statement needs the mechanical hypothesis; it does not hold for
arbitrary words or bound a variable-length signed sum away from zero.

For a block S of length q and exponent sum p, exact composition also gives
$3^q F_S(d)=2^p d-b_S(d)$ on its survivor classes. Repetition satisfies

$$
2^{jp}d\equiv\sum_{t<j}3^{tq}2^{(j-1-t)p}b_S(d_t)
\pmod {3^{jq}},
$$

with every intermediate source $d_t$ retained. This rational-base
re-expression is not an independence statement about the block digits.

## First and last nonzero corrections

If $d=3^r a$, $3\nmid a$, and $r<k$, then its first r corrections are zero,
the state at r is $2^{s_r}a$, and $w_r$ must be B. In particular,
the tail must be tested at $2^{s_r}a$, not at a. For $w=BBA,d=6$,
the stripped unit 2 survives BA while the required input 8 does not;
the original 6 fails BBA.

Choose $a_i=3^i2^{-s_{i+1}}\pmod {3^k}$ in $[0,3^k)$.
Fix first nonzero position r and sign $\sigma$. Put

$$
u=a_r/3^r,\quad \tau=\sigma u\bmod3\in\{1,2\},\quad
d=3^r(\tau+3t),\quad M=3^{k-r-1}.
$$

The exact constraint $1\le d\le X$ and the signed congruence become

$$
0\le t\le
\left\lfloor\frac{\lfloor X/3^r\rfloor-\tau}{3}\right\rfloor,\qquad
t\equiv\frac{\sigma u-\tau}{3}
 +\sum_{\substack{i>r\\w_i=B}}\frac{a_i}{3^{r+1}}\epsilon_i\pmod M.
$$

All divisions shown are integral. Fixing last nonzero position $\ell>r$
and sign $\zeta$ moves its term into the offset and leaves only
$r<i<\ell$ free. Single-nonzero and all-zero rows are separate cases in a
complete cover. The exact terminal valuation is

$$
v_2(d_k)=s_k-s_{\ell+1}.
$$

The last signed term in
$3^k d_k=2^{s_k}d-\sum_i\epsilon_i3^i2^{s_k-s_{i+1}}$
has uniquely least 2-adic valuation, which proves the formula.

These are exact reparametrizations and an endpoint valuation, not a
uniform source floor. The local evidence checks both directions on 642
first-sign slices and 1,404 first/last-sign slices, on every word of
lengths 1 through 6 at sources up to $\min(100,3^k-1)$.

## Finite source/image information

Complete bounded enumeration gives five survivors of $S_6$ below $2^{36}$:

| Source | Image | First failing A index in a second copy |
| ---: | ---: | ---: |
| 90842733 | 90653238 | 6 |
| 21938999220 | 21893235482 | 3 |
| 23872246009 | 23822449610 | 1 |
| 50293902474 | 50188991718 | 1 |
| 55493297379 | 55377540928 | 1 |

Indices are zero-based. Thus $\mu(S_6^2)>2^{36}$, and the same finite
bound holds for $S_7,S_8$, which contain that prefix. The count for $S_5$
at this cutoff is 549. At $2^{28}$ both $S_5$ and $S_6=S_5S_4$ have
one survivor; a product charge by the second block's density $1/243$
already fails there. The full counts and source witnesses are retained
and recomputed by the local evidence.

The 306/665 lower bounds inherit a common prefix; they do not establish
proportional gain at either scale. A larger minimum census is not the
needed construction.

## Lattice-box limits and the next input

For the first/last stratum, use lattice rows $(M,0,\ldots,0)$ and
$(c_i,L e_i)$, with $L=\max(1,U)$ and the exact offset. Verify the
unimodular LLL transformation and invert the unscaled integer matrix over
the rationals. This bounds every integer basis coefficient in the
original source/digit box. Only exclusion of that entire box proves the
slice empty.

Finite probes fix r=0 and, in the two-boundary version, the last B
position with either sign. They are not all strata. At the budgets below,
all large bit-vector solver calls were inconclusive. The encoding bounds
the entire integer range of each column before choosing its signed bit
width, preventing wraparound.

| Word and cutoff | First-only dimension | Both-boundary dimension | Both-boundary enclosing-box bits |
| --- | ---: | ---: | ---: |
| $S_5,2^{26}$ | 24 | 23 | 47.18–47.46 |
| $S_6^2,2^{36}$ | 62 | 61 | 213.64–214.27 |
| $S_7,2^{76}$ | 179 | 178 | 1014.42–1014.53 |
| $S_8,2^{166}$ | 389 | 388 | 3114.55–3114.60 |

These overcounts do not lower-bound the necessary computational work.
Three-second solver limits assert no exclusions. The optional producer
reconstructs the exact queries; time-dependent solver outcomes are not
proof evidence.

[[theory/models_computation/L9540_close_pairs_in_gap_domains/_index|The held close-pair construction]] rules out replacing absolute location by
survivor spacing. Every no-AA word has two positive survivors entering at
distance 2 if it starts B, or 3 if it starts A, and leaving at distance 2.
At $S_4$ the pair is $122634,122636\mapsto120984,120986$.
The residue construction also works at 306 and 665. These large translated
pairs do not refute the floor from zero, and their difference is not a
second autonomous copy of the native gap process.

The open input is a symbolic exclusion of the absolute paired boxes,
stable under standard-word concatenation and with controlled certificate
size. Fixing two boundary units has not compressed the interior signed
states. All phases, boundaries, the initial B and the original endpoint
must remain available to the conditional consumer.
