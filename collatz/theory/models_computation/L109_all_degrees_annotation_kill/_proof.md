---
name: theory/models_computation/L109_all_degrees_annotation_kill/_proof
desc: |
  Proof of L109: the two-ones engine (prefix identity, class closed
  form s = 2^{q-1} U(g), constant-k strata with the two-exponential
  identity (*), t = 0 thresholds with N = s), Lemma E
  (exponential-polynomial rigidity by Rolle induction), and the
  certificate grid — co-cell columns force triangular coefficient
  collapse, then the two-row slope comparison forces alpha = beta,
  impossible on the chosen stratum. Self-contained.
tags: []
sources: []
created: 2026-07-23T17:45:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L109_all_degrees_annotation_kill/_proof

[[theory/models_computation/L109_all_degrees_annotation_kill/_index|..]]

***

Conventions as on the claim index: rigs T_{m,b}, words p as parity
prefixes (LSB-first), j = |p|, a_p, val(p), d_p = 2^j - m^{a_p},
class representative s_p, threshold N_p. W(q, j) denotes the
two-ones word with ones exactly at positions q < j; g = j - q;
val(W(q, j)) = 2^{q-1} + 2^{j-1}, a = 2. All facts below are proved
here in full; the two-ones engine (E1)-(E3) and the grid shape with
the two-row endgame originate with the affine annotation kill
(in-area, its author cluster's page), and the credit is
discovery credit — the logical support is on this page.

**(P) Prefix identity.** For every word p of length j and every
n >= 1 in the class of p: T^j(n) = (m^{a_p} n + rho_p)/2^j, with
rho_0 = 0, rho_i = m rho_{i-1} + b 2^{i-1} at ones and
rho_i = rho_{i-1} at zeros.

*Proof.* Induction on j. j = 0: T^0(n) = n = (1 n + 0)/1. Step: let
v = T^{j-1}(n) = (m^{a'} n + rho_{j-1})/2^{j-1} by hypothesis, a'
the ones among the first j - 1 bits. If w_j = 0, v is even and
T^j(n) = v/2 = (m^{a'} n + rho_{j-1})/2^j. If w_j = 1, v is odd and
T^j(n) = (m v + b)/2 = (m^{a'+1} n + m rho_{j-1} + b 2^{j-1})/2^j.
QED.

Consequences used throughout: on the class of a dip word p,
T^j(n) - n = (rho_p - n d_p)/2^j, so T^j(n) < n iff n d_p > rho_p —
the threshold form of N_p. And since bit i + 1 is the parity of
T^i(n), which by (P) is determined by n mod 2^{i+1}, membership in
a length-j class is exactly a congruence n == s_p (mod 2^j).

**(E1) Two-ones classes.** For 1 <= q < j, g = j - q, the class of
W(q, j) under rig (m, b) is {n == s (mod 2^j), n >= 1} with
s = 2^{q-1} U(g), where U(g) is the unique odd residue in
(0, 2^{g+1}) with m U(g) + b == 2^g (mod 2^{g+1}).

*Proof.* The first q bits read 0^{q-1} 1 iff n = 2^{q-1} n_1 with
n_1 odd, and then T^q(n) = (m n_1 + b)/2. The remaining bits read
0^{g-1} 1 iff T^q(n) halves exactly g - 1 more times to an odd
value, i.e. v_2(m n_1 + b) = g, i.e.
m n_1 + b == 2^g (mod 2^{g+1}). Since m is odd it is invertible mod
2^{g+1}, pinning n_1 == U(g) (mod 2^{g+1}) with
U(g) = m^{-1}(2^g - b) mod 2^{g+1}; U(g) is odd (mod 2:
m U == 2^g - b == -b == 1, as g >= 1) and nonzero. The two pins fix
n modulo 2^{q-1} 2^{g+1} = 2^j — exactly one residue,
s = 2^{q-1} U(g), and the class is nonempty (s itself is a member).
QED.

**(E2) Constant-k strata and the two-exponential identity.** With
k = k(g) in [0, m) the unique index making
U(g) = (2^g - b + k 2^{g+1})/m integral, k(g) depends only on
2^g mod m, hence is constant along g-progressions with step a
multiple of ord_m(2); and on a constant-k stratum
m s = (1 + 2k) 2^{j-1} - b 2^{q-1} (*).

*Proof.* By (E1)'s congruence, k := (m U(g) - 2^g + b)/2^{g+1} is
an integer; 0 < U(g) < 2^{g+1} gives -1 < k < m, so
0 <= k <= m - 1. Reducing the defining equation mod m:
k == (b - 2^g) 2^{-(g+1)} (mod m) — a function of 2^g mod m alone,
hence of g mod ord_m(2). Substituting
m U(g) = 2^g - b + k 2^{g+1} into m s = 2^{q-1} m U(g):
m s = 2^{q-1}(2^g - b) + k 2^{j+1}/2 = (1 + 2k) 2^{j-1} - b 2^{q-1}.
QED.

So s is an exact linear form in the two independent exponentials
2^{j-1}, 2^{q-1} with rational slopes alpha = (1 + 2k)/m and
beta = -b/m, and alpha != beta on the grids below: for b = +1,
alpha >= 1/m > -1/m = beta; for b = -1, alpha = beta iff k = 0, and
the grid provably sits on the k = m - 1 stratum (Step 0).

**(E3) Thresholds on the grid witnesses (t = 0).**
rho(W(q, j)) = b (m 2^{q-1} + 2^{j-1}), and N_p = s on every
witness of the certificate grid.

*Proof.* The rho recursion of (P) on W(q, j): zeros before q leave
rho = 0; the one at q sets rho = b 2^{q-1}; zeros in between leave
it; the one at j sets rho = b (m 2^{q-1} + 2^{j-1}). For b = +1:
rho < d_p = 2^j - m^2 rearranges to m 2^{q-1} + m^2 < 2^{j-1}; the
grid's gap floor guarantees the non-strict form, and equality is
impossible (it would make the odd m >= 3 divide a power of 2); then
s d_p >= d_p > rho (s >= 1), so N_p = s. For b = -1: rho <= 0 and
s d_p > 0 >= rho unconditionally, so N_p = s. QED.

**Lemma E (exponential-polynomial rigidity).** Let
mu_1 < ... < mu_k be distinct positive reals and R_1, ..., R_k real
polynomials, not all zero. Then f(t) = sum_i R_i(t) mu_i^t has at
most n - 1 distinct real zeros, where
n = sum over nonzero R_i of (deg R_i + 1).

*Proof.* Induction on n. First discard every identically-zero
coefficient and reindex, so that all R_i != 0 — this changes
neither f nor n (which counts only nonzero terms) and is applied
again before every invocation of the induction hypothesis below. If
n = 1 then f = c mu^t with c != 0: no zeros. For n > 1: dividing by
mu_k^t preserves zeros and the statement's data (bases mu_i/mu_k,
one of them 1), so assume mu_k = 1. Then f' =
sum_{i < k} [R_i'(t) + R_i(t) ln(mu_i)] mu_i^t + R_k'(t). For
i < k, ln(mu_i) != 0, so R_i' + R_i ln(mu_i) has degree exactly
deg R_i (leading coefficient lead(R_i) ln(mu_i) != 0); and
deg R_k' = deg R_k - 1 (the term vanishing entirely if R_k is
constant). Case f' identically zero: if some R_i != 0 with i < k,
then f' is a not-all-zero exponential polynomial with parameter
n - 1, so by the induction hypothesis it has at most n - 2 zeros —
contradicting f' == 0 (infinitely many). Hence R_i == 0 for all
i < k, so f = R_k with R_k' == 0: R_k is a nonzero constant — and f
has NO zeros. Case f' not identically zero: f' has parameter
n' = n - 1, so by induction at most n - 2 distinct real zeros; by
Rolle, between consecutive distinct zeros of f lies a zero of f',
so f has at most n - 1 distinct zeros. QED.

**Corollary E'.** If f vanishes at n or more distinct points, all
R_i == 0.

**The certificate grid.** Fix a rig (m, b) and a polynomial family
(M, {L_r}); let d bound the total degree of the single form L_{r0}
met below.

*Step 0 (parameters).* Let e2 = v_2(M), pi the multiplicative order
of 2 modulo the odd part of M (pi = 1 if that part is 1), and
om = ord_m(2). Set D = lcm(2 om, pi, M), q0 = e2 + 2,
T = (d + 1)^2, g0 == 0 (mod 2 om) with g0 >= D + 4 om + 8, and
j0 = q0 + g0. At b = -1 no stratum search is needed: from the
defining congruence, k == (b - 2^g) 2^{-(g+1)} (mod m), and
g0 == 0 (mod om) gives 2^{g0} == 1 (mod m), so
k == -2 2^{-(g0+1)} == -1 == m - 1 (mod m): the grid's stratum is
k = m - 1 >= 2, never 0, for every odd m >= 3.

*Witnesses.* The 2(T + 1) two-ones words (q, j) in
{q0, q0 + D} x {j0 + D t : t = 0, ..., T}.

*Step 1 (co-cell and stratum).* All witnesses have a = 2. All
j-values are congruent mod M (D == 0 mod M). All
val = 2^{q-1} + 2^{j-1} are congruent mod M: modulo 2^{e2} every
term vanishes (q - 1 >= e2 + 1), and modulo the odd part the
exponents differ by multiples of pi. So all witnesses carry ONE
signature r0, and the single polynomial L = L_{r0} of total degree
<= d must fit all of them. All gaps g = j - q lie in g0 + D Z, and
D == 0 (mod om), so all witnesses lie on ONE constant-k stratum:
(*) holds across the grid with one (alpha, beta). The gap floor
g0 - D >= 4 om + 8 makes every witness a dip word satisfying the
(E3) t = 0 bound (2^{4 om} > m^4).

*Step 2 (row expansion).* Since y = a = 2 on every witness, L acts
through P(x, z) = L(x, 2, z); write
P(x, z) = sum_{w=0}^{d} P_w(x) z^w with P_w in Q[x],
deg P_w <= d. On the row q (c = 2^{q-1} fixed, j = j0 + D t), by
the binomial expansion of (c + 2^{j-1})^w:
P(j, val) = sum_{v=0}^{d} S_v^{(c)}(j) (2^{j-1})^v with
S_v^{(c)}(j) = sum_{w >= v} C(w, v) c^{w-v} P_w(j). Representation
on the row means, for t = 0, ..., T:
sum_v S_v^{(c)}(j0 + D t) (2^{j0-1+Dt})^v = alpha 2^{j0-1} (2^D)^t
\+ beta c. Setting mu_v = 2^{Dv} (distinct positive bases,
v = 0..d), the left-minus-right is an exponential polynomial in t
with coefficients R_v(t) = 2^{(j0-1)v} S_v^{(c)}(j0 + D t) for
v >= 2, R_1(t) = 2^{j0-1} [S_1^{(c)}(j0 + D t) - alpha], and
R_0(t) = S_0^{(c)}(j0 + D t) - beta c, each of degree <= d, so with
parameter n <= (d + 1)^2 = T. Vanishing at the T + 1 > n - 1 grid
points forces (Corollary E') every R_v == 0: S_v^{(c)} == 0 for
v >= 2, S_1^{(c)} == alpha, S_0^{(c)} == beta c, as polynomials in
x. (ROW c)

*Step 3 (triangular collapse).* The transform
{P_w} -> {S_v^{(c)}} is unipotent upper-triangular in the z-degree
filtration: S_d^{(c)} = P_d, and
S_v^{(c)} = P_v + sum_{w > v} C(w, v) c^{w-v} P_w. Applying (ROW c)
at c = 2^{q0-1} top-down: P_d == 0, then P_{d-1} == 0, ..., down to
P_2 == 0; then S_1 = P_1 == alpha (a constant polynomial), and
S_0 = P_0 + c P_1 == beta c gives P_0 == (beta - alpha) 2^{q0-1}.
(When the z-degree of P is 0, the v = 1 line of (ROW c) reads
0 == alpha, already a contradiction: alpha != 0 on the chosen
stratum — b = +1 gives 1 + 2k >= 1; b = -1 uses k != 0.)

*Step 4 (second row, slope contradiction).* Apply (ROW c') at
c' = 2^{q0+D-1}. With P_w == 0 (w >= 2) and P_1 == alpha already
forced, its v = 0 line reads P_0 == (beta - alpha) c'. Subtracting
the Step-3 value: (beta - alpha)(c - c') = 0 with c != c', so
alpha = beta — contradicting (E2) on the chosen stratum. So no
polynomial family represents s: claim (i).

*Step 5 (N and the pair).* On every witness N_p = s_p (E3), so a
family representing N represents s on the witness set and Steps 1-4
apply verbatim: claim (ii); and a family for the pair projects to
one per coordinate: claim (iii). QED.

Nothing above uses any property of (m, b) beyond m odd, m >= 3,
b = +-1 — (E1)'s inversion needs m odd; (E3)'s strict inequality
needs m >= 3 odd; Step 0's stratum forcing needs b = -1 only where
it is used — so the proof works verbatim for every such rig; the
statement's three rigs are the claim of record, and the evidence
probes five rigs beyond them.
