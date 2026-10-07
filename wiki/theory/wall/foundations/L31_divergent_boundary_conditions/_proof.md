---
name: theory/wall/foundations/L31_divergent_boundary_conditions/_proof
desc: |
  Proof of L31 (divergent boundary conditions): (i) by induction on
  the step type, (ii) by telescoping with elementary error bounds,
  (iii) by de-logarithmed integer chains from (i)/(ii) plus the
  no-11 ceiling, the cycle equation, and the block recoding,
  (iv) by weak-* compactness with a vanishing-step connectedness
  lemma, (v) by the valuation/0-run identity, (vi) by re-running
  the same accounting on the cousin maps.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T21:08:04Z
---

# theory/wall/foundations/L31_divergent_boundary_conditions/_proof

[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|..]]

***

Notation as in the statement: n_k = C^k(n_0) for a fixed positive
integer n_0, itinerary s = pi(n_0), odd-step count a(k), even-step
count e(k) = k - a(k), density alpha_k = a(k)/k, and the error sum
E_k of (ii). Throughout, "divergent" carries
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]'s package: n_k ->
infinity and the values n_k are pairwise distinct, so for every bound
B only finitely many indices have n_k <= B.

**(i) Exact orbit algebra.** Induction on k. Base:
2^0 n_0 = 3^0 n_0 + 0. At an odd step (s_k = 1, n_{k+1} = 3 n_k + 1,
a(k+1) = a(k) + 1, e(k+1) = e(k)), multiply the induction hypothesis
by 3 and add 2^{e(k)}: 2^{e(k)} n_{k+1} = 3 (2^{e(k)} n_k) + 2^{e(k)}
= 3^{a(k)+1} n_0 + (3 rho_k + 2^{e(k)}). At an even step (s_k = 0,
n_{k+1} = n_k / 2, e(k+1) = e(k) + 1), multiply both sides of the
target by 2: 2^{e(k)+1} n_{k+1} = 2^{e(k)} n_k = 3^{a(k)} n_0 +
rho_k. Unrolling the recursion gives the closed form: the odd step at
time j deposits 2^{e(j)}, which is then multiplied by 3 once for each
later odd step, i.e. 3^{a(k)-a(j)-1} times in total. Every summand is
positive, so rho_k >= 0 with strict positivity as soon as one odd
step has occurred, and discarding rho_k gives
n_k >= 3^{a(k)} n_0 / 2^{e(k)}.

**(ii) Log accounting.** At an odd step,
log n_{j+1} - log n_j = log(3 n_j + 1) - log n_j =
log 3 + log(1 + 1/(3 n_j)); at an even step it is -log 2. Summing
over j < k telescopes to the identity. Each error term is positive;
log(1 + x) <= x gives E_k <= sum 1/(3 n_j); and n_j >= 1 at odd steps
caps each term at log(4/3). Divergent case: fix eps > 0; by
distinctness only finitely many indices have 3 n_j < 1/eps, so there
is K_0 with every later error term < eps, whence
E_k <= E_{K_0} + eps k for k >= K_0 and limsup E_k / k <= eps for
every eps > 0: E_k = o(k).

