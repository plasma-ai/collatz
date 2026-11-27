/-
Collatz/SpinePotential/L25_ReachingOneEquivalence/Fidelity.lean --
statement-fidelity suite for claim L25 (map bridges).

Wiki statement (wiki/theory/spine_potential/L25_reaching_one_equivalence):
"for every integer n >= 1 the following are equivalent: (i) the
C-orbit of n contains 1; (ii) the T-orbit of n contains 1; (iii) the
Syr-orbit of odd(n) contains 1. Corollary (certificate transfer): if
(W, Phi, m) satisfies the hypothesis of L24 for
(S, F, t) = (Z_{>=1}, T, 1) or (odd Z_{>=1}, Syr, 1), then every
C-orbit on Z_{>=1} reaches 1."

The restatement pins transcribe the prose with the raw
"∃ k, f^[k] n = 1" orbit reading and land each on a NAMED statement
part (never a positional projection into an anonymous nest);
definition pins run the fusing identities and Syr-orbits on concrete
values; consequence probes push concrete certificates through each
equivalence direction; non-vacuity is witnessed by the orbit of 3 on
all three maps.
-/
import Collatz.SpinePotential.L25_ReachingOneEquivalence.Proof
import Mathlib.Tactic.NormNum

namespace Collatz.L25

/-! ### The step-fusing identities (_proof.md) -/

-- "For even n, T(n) = C(n). For odd n, C(n) = 3n+1 is even, so
-- C(C(n)) = (3n+1)/2 = T(n): an odd T-step is two C-steps."
private theorem pin_1 (n : ℕ) (h : Even n) : collatzT n = collatzC n :=
  collatzT_eq_C_of_even (Nat.even_iff.mp h)

private theorem pin_2 (n : ℕ) (h : Odd n) : collatzT n = collatzC (collatzC n) :=
  collatzT_eq_CC_of_odd (Nat.odd_iff.mp h)

-- "T^i(n) = (3n+1)/2^i for i ≤ v(n)" (odd n, 1 ≤ i).
private theorem pin_3 (n : ℕ) (hodd : n % 2 = 1) (i : ℕ) (h1 : 1 ≤ i)
    (hv : i ≤ padicValNat 2 (3 * n + 1)) :
    collatzT^[i] n = (3 * n + 1) / 2 ^ i :=
  iterate_T_of_odd hodd h1 hv

-- "in particular Syr(n) = T^{v(n)}(n)" and "odd(n) = T^{v2(n)}(n)".
private theorem pin_4 (n : ℕ) (hodd : n % 2 = 1) :
    collatzT^[padicValNat 2 (3 * n + 1)] n = syracuse n :=
  iterate_T_syracuse hodd

private theorem pin_5 (n : ℕ) : collatzT^[padicValNat 2 n] n = oddPart n :=
  iterate_T_oddPart n

-- Definition pins for the fusing identities on concrete values:
-- T(4) = 2 = C(4); T(3) = 5 = C(C(3)) = C(10).
#guard collatzT 4 = 2 && collatzC 4 = 2
#guard collatzT 3 = 5 && collatzC (collatzC 3) = 5
-- v2(3·3+1) = v2(10) = 1 and T^[1](3) = 5 = Syr(3);
-- v2(12) = 2 and T^[2](12) = 3 = odd(12).
#guard padicValNat 2 10 = 1 && collatzT^[1] 3 = 5 && syracuse 3 = 5
#guard padicValNat 2 12 = 2 && collatzT^[2] 12 = 3 && oddPart 12 = 3

/-! ### Odd-part semantics carried by the row ("odd(n)" in (iii)) -/

-- odd(n) of an odd n is n itself; odd(n) of any n ≥ 1 is an odd
-- positive integer (so (iii) quantifies over the intended domain).
private theorem pin_6 (n : ℕ) (h : n % 2 = 1) : oddPart n = n := oddPart_of_odd h

private theorem pin_7 (n : ℕ) (hn : 1 ≤ n) : Odd (oddPart n) ∧ 1 ≤ oddPart n :=
  ⟨oddPart_odd (by omega), oddPart_pos (by omega)⟩

