---
name: theory/g0_cycles/L576_uniform_area2_exclusion/_proof
desc: |
  Proof dossier for L576 (candidate proof awaiting adversarial
  audit; the repaired successor of the audited dossier): the exact
  two-defect collapse, the normalization lemma, the two-step
  Wronskian lemma W2S, absolute seam coordinates and the staircase
  cover, the witness lemmas, the repaired size lemma with exact
  integer predicates (49 q_{j+1} / 16 q_{j+1}), the cover lemma under
  Cond2/Cond2'' with exact interlocks, and the level closure with the
  exact-display four-application EIM tail.
tags: []
sources: []
created: 2026-07-29T16:45:00Z
updated: 2026-10-07T21:08:59Z
---

# theory/g0_cycles/L576_uniform_area2_exclusion/_proof

[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|..]]

***

Every label below is the claim ladder's: the dossier as a whole is a
**candidate proof awaiting adversarial audit** — author-recorded; the
claim is open, so no tier is asserted.
The machine layer is [[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/_index|evidence/]]
(exact integer arithmetic throughout; exhaustive at every enumerable
level).

## 0. Objects and imports

[[theory/g0_cycles/L372_area1_shell/_index|L372]]'s notation: convergents
p_j/q_j of alpha = log2 3, conductors D_j = 2^{p_j} - 3^{q_j}, standard
words s_j = s_{j-1}^{a_j} s_{j-2} (s_0 = (1), s_1 = (2)), and for a word
w = (e_0..e_{q-1}) with prefix heights E_m = e_0 + ... + e_{m-1}, the
Bohm-Sontacchi numerator rho(w) = SUM_{m<q} 3^{q-1-m} 2^{E_m}. Write
P = p_j + p_{j-1}, and abbreviate D = D_j, D' = D_{j-1}, D'' = D_{j-2},
p = p_j, q = q_j, p' = p_{j-1}, q' = q_{j-1}, p'' = p_{j-2},
q'' = q_{j-2}. A **two-defect word** w' is any word obtained from a
rotation of s_j by two seam moves (s_1, d_1), (s_2, d_2) at distinct
cyclic seams s_1 != s_2, d_r in {+-1} (a seam move (s, d) sends the
letter pair (e_{s-1}, e_s) to (e_{s-1}+d, e_s-d)); letter validity is
NOT assumed.

Imports, consumed at the stated strength of their rows:

- **(4)** the Wronskian rho_j D' - rho_{j-1} D = (-1)^j 2^{P-2} and its
  corollary gcd(D_j, D_{j-1}) = 1 (L372's proof, section 1; tier read
  live from the ledger).
- **(S)** 0.3 * 3^{q_j}/q_{j+1} < |D_j| < 0.8 * 3^{q_j}/q_{j+1}, and the
  identical certified inequality one and two levels down (L372's proof,
  section 0; the j-2 instance is an explicit import at its own level).
