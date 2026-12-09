---
name: theory/g0_cycles/L118_joint_local_blindness/_proof
desc: |
  Proof of L118: the orbit affine formula and the class-to-word
  bijection (part A(i)), the cylinder normal form of the joint
  local system with the one-bit refinement boundary (part A(ii)),
  segment realization at every scale with ratio convergence and the
  m-dependent failure of spread bounds (part B), and the layer-map
  consequence (part C).
tags: []
sources: []
created: 2026-07-23T16:50:00Z
updated: 2026-12-09T08:10:39Z
---

# theory/g0_cycles/L118_joint_local_blindness/_proof

[[theory/g0_cycles/L118_joint_local_blindness/_index|..]]

***

Map: shortcut T(x) = (3x + 1)/2 for odd x, x/2 for even x, on Z.
Throughout, w = (k_1, e_1, ..., k_m, e_m) is a circuit pattern
(k_i, e_i >= 1), its parity word is
1^{k_1} 0^{e_1} ... 1^{k_m} 0^{e_m} of length
n(w) = sum_i (k_i + e_i) with odd count K = sum_i k_i, and "x_0
realizes w as an orbit segment" means the first n(w) parities of
x_0, T(x_0), T^2(x_0), ... spell the parity word.

## Lemma 0 (orbit affine formula)

For every x in Z and j >= 0, T^j(x) = (3^{a_j} x + rho_j) / 2^j,
where a_j counts the odd steps among the first j and rho_j is an
integer depending only on the first j parities (rho_0 = 0, and
rho_{j+1} = 3 rho_j + 2^j at an odd step, rho_{j+1} = rho_j at an
even step).

*Proof.* Induction on j. At an even step
T^{j+1}(x) = T^j(x)/2 = (3^{a_j} x + rho_j)/2^{j+1}; at an odd
step T^{j+1}(x) = (3 T^j(x) + 1)/2 =
(3^{a_j + 1} x + 3 rho_j + 2^j)/2^{j+1}. Both branches preserve
the form and the recurrence. The recurrence consumes only the
parities, so rho_j depends on the parity prefix alone. (This is
the affine calculus of the cycle equation -- L1/L2 territory --
re-derived here so the page stands self-contained.) ∎

## Part A(i) -- the class-to-word bijection

**Lemma A1.** For every N >= 1, the first N parities of x under T
depend on x through x mod 2^N only, and the induced map from
residue classes mod 2^N to length-N parity words is a bijection.

*Proof.* Dependence, by induction on N: for N = 1 the first parity
is x mod 2. Suppose the first N parities of x and x' agree
whenever x ≡ x' (mod 2^N), and take x' = x + 2^{N+1} t. The first
N parities agree (x ≡ x' mod 2^N), so both orbits carry the same
a_N, rho_N, and by Lemma 0 T^N(x') = T^N(x) + 3^{a_N} 2^{N+1} t /
2^N = T^N(x) + 2 * 3^{a_N} t ≡ T^N(x) (mod 2): parity N + 1
agrees. So the first N + 1 parities depend on x mod 2^{N+1} only.

Bijectivity, by induction on N with surjectivity: both parities
occur mod 2 (base). If every length-N word is realized by some
class c mod 2^N, consider the two lifts c and c + 2^N mod 2^{N+1}.
By Lemma 0 their orbit values after N steps differ by
3^{a_N} 2^N / 2^N = 3^{a_N}, an odd number -- so the two lifts
realize the two distinct continuations of the word. Every
length-(N+1) word is therefore realized, and since there are
2^{N+1} classes and 2^{N+1} words, the map is a bijection. ∎

Lemma A1 is sign-agnostic: Lemma 0 holds on all of Z and the
argument never uses positivity. (This parity-vector residue bijection is
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]],
also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]],
re-derived directly here; attribution only, nothing is consumed from
either paper.)

## Circuit coordinates

Let x_0 realize w as an orbit segment. The i-th run start z_i is
the odd value opening the i-th maximal 1-run (z_1 = x_0). Write
u_i := (z_i + 1)/2^{k_i}.

**Lemma A2 (v_2-decrement).** For odd z with v_2(z + 1) = k >= 1:
the first k parities of z are 1^k, T^k(z) = (3/2)^k (z + 1) - 1 =
3^k u - 1 with u = (z + 1)/2^k odd, and the (k+1)-th parity is 0.
Conversely, if the parity word of odd z opens with exactly the run
1^k 0 then v_2(z + 1) = k.

*Proof.* For odd z, T(z) + 1 = (3z + 3)/2 = (3/2)(z + 1), so
v_2(T(z) + 1) = v_2(z + 1) - 1 while v_2(z + 1) > 1, and each such
step has odd input (v_2(z + 1) >= 1 forces z odd). After k steps,
v_2 of (value + 1) reaches 0, i.e. the value 3^k u - 1 is even --
parity 0. The converse reads the same computation backwards: a run
of exactly k ones followed by a zero forces v_2(z + 1) = k. ∎

Consequently, on a segment realizing w: v_2(z_i + 1) = k_i for
every i (the run conditions JC-i), the value after run i is
3^{k_i} u_i - 1, and the following 0-run of length e_i (followed
by a 1, for i < m) means exactly v_2(3^{k_i} u_i - 1) = e_i with
z_{i+1} = (3^{k_i} u_i - 1)/2^{e_i} (the gap coordinates JG-i,
interior descent exactness); the trailing 0-run asserts only
v_2(3^{k_m} u_m - 1) >= e_m, because equality there would pin
parity number n(w) + 1, which the word does not contain.

## Part A(ii) -- cylinder normal form