-- Evaluation helpers (padicValNat sits behind a well-founded
-- recursion, so these are proved from the odd-part lemmas rather
-- than by kernel reduction).
private theorem oddPart_two_pow_mul' {v m : ℕ} (hm : m % 2 = 1) :
    oddPart (2 ^ v * m) = m := by
  have hm0 : m ≠ 0 := by omega
  have hval : padicValNat 2 (2 ^ v * m) = v := by
    rw [padicValNat.mul (pow_ne_zero v two_ne_zero) hm0,
      padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd (by omega),
      Nat.add_zero]
  show 2 ^ v * m / 2 ^ padicValNat 2 (2 ^ v * m) = m
  rw [hval, Nat.mul_div_cancel_left _ (by positivity)]

private theorem oddPart_twelve : oddPart 12 = 3 := by
  have h := oddPart_two_pow_mul' (v := 2) (m := 3) (by norm_num)
  norm_num at h
  exact h

private theorem syracuse_three : syracuse 3 = 5 := by
  show oddPart (3 * 3 + 1) = 5
  have h := oddPart_two_pow_mul' (v := 1) (m := 5) (by norm_num)
  norm_num at h ⊢
  exact h

private theorem syracuse_five : syracuse 5 = 1 := by
  show oddPart (3 * 5 + 1) = 1
  have h := oddPart_two_pow_mul' (v := 4) (m := 1) (by norm_num)
  norm_num at h ⊢
  exact h

-- Non-vacuity witness on the Syracuse side: the Syr-orbit of 3 is
-- 3 → 5 → 1.
private theorem syracuse_reaches_one_three : ReachesOne syracuse 3 := by
  refine ⟨2, ?_⟩
  have h2 : syracuse^[2] 3 = syracuse (syracuse 3) := rfl
  rw [h2, syracuse_three, syracuse_five]

/-! ### The TFAE lemma, landed on the NAMED statement parts

Prose: "For every integer n >= 1 the following are equivalent:
(i) the C-orbit of n contains 1; (ii) the T-orbit of n contains 1;
(iii) the Syr-orbit of odd(n) contains 1." Transcribed with the raw
orbit reading (the orbit contains its start; k = 0 allowed), each
equivalence landing on its named part. -/

-- The named parts say exactly the raw prose forms.
private theorem pin_8 : equivalenceCT ↔
    ∀ n : ℕ, 1 ≤ n →
      ((∃ k : ℕ, collatzC^[k] n = 1) ↔ ∃ k : ℕ, collatzT^[k] n = 1) :=
  Iff.rfl

private theorem pin_9 : equivalenceTSyr ↔
    ∀ n : ℕ, 1 ≤ n →
      ((∃ k : ℕ, collatzT^[k] n = 1) ↔
        ∃ k : ℕ, syracuse^[k] (oddPart n) = 1) :=
  Iff.rfl

-- The claim delivers each named part.
private theorem pin_10 : equivalenceCT := claim.1
private theorem pin_11 : equivalenceTSyr := claim.2.1
private theorem pin_12 : transferT := claim.2.2.1
private theorem pin_13 : transferSyr := claim.2.2.2

-- (i) ⇔ (iii), the transitive closure of the chain.
private theorem pin_14 (n : ℕ) (hn : 1 ≤ n) :
    (∃ k : ℕ, collatzC^[k] n = 1) ↔
      ∃ k : ℕ, syracuse^[k] (oddPart n) = 1 :=
  reachesOne_C_iff_syracuse_oddPart hn

-- For odd n, (iii) reads on n itself (odd(n) = n) -- the form the
-- Syracuse literature quantifies over.
private theorem pin_15 (n : ℕ) (hodd : n % 2 = 1) :
    (∃ k : ℕ, collatzC^[k] n = 1) ↔ ∃ k : ℕ, syracuse^[k] n = 1 := by
  have h := reachesOne_C_iff_syracuse_oddPart (n := n) (by omega)
  rwa [oddPart_of_odd hodd] at h

-- The prose's orbit-inclusion sub-claims ("the T-orbit of n is a
-- subset of the C-orbit of n"; "the Syr-orbit of odd(n) is a subset
-- of the T-orbit of n").
private theorem pin_16 (n j : ℕ) : ∃ i : ℕ, collatzC^[i] n = collatzT^[j] n :=
  exists_iterate_C_eq_iterate_T n j

