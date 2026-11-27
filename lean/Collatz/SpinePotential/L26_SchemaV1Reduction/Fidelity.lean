/-
Collatz/SpinePotential/L26_SchemaV1Reduction/Fidelity.lean --
statement-fidelity suite for claim L26 (schema v1 reduction).

Wiki statement (wiki/theory/spine_potential/L26_schema_v1_reduction):
"A schema-v1 certificate consists of: a gauge depth tau >= 0; a table
gamma of positive rationals on the odd residues mod 2^tau (read gamma
as constantly 1 when tau = 0); a rational margin q with 0 < q < 1;
and a finite list of classes (r_c, d_c) -- odd residues r_c mod
2^{d_c} -- with window lengths L_c >= 1, such that: (C1) the classes
partition the odd integers; (C2) each class's first L_c Syracuse
block valuations are class-determined, with total valuation
s_c <= d_c - 1; (C3) d_c >= tau and d_c - s_c >= tau; (C4) the
leading coefficient K_c = q * g_start(c) * 2^{s_c} - 3^{L_c} *
g_end(c) is positive, where g_start(c), g_end(c) are the gamma values
at the window's start and end residues mod 2^tau, with threshold
N_c = max(1, ceil(rho_c * g_end(c) / K_c)); (C5) every odd n with
1 < n < N** := max(max_c N_c, floor(gmax/gmin) + 1) has a Syr-orbit
reaching 1, verified by direct finite computation. If a schema-v1
certificate exists, then for every n >= 1 the C-orbit of n reaches 1."

The restatement pins land each clause on a NAMED statement part; the
existential reading of "If a schema-v1 certificate exists ..." is
exhibited as a definitional consequence of the universal form; the
(B1) iterator's defining property is certified against actual orbits
(the certificate's window data are the member's real block
valuations, with the (B2) affine identity); definition pins run the
iterator and the table domain on concrete values.
-/
import Collatz.SpinePotential.L26_SchemaV1Reduction.Proof
import Mathlib.Tactic.NormNum

namespace Collatz.L26

/-! ### The named parts say exactly the prose clauses -/

-- Certificate data: "a table gamma of positive rationals on the odd
-- residues mod 2^tau (read gamma as constantly 1 when tau = 0)".
private theorem pin_1 (tau : ℕ) (gamma : ℕ → ℚ) : gaugeTable tau gamma ↔
    (∀ r ∈ tableDomain tau, 0 < gamma r) ∧ (tau = 0 → gamma 0 = 1) :=
  Iff.rfl

-- "a rational margin q with 0 < q < 1".
private theorem pin_2 (q : ℚ) : margin q ↔ 0 < q ∧ q < 1 := Iff.rfl

-- "a finite list of classes (r_c, d_c) -- odd residues r_c mod
-- 2^{d_c} -- with window lengths L_c >= 1" (finiteness is the list).
private theorem pin_3 (classes : List (ℕ × ℕ × ℕ)) : classList classes ↔
    ∀ r d L, (r, d, L) ∈ classes → r % 2 = 1 ∧ r < 2 ^ d ∧ 1 ≤ L :=
  Iff.rfl

-- "(C1) the classes partition the odd integers": every odd n lies in
-- exactly one listed class.
private theorem pin_4 (classes : List (ℕ × ℕ × ℕ)) : partitionC1 classes ↔
    ∀ n : ℕ, n % 2 = 1 →
      ∃! c : ℕ × ℕ × ℕ, c ∈ classes ∧ n % 2 ^ c.2.1 = c.1 :=
  Iff.rfl

-- "(C2) each class's first L_c Syracuse block valuations are
-- class-determined, with total valuation s_c <= d_c - 1" (the bound
-- rendered literally, per the statement of record).
private theorem pin_5 (classes : List (ℕ × ℕ × ℕ)) : windowsC2 classes ↔
    ∀ r d L, (r, d, L) ∈ classes → Determined r d L ∧ winS r d L ≤ d - 1 :=
  Iff.rfl

-- "(C3) d_c >= tau and d_c - s_c >= tau".
private theorem pin_6 (tau : ℕ) (classes : List (ℕ × ℕ × ℕ)) :
    gaugeLegibleC3 tau classes ↔
      ∀ r d L, (r, d, L) ∈ classes → tau ≤ d ∧ tau ≤ d - winS r d L :=
  Iff.rfl