**(iii)(a) Golden-mean ceiling.** The itinerary has no factor 11
([[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]): after an odd step
the value 3 n + 1 is even. So among s_0 ... s_{k-1} the a(k) ones are
separated by at least a(k) - 1 zeros: k >= 2 a(k) - 1, i.e.
a(k) <= (k+1)/2, i.e. a(k) <= ceil(k/2), and limsup alpha_k <= 1/2.

**(iii)(b) Universal floor.** From (ii) with n_k >= 1:
a(k) log 3 - e(k) log 2 + E_k >= -log n_0. Substitute
E_k <= a(k) log(4/3) and e(k) = k - a(k):
a(k) (log 3 + log 2 + log(4/3)) >= k log 2 - log n_0, and the
constant collapses exactly: log 3 + log 2 + log(4/3) = log 8 =
3 log 2. Hence alpha_k >= 1/3 - log n_0 / (3 k log 2) and liminf
alpha_k >= 1/3. De-logarithmed, the chain is the integer statement
n_0 * 8^{a(k)} >= 2^k (each odd step multiplies the value by at most
4 = (3n+1)/n at n = 1, each even step by 1/2, and n_k >= 1), tight
exactly at the pairs (n_0, k) = (2^m, m + 3j) with m, j >= 0. If the
orbit reaches 1 at time k_0 it rides the cycle (1, 4, 2) with one odd
step per three, so a(k) = a(k_0) + (k - k_0)/3 + O(1) and
alpha_k -> 1/3. Tightness on the trivial cycle: at n_j = 1 the error
term is exactly log(4/3), and per lap log 3 - 2 log 2 + log(4/3) = 0 —
every inequality in the chain is an equality in the limit.

**(iii)(c) Divergence window, graded form, envelope.** Rearranging
(ii): a(k) log 3 - (k - a(k)) log 2 = log n_k - log n_0 - E_k,
i.e. alpha_k log 6 = log 2 + (log n_k - log n_0 - E_k)/k. Since
n_k >= 1, log n_k >= 0, so alpha_k >= log2/log6 -
(log n_0 + E_k)/(k log 6), and E_k = o(k) on a divergent orbit by
(ii): liminf alpha_k >= log2/log6. Graded form: along a subsequence
realizing liminf alpha_k, pass to a further subsequence on which
(log n_k)/k converges; the limit is >= c := liminf (log n_k)/k, so
(liminf alpha_k) log 6 >= log 2 + c - limsup E_k/k = log 2 + c.
Envelope, crude form for every positive orbit: by (ii),
log n_k - log n_0 <= a(k) log 3 + a(k) log(4/3) - e(k) log 2 =
a(k) log 8 - k log 2 <= ceil(k/2) * 3 log 2 - k log 2 <=
((k+3)/2) log 2, i.e. n_k <= n_0 2^{(k+3)/2} (de-logarithmed:
n_k^2 <= n_0^2 2^{k+3}, attained with equality at n_0 = 1, k = 1).
Divergent asymptotic form: with E_k = o(k) and a(k) <= (k+1)/2,
log n_k <= a(k) log 3 - (k - a(k)) log 2 + o(k) <=
(k/2)(log 3 - log 2) + o(k) = (k/2) log(3/2) + o(k).

**(iii)(d) Hypothetical cycles.** On a period (n_p = n_0, a odd and
e = p - a even steps), (ii) telescopes to 0 = a log 3 - e log 2 +
E_p. A pure-halving positive cycle is impossible, so a >= 1 and
E_p > 0, forcing a log 3 < e log 2 strictly: delta = a/p <
log2/log6. The integer avatar comes from (i): the cycle equation is
n_0 (2^e - 3^a) = rho_p > 0, so 2^e > 3^a as integers. The floor
1/3 is (iii)(b) applied to the periodic orbit, whose alpha_k
converges to delta (a Cesaro average of a periodic pattern).
Equality analysis: delta = 1/3 forces the (iii)(b) chain to be
tight, i.e. E_p = a log(4/3); each error term is <= log(4/3) with
equality iff the odd value is 1, so every odd cycle value is 1 —
the trivial cycle. Nontrivial floor: on a nontrivial cycle every odd
value is >= 3, capping each error term at log(10/9); the (iii)(b)
computation with log(10/9) in place of log(4/3) has constant
log(3 * 2 * 10/9) = log(20/3), giving delta >= log 2 / log(20/3).
The window [log2/log(20/3), log2/log6) is nonempty since 20/3 > 6.
Conditional refinement: if every element of a nontrivial cycle
exceeds 2^71 then every odd value does, so each error term is
< 1/(3 * 2^71) by log(1 + x) < x, whence 0 < log2/log6 - delta =
E_p/(p log 6) < (a/p) * 2^{-71}/(3 log 6) < (1/2)(1/3) 2^{-71} <
2^{-72}, using a/p < 1/2 and log 6 > 1. Eventually periodic orbits:
alpha_k is a Cesaro average converging to the terminal cycle's
delta.

**(iii)(e) T-side recoding.** By
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]'s block structure, the
T-prefix of length m with b(m) ones expands to the C-prefix of
length k(m) = m + b(m) with a(k(m)) = b(m); hence
alpha_{k(m)} = b(m)/(m + b(m)) = beta_m/(1 + beta_m) exactly.
Consecutive C-times k(m), k(m+1) differ by 1 or 2, and between them
|alpha_k - alpha_{k(m)}| <= 2/k (changing k by at most 2 and a by at
most 1 moves a/k by at most 2/k), so liminf_k alpha_k =
liminf_m alpha_{k(m)}. The map x -> x/(1 + x) is a continuous
increasing bijection [0, 1] -> [0, 1/2], so it carries liminf to
liminf, and the thresholds correspond exactly:
(log2/log3)/(1 + log2/log3) = log2/(log3 + log2) = log2/log6. Thus
liminf alpha_k >= log2/log6 iff liminf beta_m >= log2/log3, and the
divergence floor transfers.

