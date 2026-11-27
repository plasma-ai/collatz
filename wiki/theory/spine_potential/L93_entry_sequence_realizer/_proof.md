---
name: theory/spine_potential/L93_entry_sequence_realizer/_proof
desc: |
  Proof of L93 (entry sequence realizer, stage 1): Lemma V by
  induction on word length and one-block transport algebra; the
  realizer theorem by concatenation of exact valuation classes.
tags: []
sources: []
created: 2026-07-23T12:30:00Z
updated: 2026-11-11T03:04:35Z
---

# theory/spine_potential/L93_entry_sequence_realizer/_proof

***

Conventions as on the [claim page](_index.md): Syr_{a,b}(n) =
(an + b)/2^{v(n)} on odd n with a, b odd; a finite word
u = (u_1, ..., u_L) of positive integers has e(u) = sum u_i; "n's orbit
realizes u exactly" means v(x_j) = u_{j+1} for j = 0, ..., L-1. All
congruences are between odd 2-adic integers, and every class statement is
a congruence mod a power of 2, so it applies verbatim to odd elements of
Z_2 (in particular to x_W, an odd 2-adic unit).

**Lemma V (exact valuation-word classes).**

- (V1) The odd integers whose orbit realizes u exactly form EXACTLY ONE
  residue class mod 2^{e(u)+1}, and it is nonempty.
- (V2) (Transport.) If odd y, x realize the same exact v-word of e evens
  over j blocks then Syr^j(y) - Syr^j(x) = a^j (y - x)/2^e, so
  v2(Syr^j y - Syr^j x) = v2(y - x) - e.
- (V3) (Exact divergence.) If the orbit v-words of odd y, x agree exactly
  for j blocks (e evens) and block j+1 has valuation A on y's orbit and B
  on x's with A != B, then v2(y - x) = e + min(A, B) EXACTLY.
- (V4) (Forcing.) If v2(y - x) >= e + 1 where e is the evens of x's first
  j blocks, then y's orbit realizes x's exact v-word for those j blocks.
  In particular v2(y - x_W) >= m sigma + 1 forces y to follow W's v-word
  for m full periods.