-- "(C4) the leading coefficient K_c ... is positive"; K_c and the
-- threshold N_c are the definitional companions.
private theorem pin_7 (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (classes : List (ℕ × ℕ × ℕ)) :
    decreaseC4 tau gamma q classes ↔
      ∀ r d L, (r, d, L) ∈ classes → 0 < Kcoef tau gamma q r d L :=
  Iff.rfl

private theorem pin_8 (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (r d L : ℕ) :
    Kcoef tau gamma q r d L =
      q * gStart tau gamma r * 2 ^ winS r d L -
        3 ^ L * gEnd tau gamma r d L :=
  rfl

private theorem pin_9 (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (r d L : ℕ) :
    Nthr tau gamma q r d L =
      max 1 (⌈(rho r d L : ℚ) * gEnd tau gamma r d L /
        Kcoef tau gamma q r d L⌉).toNat :=
  rfl

-- "(C5) every odd n with 1 < n < N** := max(max_c N_c,
-- floor(gmax/gmin) + 1) has a Syr-orbit reaching 1" -- with the raw
-- orbit reading of Core's `ReachesOne`.
private theorem pin_10 (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (classes : List (ℕ × ℕ × ℕ)) :
    baseCasesC5 tau gamma q classes ↔
      ∀ n : ℕ, n % 2 = 1 → 1 < n → n < NstarBound tau gamma q classes →
        ∃ k : ℕ, syracuse^[k] n = 1 :=
  Iff.rfl

private theorem pin_11 (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (classes : List (ℕ × ℕ × ℕ)) :
    NstarBound tau gamma q classes =
      max ((classes.map fun c => Nthr tau gamma q c.1 c.2.1 c.2.2).foldr
          max 0)
        ((⌊gmax tau gamma / gmin tau gamma⌋).toNat + 1) :=
  rfl

-- The conclusion is Core's `CollatzConjectureC`, verbatim: "for every
-- n >= 1 the C-orbit of n reaches 1".
private theorem pin_12 : CollatzConjectureC ↔ ∀ n : ℕ, 1 ≤ n → ReachesOne collatzC n :=
  Iff.rfl

-- The whole statement, on the named parts (the universal rendering).
private theorem pin_13 : statement ↔
    ∀ (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (classes : List (ℕ × ℕ × ℕ)),
      gaugeTable tau gamma → margin q → classList classes →
      partitionC1 classes → windowsC2 classes →
      gaugeLegibleC3 tau classes → decreaseC4 tau gamma q classes →
      baseCasesC5 tau gamma q classes →
      CollatzConjectureC :=
  Iff.rfl

/-! ### "If a schema-v1 certificate exists, then ..." -- the
existential reading is a definitional consequence of the universal
form -/

theorem claim_of_certificate :
    (∃ (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (classes : List (ℕ × ℕ × ℕ)),
      gaugeTable tau gamma ∧ margin q ∧ classList classes ∧
        partitionC1 classes ∧ windowsC2 classes ∧
        gaugeLegibleC3 tau classes ∧ decreaseC4 tau gamma q classes ∧
        baseCasesC5 tau gamma q classes) →
    CollatzConjectureC := by
  rintro ⟨tau, gamma, q, classes, h1, h2, h3, h4, h5, h6, h7, h8⟩
  exact claim tau gamma q classes h1 h2 h3 h4 h5 h6 h7 h8

/-! ### The (B1) iterator's defining property, certified against
actual orbits

Rendering note of the statement file: "the fidelity file certifies
the defining property: on every class member the iterator's
valuations are the member's actual first-`L` Syracuse block
valuations, with the (B2) affine window identity." -/

-- The iterator's valuation track is the actual orbit's: on any member
-- of class (r, d) with L determined blocks, block i's real valuation
-- v2(3·Syr^i(n)+1) is the iterator's winV.
private theorem pin_14 {r d L n : ℕ} (hd : n % 2 ^ d = r) (hn : Odd n)
    (hdet : Determined r d L) (i : ℕ) (hi : i < L) :
    padicValNat 2 (3 * syracuse^[i] n + 1) = winV r d i :=
  window_valuation hd hn hdet i hi

-- The iterator's residue track is the actual orbit's: after i ≤ L
-- blocks the orbit sits in the iterator's class.
private theorem pin_15 {r d L n : ℕ} (hd : n % 2 ^ d = r) (hn : Odd n)
    (hdet : Determined r d L) (i : ℕ) (hi : i ≤ L) :
    (syracuse^[i] n) % 2 ^ winD r d i = winR r d i :=
  window_bridge hd hn hdet i hi

-- The (B2) affine window identity, exact over ℕ:
-- 2^{s_L}·Syr^L(n) = 3^L·n + rho_c.
private theorem pin_16 {r d L n : ℕ} (hd : n % 2 ^ d = r) (hn : Odd n)
    (hdet : Determined r d L) :
    2 ^ winS r d L * syracuse^[L] n = 3 ^ L * n + rho r d L :=
  b2_affine hd hn L hdet

-- Each determined block consumes exactly its valuation's depth.
private theorem pin_17 (r d i : ℕ) : winD r d (i + 1) = winD r d i - winV r d i :=
  winD_succ r d i

private theorem pin_18 (r d : ℕ) (i : ℕ) : winD r d i = d - winS r d i :=
  winD_eq r d i

/-! ### The gauge table's reading conventions -/

-- "read gamma as constantly 1 when tau = 0": at tau = 0 every read is
-- gamma 0 (n mod 1 = 0), and the table constraint pins that value to 1.
private theorem pin_19 (gamma : ℕ → ℚ) (n : ℕ) : gamma (n % 2 ^ 0) = gamma 0 := by
  rw [pow_zero, Nat.mod_one]

private theorem pin_20 (gamma : ℕ → ℚ) (hg : gaugeTable 0 gamma) : gamma 0 = 1 :=
  hg.2 rfl

-- The table domain: {0} at tau = 0 (the whole ring mod 1), the odd
-- residues at tau >= 1.
#guard tableDomain 0 = {0}
#guard tableDomain 2 = {1, 3}
#guard tableDomain 3 = {1, 3, 5, 7}

-- Odd numbers read the table inside its domain (the "odd residues mod
-- 2^tau" of the prose are exactly the residues odd integers occupy).
private theorem pin_21 {tau n : ℕ} (hn : n % 2 = 1) : n % 2 ^ tau ∈ tableDomain tau :=
  mem_tableDomain_mod hn

-- Oddness of a natural is rendered per Core's per-parity idiom;
-- mathlib's `Odd` is equivalent.
private theorem pin_22 (n : ℕ) : n % 2 = 1 ↔ Odd n := Nat.odd_iff.symm

/-! ### ceil/floor exactness under the shape conditions

Rendering note: "under (C4)'s `K_c > 0` the ceiling argument is
nonnegative, so `toNat` is exact. (C5)'s guard term
`floor(gmax/gmin) + 1` likewise (`gmax/gmin >= 1 > 0`)." -/

private theorem pin_23 {tau : ℕ} {gamma : ℕ → ℚ} {q : ℚ} {r d L : ℕ}
    (hK : 0 < Kcoef tau gamma q r d L) (hend : 0 ≤ gEnd tau gamma r d L) :
    ((⌈(rho r d L : ℚ) * gEnd tau gamma r d L /
        Kcoef tau gamma q r d L⌉).toNat : ℤ) =
      ⌈(rho r d L : ℚ) * gEnd tau gamma r d L / Kcoef tau gamma q r d L⌉ :=
  Int.toNat_of_nonneg (Int.ceil_nonneg (by positivity))

private theorem pin_24 {tau : ℕ} {gamma : ℕ → ℚ} (hg : gaugeTable tau gamma) :
    ((⌊gmax tau gamma / gmin tau gamma⌋).toNat : ℤ) =
      ⌊gmax tau gamma / gmin tau gamma⌋ :=
  Int.toNat_of_nonneg (Int.floor_nonneg.mpr
    (div_nonneg (le_of_lt (gmax_pos hg)) (le_of_lt (gmin_pos hg))))

/-! ### Definition pins: the iterator on concrete classes -/

-- One block on class (3, 2): 3·3+1 = 10 = 2^1·5, so the valuation is
-- 1 and the class steps to (5 mod 2, 2-1) = (1, 1).
#guard classStep (3, 2) = (1, 1)

-- The two-block window of class (7, 4): 3·7+1 = 22 = 2·11,
-- 11 mod 8 = 3, then 3·3+1 = 10 = 2·5, 5 mod 4 = 1 -- valuations
-- [1, 1], landings (3, 3) then (1, 2).
#guard classStep (7, 4) = (3, 3)
#guard winV 7 4 0 = 1 && winV 7 4 1 = 1
#guard winR 7 4 1 = 3 && winD 7 4 1 = 3
#guard winS 7 4 2 = 2
-- rho over that window: 3^1·2^0 + 3^0·2^1 = 5.
#guard rho 7 4 2 = 5
-- The (B2) identity on the member n = 7: Syr^2(7) = 17 and
-- 2^2·17 = 3^2·7 + 5.
#guard 2 ^ 2 * 17 = 3 ^ 2 * 7 + 5

-- The shape conditions are individually inhabitable (the margin, and
-- the trivial gauge at tau = 0).
private theorem pin_25 : margin (1 / 2 : ℚ) := by constructor <;> norm_num

private theorem pin_26 : gaugeTable 0 (fun _ => 1) := ⟨fun _ _ => one_pos, fun _ => rfl⟩

end Collatz.L26