**(iv) Empirical-measure packaging.** The probability measures on
the compact metrizable space Sigma_GM are weak-* compact and
metrizable, so (delta^{(k)}) has limit points and its limit set V(s)
is closed, hence nonempty and compact. Invariance: for continuous f,
|integral f d(delta^{(k)}) - integral (f o sigma) d(delta^{(k)})| =
(1/k)|f(s) - f(sigma^k s)| <= 2 ||f||_inf / k -> 0, so every weak-*
limit is sigma-invariant. Support: each delta^{(k)} is supported on
the sigma-orbit of s, contained in the closed set X_s; weak-* limits
of measures supported in a closed set are supported in it. Symbolic
mirror: pi is a homeomorphism
([[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]), so
pi(K) = pi(cl{n_k}) = cl{pi(n_k)} = cl{sigma^k s} = X_s. Cylinder
window: [1] is clopen in Sigma_GM, so its indicator is continuous
and mu[1] = lim_i alpha_{k_i} for the subsequence realizing mu;
the limit inherits [log2/log6, 1/2] from (iii)(c) and the upper
edge below. Upper edge for every invariant measure: [11] misses
Sigma_GM, so mu[11] = 0; invariance gives mu[1] = mu(sigma^{-1}[1])
= mu[01] + mu[11] = mu[01] <= mu[0-cylinder] = 1 - mu[1], so
mu[1] <= 1/2. Natural-measure comparison: mu_M[1] = 1/3
([[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]), and 1/3 < log2/log6
iff 6 < 8. The rigidity room is the exact integer certificate
log2/log6 > 23/60 iff 2^60 > 6^23, with
2^60 = 1152921504606846976 > 789730223053602816 = 6^23, and
23/60 - 1/3 = 1/20. Connectedness of V(s): successive empirical
measures satisfy delta^{(k+1)} = (k/(k+1)) delta^{(k)} +
(1/(k+1)) (point mass at sigma^k s), so in any weak-* metric the
successive step sizes vanish. Vanishing-step lemma: in a compact
metric space, the limit set of a sequence whose successive steps
shrink to 0 is connected — if it split into nonempty closed A, B
with dist(A, B) = 3 eps > 0, the sequence visits the
eps-neighborhoods of both infinitely often while eventually every
step is < eps, so each crossing from near-A to near-B contains a
term at distance >= eps from both; those terms have a limit point
in neither A nor B, contradicting limit set = A union B.

**(v) Caveats.** (a) The 0-run of s starting at position k has
length exactly v_2(n_k): halvings continue until the odd part is
reached, then an odd step occurs. A 0-run of length L at position k
moves alpha down by at most the factor k/(k + L), which is o(1)
precisely when L = o(k); so (iii)(c) permits 0-run lengths
L_j -> infinity along the orbit provided L_j = o(k_j) — and since
v_2(n_k) <= log_2 n_k, runs as long as log_2(current value) are a
priori available. (iii)(c) is therefore a prefix-liminf statement
only, and no per-window (sliding-window) floor follows from it.
(b) 0^infinity lies in X_s iff the orbit's 0-runs are unbounded iff
sup_k v_2(n_k) = infinity iff 0 lies in Lambda, by
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]'s degenerate-point
criterion. So X_s may a priori contain the zero-density point
0^infinity while every mu in V(s) has mu[1] >= log2/log6:
statistics proved for V(s) do not transfer to arbitrary invariant
measures on X_s, and any rigidity statement must be phrased against
V(s) (or against invariant measures with mu[1] >= log2/log6), never
against X_s wholesale.

**(vi) Cousin displays.** 5n+1 (charter-style, odd n -> 5n + 1):
the odd-step increment is log 5 + log(1 + 1/(5 n_j)), and the
(iii)(c) computation with log 5 in place of log 3 gives the
divergence floor liminf alpha_k >= log 2 / log 10. Exact
comparison: log2/log10 < 1/3 iff 3 log 2 < log 10 iff 8 < 10. The
natural odd frequency of such maps is 1/3 only heuristically (the
L30 conjugacy is proved for C alone), but the direction is what
matters: the forced window contains the typical statistics, so this
accounting can never obstruct 5n+1 divergence — as it must not for
a map whose orbits are heuristically divergent. The eventual
rigidity mechanism must therefore consume the strict-overshoot gap
of (iv), a 3-versus-2 specific fact. 3n-1 (charter-style, odd
n -> 3n - 1): the odd-step increment is log 3 + log(1 - 1/(3 n_j))
with error terms in [log(2/3), 0), so on a period
0 = a log 3 - e log 2 + E_p with E_p < 0 forces 3^a > 2^e — the
cycle inequality reverses, integer form via the (i)-analog
n_0 (2^e - 3^a) = rho_p < 0 (every summand of rho carries the sign
of the additive constant -1). The two known nontrivial positive 3n-1
cycles comply: the period-5 cycle through 5 (odd values {5, 7}) has
delta = 2/5 with 6^2 = 36 > 32 = 2^5, and the period-18 cycle
through 17 (odd values {17, 25, 37, 55, 41, 61, 91}) has
delta = 7/18 with 6^7 = 279936 > 262144 = 2^18 — both sit just
above the threshold that 3n+1 cycles must sit strictly below. (The
negative-integer C-cycles through -5 and -17 are these two cycles under
n -> -n, and the one through -1 is the trivial 3n-1 cycle (1, 2).) QED