- **(V)** m*alpha - 2.1 <= v_m <= m*alpha + 1.1 for 1 <= m <= q_j - 1,
  where v_m in {E_m, E_m - 1} (L372's proof, section 0).
- **theta** |p_i - q_i alpha| < 1/q_{i+1}; used only as |theta| <= 1/12
  for i >= 3.
- **[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]** (tier read
  live) exactly as L372's section 5 consumes it:
  q_{j+1} < 360 q_j^{13.3}, i.e. log3 q_{j+1} < 13.3 log3 q_j + 5.37.

No prime of any D_j is consulted, no factorization, no quotient bound,
and no row outside this list is consumed.

## 1. The exact two-defect collapse

**Lemma C1 (the collapse; candidate proof awaiting adversarial audit).**
At level j >= 3, cut the rotated necklace at position i with base cut
height h_i, and let the two interior signed unit height defects
contribute u_r = c_r 2^{v_r} 3^{b_r} (r = 1, 2) per the perturbation law
(A) below. Then

    D | rho(w')  <=>  D | C_i,   where
    C_i = (-1)^j 3^i 2^{P-2} +
          D'(c_1 2^{h_i+v_1} 3^{b_1} + c_2 2^{h_i+v_2} 3^{b_2}).

*Proof.* Three steps and a substitution.

(A) *Perturbation law.* A seam move (s, d) changes exactly one prefix
height: E_s -> E_s + d (heights below s do not read e_{s-1}; heights
above s absorb +d and -d). So rho's s-th summand 3^{q-1-s} 2^{E_s}
moves by +3^{q-1-s} 2^{E_s} when d = +1 and by -3^{q-1-s} 2^{E_s - 1}
when d = -1 — an additive increment c 2^v 3^b with c = d,
v = E_s - [d = -1], b = q-1-s. Two moves at distinct seams perturb
distinct summands, so the increments add.

(B) *Rotation transport.* For s = uv with |u| = i, E(u) = h_i, put
A' = SUM_{k<i} 3^{i-1-k} 2^{E_k(u)} and
B = SUM_{t<q-i} 3^{q-1-i-t} 2^{E_t(v)}. The concatenation identity
rho(uv) = 3^{|v|} rho(u) + 2^{E(u)} rho(v) gives
rho(uv) = 3^{q-i} A' + 2^{h_i} B and rho(vu) = 3^i B + 2^{p-h_i} A',
hence 3^i rho(uv) - 2^{h_i} rho(vu) = (3^q - 2^p) A' = -D A' — an
exact integer identity, so rho of any rotation determines rho of the
base word up to units mod D (2 and 3 are units: D is odd and prime
to 3).

(C) *The Wronskian* (import (4)): rho_j D' - rho_{j-1} D =
(-1)^j 2^{P-2}, and gcd(D, D') = 1.

Multiplying rho(w') by the unit 2^{h_i} D' and substituting (B) then
(C) collapses the base-word term to the Wronskian monomial and each
defect increment to its D'-multiplied monomial, giving exactly C_i;
divisibility by D is preserved throughout because every factor
introduced is a unit mod D. QED

*Term count (a recorded fact about this object, not an import).*
Unexpanded, C_i is a THREE-monomial integer; expanding D' makes it
five signed 2-3-monomials generically; writing C_i = tD introduces an
unrestricted moving integer t. It is not a fixed-coefficient four-term
S-unit equality under any normalization found.

## 2. The normalization lemma

**Lemma N (proved; elementary).** Write the collapsed integer as
C = SUM_{k=0}^{2} sigma_k N_k 2^{alpha_k} 3^{beta_k}, with
(sigma_0, N_0, alpha_0, beta_0) = ((-1)^j, 1, P-2, i) and, for r = 1, 2,
(sigma_r, N_r, alpha_r, beta_r) = (c_r sgn D', |D'|, h_i+v_r, b_r).
Let lambda, mu, u_0, u_1, u_2 be any integers with
e_k := alpha_k + u_k p - lambda >= 0 and
f_k := beta_k - u_k q - mu >= 0 for k = 0, 1, 2, and set
C' := SUM_k sigma_k N_k 2^{e_k} 3^{f_k}. Then
C' == 2^{-lambda} 3^{-mu} C (mod D), hence D | C <=> D | C'.

*Proof.* Each monomial is multiplied by
2^{u_k p - lambda} 3^{-u_k q - mu} = 2^{-lambda} 3^{-mu} (2^p/3^q)^{u_k},
and 2^p == 3^q (mod D); gcd(6, D) = 1. QED

**Certificate.** If for some such (lambda, mu, u) the normalized value
satisfies 0 < |C'| < |D|, then D does not divide C', hence not C, hence
(Lemma C1) not rho(w'). Each certificate is a two-line exact-integer
proof, checkable in isolation. The global shift
(u + c, lambda + cp, mu - cq) is a no-op, so u normalizes to
min_k u_k = 0; for fixed u the strongest certificate takes
lambda = min_k(alpha_k + u_k p), mu = min_k(beta_k - u_k q).

## 3. The two-step Wronskian lemma

**Lemma W2S (candidate proof awaiting adversarial audit;
machine-verified exactly at j = 3..10 by two independent
implementations).** For every j >= 2,

    rho_j D'' - rho_{j-2} D_j
        = (-1)^{j-1} 3^{q''} S_{a_j} 2^{p' + p'' - 2},

where S_a = SUM_{t=0}^{a-1} 3^{(a-1-t) q'} 2^{t p'}. In particular,
when a_j = 1 the right side is the pure monomial
(-1)^{j-1} 3^{q''} 2^{p' + p'' - 2} (S_1 = 1), and gcd(D_j, D'')
divides S_{a_j}; at a_j = 1, gcd(D_j, D'') = 1.

*Proof.* Write u = s_{j-1}, a = a_j, x = rho_{j-1}, rho'' = rho_{j-2}.
The concatenation identity applied to s_j = u^a s_{j-2} gives
rho_j = 3^{q''} S_a x + 2^{a p'} rho'' (unrolling
rho(u^a) = x SUM_{t<a} 3^{(a-1-t) q'} 2^{t p'}). Then

    rho_j D'' - rho'' D_j = 3^{q''} S_a x D'' + rho''(2^{a p'} D'' - D_j),

and direct expansion gives D_j - 2^{a p'} D'' = 3^{q''}(2^{a p'} -
3^{a q'}) (the 2^{a p' + p''} terms cancel, using p_j = a p' + p'' and
q_j = a q' + q''), with 2^{a p'} - 3^{a q'} = D' Shat_a,
Shat_a = SUM_{t<a} 2^{(a-1-t) p'} 3^{t q'} = S_a (reindex t -> a-1-t).
So rho_j D'' - rho'' D_j = 3^{q''} S_a (x D'' - rho'' D') =
(-1)^{j-1} 3^{q''} S_a 2^{p' + p'' - 2} by (4) at level j-1. For the
gcd: a common divisor of D_j and D'' is odd and prime to 3, hence
divides S_a by the identity; S_1 = 1. QED

**The D''-collapse.** At a_j = 1 levels, multiplying by the unit
2^{h_i} D'' (unit since gcd(D_j, D'') = 1 and D_j odd) collapses a
two-defect configuration to

    C''_i = (-1)^{j-1} 3^{q'' + i} 2^{p' + p'' - 2} +
            D''(c_1 2^{h_i+v_1} 3^{b_1} + c_2 2^{h_i+v_2} 3^{b_2}),

with D | rho(w') <=> D | C''_i — the same derivation as Lemma C1 with
(D'', W2S) in place of (D', (4)). Note p' + p'' = p_j at a_j = 1.

## 4. Absolute coordinates and the staircase cover

**Lemma AC (candidate proof awaiting adversarial audit; the
equivalence is machine-verified against directly rebuilt perturbed
words — exhaustively at j = 5, 6, on deterministic samples at
j = 7, 8, zero failures; at j = 3, 4, 5 the theorem stands on the
direct definition-first scans and consumes no collapse).** Index the
seams by s in {1..q}, where seam s moves height between e_{s-1} and
e_s (seam q is the wrap seam). Put V(s, d) = E_s - [d = -1] (with
E_q := p) and Btilde(s) = q - s. For a pair (s_1, d_1), (s_2, d_2)
with s_1 < s_2, the monomial system

    k = 0:  (-1)^j * 1        * 2^{P-2}    * 3^{1}
    k = r:  c_r sgn(D') |D'|  * 2^{V_r}    * 3^{Btilde_r}

(D'-collapse; the D''-collapse analogously with
(sigma_0, N_0, alpha_0, beta_0) = ((-1)^{j-1}, S_{a_j}, p'+p''-2,
q''+1)) satisfies D | rho(w') <=> D | (the 3-term sum), and every
rotation-cut normalization certificate reduces under Lemma N to one of
the three **staircase shifts** t = (t_1, t_2) in {(0,0), (1,0), (1,1)}
of this system: the cut enters the collapsed integer only through a
global unit 2^x 3^y and the wrap indicator, which the shift absorbs.
The three shifts are named **T2** (0,0), **X2** (1,0), **H2** (1,1).

Facts used below: V(s_1, d_1) <= V(s_2, d_2) for s_1 < s_2, with
equality (the **diagonal**) iff (d_1, d_2) = (+1, -1) and
E_{s_2} = E_{s_1} + 1, which forces s_2 = s_1 + 1 and e_{s_1} = 1; and
(V) extends to the wrap seam since |p - q alpha| <= 1/12.

## 5. The witness lemmas (nonvanishing)

Let C' = SUM_k sigma_k N_k 2^{e_k} 3^{f_k} be any normalized system
with min e = min f = 0 and all N_k odd and prime to 3 (true here:
N in {1, |D'|, |D''|, S_a}; S_a is odd — exactly its t = 0 summand is
odd — and S_a == 2^{(a-1) p'} mod 3).

- **W2.** If the number of k with e_k = 0 is odd (one or three), C' is
  odd, hence nonzero. (*Proof.* The odd summands are exactly those
  with e_k = 0.)
- **W3.** If exactly one k has f_k = 0, then C' == sigma_k N_k 2^{e_k}
  (mod 3) is nonzero mod 3, hence nonzero. (*Proof.* Summands with
  f_k > 0 vanish mod 3.)
- **W4.** If the e-zero set is exactly the defect pair {1, 2}, the
  configuration is the diagonal (c_1 = +1, c_2 = -1, N_1 = N_2 = |U|,
  f_1 = f_2 + 1), and e_0 >= 2, then C' == +-2|U| 3^{f_2} == 2
  (mod 4), hence nonzero. (*Proof.* The defect pair sums to
  +-|U| 3^{f_2}(3 - 1) = +-2|U| 3^{f_2} == 2 mod 4 for either sign,
  |U| odd; the Wronskian monomial is divisible by 4.)

**Per-case witness assignment** (each a short check from the explicit
e/f vectors of Lemma SZ's cases): X2 and H2 have exactly one 3-minimal
monomial — W3 unconditionally. T2 carries W2 off the diagonal (unique
e-zero at k = 1, since e_0 = P-2-V_1 >= p'-2 >= 6 and
e_2 = V_2 - V_1 >= 1) and W4 on the diagonal whenever the Wronskian
monomial's 2-exponent is at least 2; in the only terminal D'' rows
where that exponent is 0 or 1, the later defect is instead the unique
3-minimum, so W3 applies. The top pair (s_1, s_2) = (q-1, q)
normalizes with f = (q''+1, 1, 0), which has exactly one zero at every
level in scope (q'' >= 1), so W3 applies unconditionally, for all four
sign pairs including the wrap (section 6's table (T)). The machine
layer applies exactly W2/W3/W4 as stated and reports zero size-fired
cases lacking their assigned witness at j = 5, 6, 7, 8 (exhaustive).
In particular the top-seam diagonal (s_1, s_2, d_1, d_2) =
(q-2, q-1, +1, -1) carries W4's uniform one-line witness.

## 6. The size lemma (per-case firing conditions)

**Certificate predicate** (exact; what the machine checks): a case
fires when all three normalized monomials satisfy
4 N_k 2^{e_k} 3^{f_k} <= |D| — then |C'| <= 3|D|/4 < |D|, and with the
case's witness, 0 < |C'| < |D|: by Lemma N and the collapse, D does
not divide rho(w').

**Exact constants.** Write Q = log3 q_{j+1}, g = s_2 - s_1,
ell = log3 2, theta_i = p_i - q_i alpha, and

    C = log3 49,    C_alpha = log3 16,    L = log3 (40/3).

Four exact comparisons carry every first-monomial bound below (the
integer witness follows each; every one is re-run in the evidence):

    (K1)  L + 1 + (4/15) ell  < C              (40^15 2^4 < 49^15)
    (K2)  L + 1 + (11/60) ell < 3.474 < C      (40^1500 2^275 < 3^5211;
                                                3^1737 < 49^500)
    (K3)  L + (11/60) ell     < 2.474 < C_alpha    (3^1237 < 16^500)
    (K4)  L + 1               < C              (40 < 49)

For j >= 6 (so q' >= 41), the single negative quantity

    (R)   log3 (4/(5q')) + (197/60) ell < 0    (4^60 2^197 < 205^60)

dominates every remaining coefficient/difference excess below, and the
same holds with q in place of q'. (197/60 = 16/5 + 1/12 exactly, and
it is attained — X2's and X2''-s middle monomials — so (R) is the true
worst case, not padding; it is also the one place a sharpening of (V)
would buy anything.) From the lower half of (S), a normalized monomial
X satisfies 4X < |D| whenever

    (B)   log3 X <= q - Q - L.

**Lemma SZ (repaired; candidate proof awaiting adversarial audit —
the integer predicates below are the theorem statement, nothing is
rounded, and the derivation follows; machine-validated: the case tree
is implemented verbatim in exact integer arithmetic, and at every
level passing the integer-form conditions of section 7 the tree
covers every configuration and its predicted case fires with its
witness — exhaustive at j = 6, 7, 8, zero misses, zero
mispredictions).** The scope below is j >= 6 — what the uniform
derivation proves and all that Theorem A2 consumes (its Cond2/Cond2''
cover starts at j = 6; j = 3, 4, 5 close by the finite scans, and the
j = 5 case-tree clauses were separately proved by the second-cycle
verifier's own exhaustive enumeration — the original "j >= 4" header
overstated the derivation's scope and was found refuted-as-stated,
narrow, by the second-cycle verifier's verdict; see the roadmap). For
j >= 6:

D'-collapse (used when a_j >= 2):

- **T2** (t = (0,0)) fires if 3^{s_1 - q'} >= 49 q_{j+1}.
- **X2** (t = (1,0)) fires if 3^{g - q'} >= 49 q_{j+1}.
- **H2a** (t = (1,1)) fires if V_1 <= p'-2 and
  3^{q - q' - g} >= 49 q_{j+1}.
- **H2b** (t = (1,1)) fires if V_1 >= p'-1 and
  3^{q - s_2} >= 49 q_{j+1}.

D''-collapse (a_j = 1; alpha_0 = p-2, beta_0 = q''+1, N_0 = 1):

- **H2''** fires if 3^{q' - s_2} >= 49 q_{j+1} (no condition on s_1).
- **T2''-beta** fires if s_2 >= q' and 3^{q' - g} >= 49 q_{j+1}.
- **X2''** fires if 3^{g - q''} >= 49 q_{j+1}.
- **T2''-alpha** fires if s_2 <= q'-1 and 3^{s_1} >= 16 q_{j+1}.

(3^x >= 49 q_{j+1} <=> x >= Q + C, and 3^x >= 16 q_{j+1} <=>
x >= Q + C_alpha; a negative exponent never fires. These predicates
have no floating-point or boundary convention.)

*Derivation.* The collapse and Lemma N give three positive monomial
magnitudes in each frame. Each list gives safe upper bounds (wrap
seams are included by the displayed factor 3) and the frame's common
logarithmic base; every row follows by substituting (S)/(V) and
p_i = q_i alpha + theta_i, and the "excess" is the bound's overshoot
of the common base, in log3.

D'-collapse:

    T2  (t=(0,0)): 3 2^{p+p'-2-V_1}, |D'| 3^{q-s_1},
                   |D'| 2^{V_2-V_1} 3^{q-s_2};    base q + q' - s_1.
    X2  (t=(1,0)): 2^{p+p'-2-V_2} 3^{s_1+1}, |D'| 2^{p+V_1-V_2},
                   |D'| 3^{q-g};                  base q + q' - g.
    H2a (t=(1,1)): 2^{p'-2-V_1} 3^{s_2+1}, |D'| 3^g,
                   |D'| 2^{V_2-V_1};              base q' + g.
    H2b (t=(1,1)): 3^{s_2+1}, |D'| 2^{V_1-p'+2} 3^g,
                   |D'| 2^{V_2-p'+2};             base s_2.

For the first monomial in T2/X2 the excess over the common base is at
most 1 + (theta_j + theta_{j-1} + 0.1) ell <= 1 + (4/15) ell. For H2a
it is at most 1 + (theta' + 0.1) ell <= 1 + (11/60) ell — exactly the
audited dossier's failing site, now closed by (K2). For H2b's first
monomial the excess is 1, closed by (K4). Every remaining
coefficient/difference excess is bounded above by the negative
quantity (R) (each uses only V_2 - V_1 <= g alpha + 3.2 from (V), at
most one theta, and (S)'s upper half for |D'|). The corresponding
predicate makes the common base at most q - Q - C; (K), (R), and (B)
therefore put all three monomials below |D|/4.

D''-collapse:

    H2''       : 3^{q''+s_2+1}, |D''| 2^{V_1+2} 3^g,
                 |D''| 2^{V_2+2};                 base q'' + s_2.
    T2''-alpha : 2^{p-2-V_1}, |D''| 3^{q'-1-s_1},
                 |D''| 2^{V_2-V_1} 3^{q'-1-s_2};  base q - s_1.
    T2''-beta  : 2^{p-2-V_1} 3^{s_2-q'+1}, |D''| 3^g,
                 |D''| 2^{V_2-V_1};               base q'' + g.
    X2''       : 2^{p-2-V_2} 3^{q''+s_1+1}, |D''| 2^{p+V_1-V_2},
                 |D''| 3^{q-g};                   base q + q'' - g.

The first-monomial excess is 1 for H2'', at most
(theta + 0.1) ell <= (11/60) ell for T2''-alpha (closed by (K3),
against C_alpha), and at most 1 + (11/60) ell for T2''-beta and X2''
(closed by (K2)). The remaining excesses are again dominated by (R).
The four predicates therefore imply (B), using C_alpha only in the
alpha row and C in the other rows.

**The terminal X2'' variant.** For X2'' at a terminal second seam,
V_2 can exceed p-2, so the displayed 2^{p-2-V_2} is not the actual
normalization. This is a separate, easier high-lambda row, not a
negative exponent: its actual magnitudes are

    (Xtop)  3^{q''+s_1+1},  |D''| 2^{V_1+2},  |D''| 2^{V_2-p+2} 3^{q-g},

where s_2 in {q-1, q} and V_2 - p + 2 <= 2. Their common base is
still q + q'' - g; the first excess is at most 1, and the other two
are negative by (R). Thus the same X2'' predicate closes every
terminal variant.

**The top-pair lambda family.** At a_j = 1, a deviation from the
displayed minima can occur only for the T2 frame when
(s_1, s_2) = (q-1, q). (The X2 terminal variants were handled in
(Xtop).) The standard recursion gives terminal letter pair (2, 1) for
even j and (1, 2) for odd j, so E_{q-2} = p - 3; only V(q-1, d) can
reach the T2 Wronskian exponent p - 2. Direct T2 normalization of the
top pair has

    f = (q''+1, 1, 0),    e_0 <= 1,  e_1 <= 1,  e_2 <= 3,

so the three fourfold size bounds are at most

    (T)   24 3^{q''},    24 |D''|,    32 |D''|.

Cond2'' implies q' - q'' >= 3Q + 12, hence
3^{q'} >= 3^{q''+12} q_{j+1}^3; (S) now puts every number in (T)
strictly below |D|. And f = (q''+1, 1, 0) has exactly one zero at
every level in scope (q'' >= 1), so W3 proves nonzero — all four sign
pairs, including the wrap.

**The binding margin (a fact about the whole chain, recorded so the
audit checks the right number).** The tightest line above is (K1) —
the two-theta T2/X2 first monomial, margin C - (L + 1 + (4/15) ell) =
0.0165 in log3, integer form 49^15/(40^15 2^4) = 1.311962... — not
the audited H2a line (K2), whose margin is 0.069. Any margin ledger
for this dossier must display (K1) as the binding row.

(*Correction record.* The audited predecessor of this section asserted
the margins 3.53/3.47/3.36/2.47 with no derivation; its commissioned
audit refuted the uniform implication exactly — from the declared
imports the H2a requirement is
c >= 1 + log3 (40/3) + (11/60) log3 2 = 3.473433..., witnessed by
40^300 2^55 > 3^1041 against the asserted 3.47, and the machine's
alpha threshold 15 q_{j+1} sat below the required 2.474
(log3 15 = 2.46497...). The repaired lemma above states the exact
integer predicates as the theorem, derives every bound from
(S)/(V)/theta, and keeps the audit's witness family as a regression
fixture in the repairing iteration's probe.*)

## 7. The cover lemma and the master conditions

**Lemma CV (candidate proof awaiting adversarial audit).** Define

    Cond2(j)   (a_j >= 2):  q_j - 2 q_{j-1}   >= 3 log3 q_{j+1} + 11,
    Cond2''(j) (a_j  = 1):  q_{j-1} - q_{j-2} >= 3 log3 q_{j+1} + 12.

If j >= 4 and the applicable condition holds, every two-defect
configuration (s_1 < s_2 in {1..q}, d_1, d_2 in {+-1}) — letter-valid
or not — is covered by at least one case of Lemma SZ.

*Proof.* Exact interlocks; every threshold is Lemma SZ's own
(x >= Q + C or x >= Q + C_alpha), and each chain ends in a strict
integer comparison against a >= predicate.

a_j >= 2: if 3^{s_1-q'} >= 49 q_{j+1} take T2; else if
3^{g-q'} >= 49 q_{j+1} take X2; else s_1 < q' + Q + C and
g < q' + Q + C, hence s_2 < 2q' + 2Q + 2C. If V_1 <= p'-2, H2a needs
q - q' - g >= Q + C, which follows from g < q' + Q + C once
q - 2q' >= 2Q + 2C — and Cond2's 11 > 2C is exact:
49^2 = 2401 < 3^11 = 177147. If V_1 >= p'-1, H2b needs
q - s_2 >= Q + C, which follows from s_2 < 2q' + 2Q + 2C once
q - 2q' >= 3Q + 3C — and 11 > 3C is exactly

    49^3 = 117649 < 3^11 = 177147,

the tight interlock of the whole cover.

a_j = 1: if 3^{q'-s_2} >= 49 q_{j+1} take H2''; else
s_2 > q' - Q - C. If s_2 >= q': T2''-beta unless g > q' - Q - C, in
which case X2'' (g >= q'' + Q + C) follows once
q' - q'' >= 2Q + 2C (Cond2'' has 12 > 2C). If s_2 <= q' - 1:
T2''-alpha unless s_1 < Q + C_alpha, in which case
g = s_2 - s_1 > q' - 2Q - C - C_alpha, and X2'' follows once
q' - q'' >= 3Q + 2C + C_alpha — and 12 > 2C + C_alpha is exactly

    49^2 * 16 = 38416 < 3^12 = 531441.

Cond2'' covers both interlocks. QED

**Level coverage (exact integer checks, re-run in the evidence).**
Cond2/Cond2'' hold at every 6 <= j <= 13 by direct exact check (the
CF of log2 3 begins [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55],
extracted by exact power comparison; q_13 = 190537,
q_14 = 10590737), and FAIL at j = 3, 4, 5. At j = 14, 15, 16 the
conditions hold by branch analysis over the unknown partial
quotients, consuming only q_13, q_14 exact, the certified rational
bound log3 q_14 <= 14.724 (one integer power comparison), and L328
iterated once, twice, and three times respectively: at j = 14 (where
a_14 = 55) the left side is q_14 - 2 q_13 = 10209663 against
3(13.3 * 14.724 + 5.37) + 11 <= 615; at j = 15 and 16 the left side
is >= q_13 = 190537 on every branch (a_j >= 2 gives
LHS >= q_{j-2} >= q_13; a_j = 1 gives LHS = q_{j-1} - q_{j-2}, which
is q_14 - q_13 = 10400200 at j = 15 and >= q_{j-3} = q_13 at j = 16)
against 3(176.89 * 14.724 + 76.791) + 12 <= 8057 and
3(2352.64 * 14.724 + 1026.74) + 12 <= 107015.

**The EIM tail (conditional on L328 at its stated strength).** For
a_j >= 2, q_j - 2q_{j-1} = (a_j - 2) q_{j-1} + q_{j-2} >= q_{j-2}
>= q_{j-3}; for a_j = 1,
q_{j-1} - q_{j-2} = (a_{j-1} - 1) q_{j-2} + q_{j-3} >= q_{j-3}. So
both conditions are implied by

    q_{j-3} >= 3 log3 q_{j+1} + 12.

Applying L328's measure FOUR times (j+1 -> j -> j-1 -> j-2 -> j-3):

    log3 q_{j+1} <= 13.3^4 log3 q_{j-3} +
                    5.37 (1 + 13.3 + 13.3^2 + 13.3^3),

where 13.3^4 = 31290.0721 and
5.37 (1 + 13.3 + 13.3^2 + 13.3^3) = 13660.35099, both displays exact;
the safe integer ceilings 3 * 31290.0721 = 93870.2163 < 93871 and
3 * 13660.35099 + 12 = 40993.05297 < 40994 reduce both conditions to

    x >= 93871 log3 x + 40994    at x = q_{j-3}.

This holds for EVERY x >= q_14 = 10590737 by a discrete argument free
of calculus: write x = q_14 3^t s with t >= 0 and s in [1, 3); then
log3 x <= log3 q_14 + t + 1 <= 15.724 + t and
x >= q_14 3^t >= q_14 (1 + 2t), so it suffices that
q_14 (1 + 2t) >= 93871 (15.724 + t) + 40994 for all t >= 0 — the
base t = 0 reads 10590737 >= 1517022 and each unit of t adds
2 q_14 = 21181474 on the left against 93871 on the right. Since
q_{j-3} >= q_14 at j >= 17, **Cond2/Cond2'' hold for all j >= 17**;
with the exact checks above they hold for ALL j >= 6.

(*Correction record.* An earlier draft of this dossier displayed the
tail with three measure applications and the constant 2352.64,
reaching q_{j-2} rather than q_{j-3}; the corrected four-application
chain above raises the closure threshold past q_12, which is why the
exact integer checks extend through j = 16 and the tail starts at
j = 17. A later draft displayed the four-application coefficients
rounded down (31290.07, 13660.35); the displays above are exact. The
j = 15 constant 5.37 (1 + 13.3) = 76.791 was likewise displayed as
76.79 until 2026-10-07; the filed audit recorded it as not
load-bearing (the exact right side is 8055.95808 <= 8057). The
corrected chain is machine-checked in the evidence.)

## 8. The theorem

**Theorem A2 (candidate proof awaiting adversarial audit, on the
dependency tree of section 0; the j <= 8 base is exhaustive machine
arithmetic).** Let j >= 4 and let w' be any word obtained from a
rotation of the standard necklace s_j by two distinct signed unit
height defects (any seams, any signs, letter-valid or not). Then
D_j does not divide rho(w'). At j = 3 the same holds for every
letter-valid w' (the four formal hits at j = 3 have nonpositive
letters).

*Proof structure.* For j >= 6, Lemma CV covers every configuration
(Cond2/Cond2'' hold: exact integer checks at 6 <= j <= 16, the
corrected EIM tail at j >= 17); each covered case fires its exact
size predicate (Lemma SZ) and its witness (W2/W3/W4), so Lemma N plus
the collapse (Lemma C1 / the D''-collapse) excludes the hit. For
j = 4, 5 (Cond2 fails) the exclusion is the exhaustive exact scan:
zero hits over all 264 + 3280 configurations. j = 3: exhaustive scan,
four formal hits, all letter-invalid. QED

**Corollary (cycles).** No integer periodic orbit of
x -> (3x + c)/2^e, c = +-1, on either sign of integers, has a parity
word in the two-unit-defect shell of any convergent necklace at level
j >= 4 (by the rotation-invariance step and Bohm-Sontacchi, as in
L372's area-1 cycle corollary).

**What is NOT claimed.** Nothing about area >= 3 (Theorem S's sign
wall sits at area 4; area 3 is open). Nothing at non-convergent
cells. Nothing unconditional-in-L328: the tail rides L328 exactly as
L372's area-1 theorem does. The metric area-2 shell's magnitude-2
single-defect component is a separately named open leg — this claim
covers the two-distinct-unit-defect component only. The j = 3
statement is letter-valid-only.