private theorem pin_17 (n : ℕ) (hn : n ≠ 0) (j : ℕ) :
    ∃ i : ℕ, collatzT^[i] n = syracuse^[j] (oddPart n) :=
  exists_iterate_T_eq_iterate_syracuse hn j

/-! ### Consequence probes: concrete certificates cross every bridge -/

-- (ii) ⇒ (i) on n = 6: a T-certificate (6 steps) yields a
-- C-certificate.
private theorem pin_18 : ReachesOne collatzC 6 :=
  (reachesOne_C_iff_T (n := 6) (by norm_num)).mpr ⟨6, by decide⟩

-- (ii) ⇒ (iii) on n = 3: a T-certificate yields a Syr-certificate
-- for odd(3) = 3.
private theorem pin_19 : ReachesOne syracuse 3 := by
  have h := (reachesOne_T_iff_syracuse_oddPart (n := 3) (by norm_num)).mp
    ⟨5, by decide⟩
  rwa [oddPart_of_odd (by norm_num)] at h

-- (iii) ⇒ (ii) on n = 12 (an even start, exercising the odd(n)
-- routing): the Syr-certificate for odd(12) = 3 yields a
-- T-certificate for 12.
private theorem pin_20 : ReachesOne collatzT 12 :=
  (reachesOne_T_iff_syracuse_oddPart (n := 12) (by norm_num)).mpr
    (by rw [oddPart_twelve]; exact syracuse_reaches_one_three)

-- (iii) ⇒ (i) on n = 12, through the composite bridge.
private theorem pin_21 : ReachesOne collatzC 12 :=
  (reachesOne_C_iff_syracuse_oddPart (n := 12) (by norm_num)).mpr
    (by rw [oddPart_twelve]; exact syracuse_reaches_one_three)

/-! ### The certificate transfer (the corollary)

Prose corollary: "if (W, Phi, m) satisfies the hypothesis of L24 for
(S, F, t) = (Z_{>=1}, T, 1) or (odd Z_{>=1}, Syr, 1), then every
C-orbit on Z_{>=1} reaches 1." The named parts `transferT` /
`transferSyr` quantify over exactly that certificate data; the pins
fix the instantiation content and exhibit the weaker conjecture-form
transfers as consequences. MEANING TRAP: the conjecture forms on both
sides are open shells; these implications prove no component. -/

-- The instantiation data is the real thing: `posT`/`oddSyr` iterate
-- as `T`/`Syr` on the underlying naturals, and the targets are 1.
private theorem pin_22 (k : ℕ) (p : Pos) : (posT^[k] p).1 = collatzT^[k] p.1 :=
  posT_iterate k p
private theorem pin_23 (k : ℕ) (q : OddPos) : (oddSyr^[k] q).1 = syracuse^[k] q.1 :=
  oddSyr_iterate k q
#guard posOne.1 = 1
#guard oddPosOne.1 = 1

-- Conjecture-form transfers (consequences of the schema transfers,
-- and exactly the old "certificates for T/Syr transfer" crossing).
private theorem pin_24 : CollatzConjectureT → CollatzConjectureC :=
  collatzConjectureT_implies_C

private theorem pin_25 : CollatzConjectureSyr → CollatzConjectureC :=
  collatzConjectureSyr_implies_C

-- Shell-content pins: the transfer implications say no more and no
-- less than "every-T-orbit-reaches-1 implies every-C-orbit-reaches-1"
-- (and the Syr twin over odd starts).
private theorem pin_26 : (CollatzConjectureT → CollatzConjectureC) ↔
    ((∀ n : ℕ, 1 ≤ n → ReachesOne collatzT n) →
      ∀ n : ℕ, 1 ≤ n → ReachesOne collatzC n) :=
  Iff.rfl

private theorem pin_27 : (CollatzConjectureSyr → CollatzConjectureC) ↔
    ((∀ n : ℕ, Odd n → ReachesOne syracuse n) →
      ∀ n : ℕ, 1 ≤ n → ReachesOne collatzC n) :=
  Iff.rfl

end Collatz.L25