**Proof.** (V1) Induction on L. Base L = 0: the odd class (1 mod 2). Step:
suppose the exact-u' class (u' = the first L-1 letters, e' = e(u')) is one
nonempty class C mod 2^{e'+1}, and on C the (L-1)-th odd iterate is the
single affine form n_{L-1} = (a^{L-1} n + rho)/2^{e'} with 2^{e'} dividing
exactly (the affine window form: on the exact-u' class the odd iterates
are n_k = (a^k n + rho_k)/2^{e_k}, e_k = u_1 + ... + u_k, with rho_0 = 0
and rho_{k+1} = a rho_k + b 2^{e_k} depending on u' alone -- by induction
on k, a n_k + b = (a^{k+1} n + rho_{k+1})/2^{e_k}, and v(n_k) = u_{k+1}
divides that by exactly 2^{u_{k+1}}; this is L26's (B2), stated and proved
there for (a, b) = (3, 1), with a, b in place of 3, 1). The added condition
v(n_{L-1}) = u_L reads a n_{L-1} + b = 2^{u_L} (mod 2^{u_L+1}): one
condition on n_{L-1} mod 2^{u_L+1}. The affine map n -> n_{L-1} sends the
subclasses of C mod
2^{e'+u_L+1} onto the odd classes mod 2^{u_L+1} bijectively: it is
injective because two distinct preimages differ by t 2^{e'+1+s} with t
odd and 0 <= s <= u_L - 1, so their images differ by t a^{L-1} 2^{1+s},
nonzero mod 2^{u_L+1}; it is surjective by counting (2^{u_L} classes on
each side). So
exactly one subclass of C mod 2^{e'+u_L+1} = 2^{e(u)+1} realizes u, and it
is nonempty.

(V2) The shared exact v-word makes both orbits divide by the same 2-powers
with the same additive constants: Syr^j(y) = (a^j y + rho_j)/2^e and
Syr^j(x) = (a^j x + rho_j)/2^e with the SAME rho_j and e (both are
determined by the v-word alone); subtract, and a is odd.

(V3) By (V2), v2(y - x) = e + v2(n_j(y) - n_j(x)) where n_j denotes the
j-th odd iterates, whose next blocks have valuations A != B; say A < B.
Then a n_j(y) + b = 2^A (mod 2^{A+1}) while a n_j(x) + b = 0
(mod 2^{A+1}) (since B >= A + 1), so a (n_j(y) - n_j(x)) = 2^A
(mod 2^{A+1}): v2(n_j(y) - n_j(x)) = A = min(A, B). No cancellation is
possible because A != B.

(V4) Induction on blocks: at each block, y = x (mod 2^{(evens so far)+v+1})
forces y's next valuation to equal x's by the one-block case of (V1) (both
sit in the same one-block class), and the iterates stay congruent by (V2).
For the shadow form take x = x_W, whose exact v-word is V repeated. QED.

**Theorem (stage-1 realizer).** Let W be an expanding periodic word with
v-labels V = (v_1, ..., v_P), sigma = sum v_i, periodic point x_W (an odd
2-adic unit; for a > 0 negative exactly when b > 0, and nothing below
reads the sign). Let 0 <= d_1 < ... < d_N be any prescribed depths. Set
m_i = ceil(d_i/sigma), c = v_1 + 1, and

    U = V^{m_1} c V^{m_2} c ... c V^{m_N}

(|U| = P sum m_i + (N-1) blocks, e(U) = sigma sum m_i + (N-1)(v_1 + 1)
evens). By (V1) the exact-U class is one nonempty class mod 2^{e(U)+1}.
Then EVERY positive odd integer n_0 in that class satisfies, along its
orbit, with p_i = (m_1 + ... + m_{i-1}) P + (i-1) and q_i = p_i + m_i P:

- (ENTRY) v2(x_{p_i} - x_W) >= m_i sigma + 1 >= d_i + 1 > d_i for every i.
  When the next letter after the i-th V-run differs from v_1 -- always
  true for i < N via the connector c, and for i = N whenever n_0's
  (|U|+1)-th valuation differs -- the entry depth is EXACTLY
  m_i sigma + min(next, v_1) by (V3); for interior entries this is
  m_i sigma + v_1.
- (EXIT) For i < N: v2(x_{q_i} - x_W) = v_1 EXACTLY. For prescriptions
  with d_1 > v_1 this is a GENUINE exit: the depth profile rises above
  d_i, falls to v_1 strictly below every entry threshold, and rises above
  d_{i+1}.
- (EXPLICITNESS) n_0 may be taken as the least positive member of the
  class (n_0 < 2^{e(U)+1}); the class, all block indexes p_i, q_i, and
  the certified depth values (m_i sigma + v_1 at interior entries, v_1
  at exits, the bound m_N sigma + 1 at the last entry) are computed by
  exact integer arithmetic; the measured last-entry depth
  v2(x_{p_N} - x_W) is finite unless x_{p_N} = x_W, in which case the
  orbit has landed on the periodic point and follows W forever; when
  a > 0 and a + b > 0, every orbit value is a positive integer.

**Proof.** The orbit of n_0 realizes U exactly, by definition of the
class. ENTRY: the itinerary from block p_i begins with V^{m_i} (the
construction of U), and x_W's itinerary is V repeated; both exactly share
m_i P blocks with m_i sigma evens, so by the uniqueness in (V1) both lie
in the same class mod 2^{m_i sigma + 1}: v2(x_{p_i} - x_W) >=
m_i sigma + 1, and m_i sigma >= d_i since m_i = ceil(d_i/sigma). The
exact-value refinement is (V3) applied at the first post-run letter.
EXIT: at block q_i the orbit's next valuation is the connector letter
c = v_1 + 1 while x_W's stream (phase 0) has v_1; (V3) with empty shared
prefix gives v2(x_{q_i} - x_W) = min(v_1 + 1, v_1) = v_1. Ordering:
p_i <= q_i < p_{i+1} = q_i + 1, with p_1 = q_1 exactly when d_1 = 0.
Positivity: n_0 is odd and positive, and
for a > 0, a + b > 0 Syr preserves positivity on positive odd integers
(a n + b >= a + b > 0 for odd n >= 1). QED.

**Remark (dependency shape).** The affine-form fact used in (V1)'s
induction step (one affine form per exact class, denominator exactly
divided) is derived inline there for general odd (a, b); L26's (B2) is its
(3, 1) instance, cited for attribution only: L26's statement field states no
affine form, and no step here consumes a result of L26.
(V2)-(V4) and the realizer are self-contained one-block algebra over (V1).
The exact one-class statement (V1) generalizes the landing classes of L37
(their L = 1 joint-(v, t) case) to arbitrary pure-v words by a different,
simpler induction.