**Theorem A.** For every circuit pattern w, the joint local system
J(w) -- the conjunction of JC-i and JG-i for all i = 1..m
simultaneously, no cyclic closure -- is equivalent to "x_0
realizes w's parity word", hence by Lemma A1 to the single
congruence x_0 ≡ c(w) (mod 2^{n(w)}) for one class c(w). One
congruence class and nothing more: the jointness of the m run
conditions is syntactic, not semantic.

*Proof.* The two displays above translate word realization into
exactly JC-i + JG-i (with the trailing inequality), and conversely
the conditions force the parity word run by run: v_2(z_i + 1) =
k_i opens the run 1^{k_i} 0, and v_2(3^{k_i} u_i - 1) = e_i (resp.
>= e_m) makes the following 0-run have length exactly e_i (resp.
at least e_m, so the first n(w) parities close with 0^{e_m}). So
J(w) = word realization = the w-cylinder, by Lemma A1 one class
mod 2^{n(w)}. ∎

**The one-bit refinement boundary.** The all-equality variant --
descent exactness imposed at i = m too -- is strictly finer: by
Lemma A2 the assertion v_2(3^{k_m} u_m - 1) = e_m pins the parity
of step n(w) + 1 (it forces parity 1 there, where the inequality
leaves it free), so the variant is one class mod 2^{n(w)+1}, half
the cylinder. The smallest witness: x = 5 realizes the word 10
(k = (1), e = (1), n = 2) with v_2(3 * 3 - 1) = 3 > 1 -- in the
cylinder, outside the variant. Treating the two systems as
equivalent is a model-class transport error. The extra bit is
profile-irrelevant: the run starts z_1, ..., z_m are functions of
the first n(w) parities and x_0 alone, so parts (B) and (C) hold
verbatim under either reading.

## Part B -- segment realization at every scale

**Theorem B.** Let w be any circuit pattern. (i) The positive odd
integers realizing w as an orbit segment are exactly the positive
members of the class c(w) mod 2^{n(w)} -- an infinite arithmetic
progression; in particular realizers exist at every scale beyond
the least member. (ii) As x_0 grows through the class, every run
start grows -- z_i >= 2^{-n(w)}(x_0 + 1) - 1 -- and the run-start
ratios converge to the word drift ratios:
z_{i+1}/z_i -> 3^{k_i} 2^{-(k_i + e_i)}. (iii) No function of the
joint local data bounds the realizable minima spread
R = max_i z_i / min_i z_i below the drift spread of the pattern,
and m-dependent bounds fail too: for each fixed m >= 2 the
supremum of realizable drift spreads is infinite.

*Proof.* (i) Theorem A: realizers = the w-cylinder, whose members
are odd (the word opens with 1), and its positive members form the
progression c(w) + 2^{n(w)} N.

(ii) Lower bound: each of the n(w) steps of the segment shrinks
value + 1 by at most a factor 2 -- at an odd step
value + 1 -> (3/2)(value + 1) grows; at an even step
value + 1 -> (value + 2)/2 <= value + 1 halves at worst -- so
z_i + 1 >= (x_0 + 1)/2^{n(w)}, i.e.
z_i >= 2^{-n(w)}(x_0 + 1) - 1, and every z_i grows with x_0
through the class. Ratios: from JG-i,
z_{i+1} = 3^{k_i} 2^{-(k_i + e_i)} (z_i + 1) - 2^{-e_i}, so
z_{i+1}/z_i = 3^{k_i} 2^{-(k_i + e_i)} (1 + 1/z_i) -
1/(2^{e_i} z_i) -> 3^{k_i} 2^{-(k_i + e_i)} as z_i -> infinity.

(iii) Suppose some function of the joint local data bounded R
below the drift spread of some pattern w*. Pick x_0 large in the
class c(w*): by (i) and (ii) its integer segment satisfies all of
J(w*) while its spread approaches w*'s drift spread -- a
contradiction. Drift spreads are unbounded over ascending tower
patterns (rising drift prod_i (3/2)^{k_i} 2^{-1} with
delta-geometric k_i grows without bound in m), which disposes of
m-uniform bounds; and for each fixed m >= 2, already the order-2
subfamily k = (k_1, 1), e = (1, 1) has drift ratio
3^{k_1} 2^{-(k_1 + 1)} = (3/2)^{k_1}/2 -> infinity as
k_1 -> infinity, so the supremum of drift spreads over order-m
patterns (pad with m - 2 unit circuits) is infinite for every
m >= 2. ∎

## Part C -- layer map and the residual object

Three local layers of the cycle problem are each separately
profile-blind: the Archimedean layer -- the real relaxation of the
cycle equation is satisfiable at every scale with flat profiles
(L5, the real-relaxation barrier) -- the identity layer -- the
rotation identity catalog holds for the forced rational solution
of every parity word
([[theory/g0_cycles/L117_rotation_identity_catalog/_index|L117]] part
(B)) -- and the 2-adic-positional layer (Theorems A and B). The
joint local system exhausts the local constraints of the circuit
frame, and by Theorem A it carries exactly the information of the
word. What the local layers do not see, and the only equation
coupling them, is cyclic closure: D(w) | rho(w) with
D(w) = 2^{n(w)} - 3^K and rho(w) the word's affine constant
(Lemma 0), which selects the single forced rational solution
rho(w)/D(w) out of the w-cylinder and demands it be a positive
integer inside the size window. Any profile constraint in this
frame must therefore couple the 2-adic address c(w) to the
Archimedean magnitude of the forced solution across that single
congruence. No identity of the L117 catalog and no local argument
does this; the question is recorded on the open door
closure_coupled_profile_constraint. ∎
