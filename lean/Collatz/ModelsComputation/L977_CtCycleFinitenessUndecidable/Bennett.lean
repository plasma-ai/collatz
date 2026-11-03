import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.RegisterMachines

/-!
# Bennett's simulation with a budget

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. For a register machine `U` and an input `n`, `bennett U n`
is a well-formed flowchart that runs `U` reversibly in rounds of growing
length. Its counters are `U`'s registers `0, …, k - 1`, the history `h`, the
steps taken `t`, a scratch counter `w` and the budget `r`.

* `INIT` (`Lbl.iT 0`) has no predecessor; it checks that every counter is
  zero, writes `n + 1` into register `0` and enters the forward hub of `U`'s
  start state with budget zero.
* The forward hub of a state `q` of `U` (`Lbl.fw q 0`) turns back when the
  budget is zero; otherwise it spends one unit of budget, counts the step,
  runs `U`'s instruction, and pushes the edge taken onto `h` in base
  `K = 2S + 2` while merging into the forward hub of the target (`Lbl.pE` …
  `Lbl.pZ'`, the mirror of a division by `K`).
* The backward hub of `q` (`Lbl.bk q`) pops an edge from `h` (`Lbl.oX` …
  `Lbl.oY`), undoes it, returns the step and the unit of budget, and moves to
  the backward hub of the edge's source.
* At the backward hub of the start state a check that the counters are clean
  (register `0` holding `n + 1`, the others zero apart from the budget) is
  followed by one more unit of budget and a new round.
* `SUCCESS` (`Lbl.fw S 0`, `S` the length of `U`) is the forward hub of `U`'s
  halt state and has no forward step.

The states are labels (`Lbl`) numbered injectively below `nfix U`, followed
by the chains that write and check `n + 1`, the only part that depends on `n`
(states `nfix U + 6 i + lane`).
-/

namespace Collatz.CtCycleFiniteness

/-- The labels of the fixed states of `bennett`. -/
inductive Lbl
  /-- Forward hub of `q` (`i = 0`) and its steps (`i = 1, …, 4`). -/
  | fw (q i : ℕ)
  /-- Backward hub of `q`. -/
  | bk (q : ℕ)
  /-- Undo the edge out of `q`: decrement branch, or the positive branch of a
  decrement instruction. -/
  | uA (q : ℕ)
  /-- Undo the zero branch of a decrement instruction at `q`. -/
  | uB (q : ℕ)
  /-- Dead end of `uB`. -/
  | uBX (q : ℕ)
  /-- Return the step after undoing an edge out of `q`. -/
  | uJ (q : ℕ)
  /-- Return the unit of budget after undoing an edge out of `q`. -/
  | uR (q : ℕ)
  /-- Push into `q`: entry for the edge coded `j`. -/
  | pE (q j : ℕ)
  /-- Push into `q`: dead end of `pE`. -/
  | pX (q j : ℕ)
  /-- Push into `q`: loop moving `h` into `w`, head. -/
  | pG (q j : ℕ)
  /-- Push into `q`: loop moving `h` into `w`, decrement. -/
  | pG1 (q j : ℕ)
  /-- Push into `q`: loop moving `h` into `w`, increment. -/
  | pG2 (q j : ℕ)
  /-- Push into `q`: reversed division, position `c`. -/
  | pV (q c : ℕ)
  /-- Push into `q`: reversed division, decrement of `w`. -/
  | pZ (q : ℕ)
  /-- Push into `q`: reversed division, increment of `h`. -/
  | pZ' (q : ℕ)
  /-- Pop at `q`: dead end of the backward hub. -/
  | oX (q : ℕ)
  /-- Pop at `q`: division of `h` by `K`, position `c`. -/
  | oQ (q c : ℕ)
  /-- Pop at `q`: division, decrement of `h`. -/
  | oQ1 (q c : ℕ)
  /-- Pop at `q`: division, increment of `w`. -/
  | oQ2 (q : ℕ)
  /-- Pop at `q`: loop moving `w` back into `h` with remainder `c`, head. -/
  | oO (q c : ℕ)
  /-- Pop at `q`: moving back, decrement. -/
  | oO1 (q c : ℕ)
  /-- Pop at `q`: moving back, increment. -/
  | oO2 (q c : ℕ)
  /-- Pop at `q`: dead end for a remainder coding no edge into `q`. -/
  | oY (q c : ℕ)
  /-- `INIT` checks: counter `i` is zero. -/
  | iT (i : ℕ)
  /-- Dead end of `iT i`. -/
  | iX (i : ℕ)
  /-- End of `INIT`: the budget is zero. -/
  | iE
  /-- Dead end of `iE`. -/
  | iEX
  /-- Restart checks: counter `i` is zero. -/
  | rT (i : ℕ)
  /-- Dead end of `rT i`. -/
  | rX (i : ℕ)
  /-- Restart: one more unit of budget. -/
  | rE

namespace Lbl

/-- The tag and two parameters of a label. -/
def toTriple : Lbl → ℕ × ℕ × ℕ
  | fw q i => (0, q, i)
  | bk q => (1, q, 0)
  | uA q => (2, q, 0)
  | uB q => (3, q, 0)
  | uBX q => (4, q, 0)
  | uJ q => (5, q, 0)
  | uR q => (6, q, 0)
  | pE q j => (7, q, j)
  | pX q j => (8, q, j)
  | pG q j => (9, q, j)
  | pG1 q j => (10, q, j)
  | pG2 q j => (11, q, j)
  | pV q c => (12, q, c)
  | pZ q => (13, q, 0)
  | pZ' q => (14, q, 0)
  | oX q => (16, q, 0)
  | oQ q c => (17, q, c)
  | oQ1 q c => (18, q, c)
  | oQ2 q => (19, q, 0)
  | oO q c => (20, q, c)
  | oO1 q c => (21, q, c)
  | oO2 q c => (22, q, c)
  | oY q c => (23, q, c)
  | iT i => (24, i, 0)
  | iX i => (25, i, 0)
  | iE => (26, 0, 0)
  | iEX => (27, 0, 0)
  | rT i => (28, i, 0)
  | rX i => (29, i, 0)
  | rE => (30, 0, 0)

/-- The label of a tag and two parameters. -/
def ofTriple : ℕ × ℕ × ℕ → Option Lbl
  | (0, q, i) => some (fw q i)
  | (1, q, 0) => some (bk q)
  | (2, q, 0) => some (uA q)
  | (3, q, 0) => some (uB q)
  | (4, q, 0) => some (uBX q)
  | (5, q, 0) => some (uJ q)
  | (6, q, 0) => some (uR q)
  | (7, q, j) => some (pE q j)
  | (8, q, j) => some (pX q j)
  | (9, q, j) => some (pG q j)
  | (10, q, j) => some (pG1 q j)
  | (11, q, j) => some (pG2 q j)
  | (12, q, c) => some (pV q c)
  | (13, q, 0) => some (pZ q)
  | (14, q, 0) => some (pZ' q)
  | (16, q, 0) => some (oX q)
  | (17, q, c) => some (oQ q c)
  | (18, q, c) => some (oQ1 q c)
  | (19, q, 0) => some (oQ2 q)
  | (20, q, c) => some (oO q c)
  | (21, q, c) => some (oO1 q c)
  | (22, q, c) => some (oO2 q c)
  | (23, q, c) => some (oY q c)
  | (24, i, 0) => some (iT i)
  | (25, i, 0) => some (iX i)
  | (26, 0, 0) => some iE
  | (27, 0, 0) => some iEX
  | (28, i, 0) => some (rT i)
  | (29, i, 0) => some (rX i)
  | (30, 0, 0) => some rE
  | _ => none

lemma ofTriple_toTriple (l : Lbl) : ofTriple l.toTriple = some l := by
  cases l <;> rfl

/-- The number of a label. -/
def ix (l : Lbl) : ℕ := Nat.pair l.toTriple.1 (Nat.pair l.toTriple.2.1 l.toTriple.2.2)

/-- The label of a number, if any. -/
def decode (q : ℕ) : Option Lbl :=
  ofTriple (q.unpair.1, q.unpair.2.unpair.1, q.unpair.2.unpair.2)

@[simp] lemma decode_ix (l : Lbl) : decode (ix l) = some l := by
  simp [decode, ix, Nat.unpair_pair, ofTriple_toTriple]

lemma toTriple_of_ofTriple {t : ℕ × ℕ × ℕ} {l : Lbl} (h : ofTriple t = some l) :
    l.toTriple = t := by
  unfold ofTriple at h
  split at h <;> cases h <;> rfl

lemma ix_of_decode {q : ℕ} {l : Lbl} (h : decode q = some l) : ix l = q := by
  unfold decode at h
  rw [ix, toTriple_of_ofTriple h]
  simp

lemma ix_injective : Function.Injective ix := fun a b h => by
  have := congrArg decode h
  simpa using this

/-- The largest parameter of a label. -/
def bnd (l : Lbl) : ℕ := max l.toTriple.2.1 l.toTriple.2.2

lemma ix_lt (l : Lbl) {B : ℕ} (hB : l.bnd ≤ B) : ix l < ((B + 1) ^ 2 + 31) ^ 2 := by
  have h1 : Nat.pair l.toTriple.2.1 l.toTriple.2.2 < (B + 1) ^ 2 := by
    have := Nat.pair_lt_max_add_one_sq l.toTriple.2.1 l.toTriple.2.2
    unfold bnd at hB
    calc _ < _ := this
      _ ≤ (B + 1) ^ 2 := Nat.pow_le_pow_left (by omega) 2
  have ht : l.toTriple.1 ≤ 30 := by cases l <;> simp [toTriple]
  have := Nat.pair_lt_max_add_one_sq l.toTriple.1 (Nat.pair l.toTriple.2.1 l.toTriple.2.2)
  unfold ix
  calc _ < _ := this
    _ ≤ ((B + 1) ^ 2 + 31) ^ 2 := Nat.pow_le_pow_left (by omega) 2

end Lbl

/-- The states of `bennett`: a fixed label, or state `i` of chain lane `lane`. -/
inductive St
  /-- A fixed state. -/
  | fix (l : Lbl)
  /-- State `i` of chain lane `lane`: `0` writes `n + 1` upwards, `1` comes
  back down checking, `2` is the dead end of `1`, `3` decrements `n + 1` times
  in the restart check, `4` increments back, `5` holds the top test (`i = 0`)
  and its dead end (`i = 1`). -/
  | chn (lane i : ℕ)

namespace Bennett

variable (U : RProg)

/-- `U`'s halt state. -/
def S : ℕ := U.length

/-- One more than the largest register `U` reads. -/
def k : ℕ := (U.map RInstr.reg).foldr max 0 + 1

/-- The history counter. -/
def hC : ℕ := k U

/-- The counter of steps taken. -/
def tC : ℕ := k U + 1

/-- The scratch counter. -/
def wC : ℕ := k U + 2

/-- The budget counter. -/
def rC : ℕ := k U + 3

/-- The number of counters. -/
def m : ℕ := k U + 4

/-- The base of the history. -/
def K : ℕ := 2 * S U + 2

/-- The target of the edge of `U` out of `p` on branch `b` (`1` for a
decrement of a positive register), states past the table read as `S`. -/
def tgt (p b : ℕ) : ℕ :=
  match U[p]? with
  | some (.inc _ q) => min q (S U)
  | some (.dec _ q₁ q₀) => min (if b = 1 then q₁ else q₀) (S U)
  | none => S U

/-- `U`'s instruction at `p` is a decrement. -/
def isDec (p : ℕ) : Bool :=
  match U[p]? with
  | some (.dec _ _ _) => true
  | _ => false

/-- The code `c` names an edge of `U` into `q`: out of `c / 2`, on branch
`c % 2`. -/
def IsEdge (q c : ℕ) : Prop :=
  c / 2 < S U ∧ (c % 2 = 1 → isDec U (c / 2) = true) ∧ tgt U (c / 2) (c % 2) = q

instance (q c : ℕ) : Decidable (IsEdge U q c) := by
  unfold IsEdge; infer_instance

/-- The forward step that takes the edge coded `c`. -/
def src (c : ℕ) : Lbl := if c % 2 = 1 then .fw (c / 2) 4 else .fw (c / 2) 3

/-- The first state that undoes the edge coded `c`. -/
def und (c : ℕ) : Lbl := if c % 2 = 0 ∧ isDec U (c / 2) = true then .uB (c / 2) else .uA (c / 2)

/-- The code of the edge out of `q` on branch `b`. -/
def code (q b : ℕ) : ℕ := 2 * q + b

/-- A bound on the parameters of the fixed states. -/
def pb : ℕ := S U + K U + m U

/-- The fixed states are numbered below `nfix U`. -/
def nfix : ℕ := ((pb U + 1) ^ 2 + 31) ^ 2

/-- The number of a state. -/
def ix : St → ℕ
  | .fix l => l.ix
  | .chn lane i => nfix U + 6 * i + lane

/-- The number of state `i` of chain lane `lane`. -/
abbrev ch (lane i : ℕ) : ℕ := ix U (.chn lane i)

/-- The number of a fixed state. -/
abbrev fx (l : Lbl) : ℕ := ix U (.fix l)

/-- The state of a number, if any. -/
def decode (q : ℕ) : Option St :=
  if q < nfix U then (Lbl.decode q).map .fix
  else some (.chn ((q - nfix U) % 6) ((q - nfix U) / 6))

/-- The fixed states in use. -/
def Valid : Lbl → Prop
  | .fw q i => (q < S U ∧ (i ≤ 3 ∨ (i = 4 ∧ isDec U q = true))) ∨ (q = S U ∧ i = 0)
  | .bk q => q < S U
  | .uA q => q < S U
  | .uB q => q < S U ∧ isDec U q = true
  | .uBX q => q < S U ∧ isDec U q = true
  | .uJ q => q < S U
  | .uR q => q < S U
  | .pE q j => 0 < q ∧ q ≤ S U ∧ j < K U
  | .pX q j => 0 < q ∧ q ≤ S U ∧ j < K U
  | .pG q j => 0 < q ∧ q ≤ S U ∧ j < K U
  | .pG1 q j => 0 < q ∧ q ≤ S U ∧ j < K U
  | .pG2 q j => 0 < q ∧ q ≤ S U ∧ j < K U
  | .pV q c => 0 < q ∧ q ≤ S U ∧ c < K U
  | .pZ q => 0 < q ∧ q ≤ S U
  | .pZ' q => 0 < q ∧ q ≤ S U
  | .oX q => 0 < q ∧ q < S U
  | .oQ q c => 0 < q ∧ q < S U ∧ c < K U
  | .oQ1 q c => 0 < q ∧ q < S U ∧ c < K U
  | .oQ2 q => 0 < q ∧ q < S U
  | .oO q c => 0 < q ∧ q < S U ∧ c < K U
  | .oO1 q c => 0 < q ∧ q < S U ∧ c < K U
  | .oO2 q c => 0 < q ∧ q < S U ∧ c < K U
  | .oY q c => 0 < q ∧ q < S U ∧ c < K U
  | .iT i => i < m U
  | .iX i => i < m U
  | .iE => True
  | .iEX => True
  | .rT i => 0 < S U ∧ 2 ≤ i ∧ i + 2 ≤ m U
  | .rX i => 0 < S U ∧ 1 ≤ i ∧ i + 2 ≤ m U
  | .rE => 0 < S U

instance (l : Lbl) : Decidable (Valid U l) := by
  cases l <;> unfold Valid <;> infer_instance

/-- The forward instruction of a fixed state in use. -/
def lfwd : Lbl → Fwd
  | .fw q 0 => if q < S U then .test (rC U) (fx U (.bk q)) (fx U (.fw q 1)) else .stop
  | .fw q 1 => .dec (rC U) (fx U (.fw q 2))
  | .fw q 2 => .inc (tC U) (fx U (.fw q 3))
  | .fw q 3 =>
    match U[q]? with
    | some (.inc r _) => .inc r (fx U (.pE (tgt U q 0) (code q 0)))
    | some (.dec r _ _) => .test r (fx U (.pE (tgt U q 0) (code q 0))) (fx U (.fw q 4))
    | none => .stop
  | .fw q 4 =>
    match U[q]? with
    | some (.dec r _ _) => .dec r (fx U (.pE (tgt U q 1) (code q 1)))
    | _ => .stop
  | .fw _ _ => .stop
  | .bk q =>
    if q = 0 then .test 1 (fx U (.rT 2)) (fx U (.rX 1))
    else .test (wC U) (fx U (.oQ q 0)) (fx U (.oX q))
  | .uA q =>
    match U[q]? with
    | some (.inc r _) => .dec r (fx U (.uJ q))
    | some (.dec r _ _) => .inc r (fx U (.uJ q))
    | none => .stop
  | .uB q =>
    match U[q]? with
    | some (.dec r _ _) => .test r (fx U (.uJ q)) (fx U (.uBX q))
    | _ => .stop
  | .uBX _ => .stop
  | .uJ q => .dec (tC U) (fx U (.uR q))
  | .uR q => .inc (rC U) (fx U (.bk q))
  | .pE q j => .test (wC U) (fx U (.pG q j)) (fx U (.pX q j))
  | .pX _ _ => .stop
  | .pG q j => .test (hC U) (fx U (.pV q j)) (fx U (.pG1 q j))
  | .pG1 q j => .dec (hC U) (fx U (.pG2 q j))
  | .pG2 q j => .inc (wC U) (fx U (.pG q j))
  | .pV q c =>
    if c = 0 then .test (wC U) (fx U (.fw q 0)) (fx U (.pZ q))
    else .inc (hC U) (fx U (.pV q (c - 1)))
  | .pZ q => .dec (wC U) (fx U (.pZ' q))
  | .pZ' q => .inc (hC U) (fx U (.pV q (K U - 1)))
  | .oX _ => .stop
  | .oQ q c => .test (hC U) (fx U (.oO q c)) (fx U (.oQ1 q c))
  | .oQ1 q c => .dec (hC U) (if c + 1 < K U then fx U (.oQ q (c + 1)) else fx U (.oQ2 q))
  | .oQ2 q => .inc (wC U) (fx U (.oQ q 0))
  | .oO q c =>
    .test (wC U) (if IsEdge U q c then fx U (und U c) else fx U (.oY q c)) (fx U (.oO1 q c))
  | .oO1 q c => .dec (wC U) (fx U (.oO2 q c))
  | .oO2 q c => .inc (hC U) (fx U (.oO q c))
  | .oY _ _ => .stop
  | .iT i => .test i (if i + 1 < m U then fx U (.iT (i + 1)) else ch U 0 0) (fx U (.iX i))
  | .iX _ => .stop
  | .iE => .test (rC U) (fx U (.fw 0 0)) (fx U .iEX)
  | .iEX => .stop
  | .rT i => .test i (if i + 3 ≤ m U then fx U (.rT (i + 1)) else ch U 3 0) (fx U (.rX i))
  | .rX _ => .stop
  | .rE => .inc (rC U) (fx U (.fw 0 0))

/-- The backward annotation of a fixed state in use. -/
def lbwd : Lbl → Bwd
  | .fw q 0 =>
    if q = 0 then (if 0 < S U then .join (rC U) (fx U .iE) (fx U .rE) else .single (fx U .iE))
    else .single (fx U (.pV q 0))
  | .fw q (i + 1) => .single (fx U (.fw q i))
  | .bk q => .join (rC U) (fx U (.fw q 0)) (fx U (.uR q))
  | .uA q =>
    if 0 < tgt U q (if isDec U q then 1 else 0) ∧ tgt U q (if isDec U q then 1 else 0) < S U then
      .single (fx U (.oO (tgt U q (if isDec U q then 1 else 0)) (code q (if isDec U q then 1 else 0))))
    else .none
  | .uB q =>
    if 0 < tgt U q 0 ∧ tgt U q 0 < S U then .single (fx U (.oO (tgt U q 0) (code q 0))) else .none
  | .uBX q => .single (fx U (.uB q))
  | .uJ q =>
    match U[q]? with
    | some (.dec r _ _) => .join r (fx U (.uB q)) (fx U (.uA q))
    | _ => .single (fx U (.uA q))
  | .uR q => .single (fx U (.uJ q))
  | .pE q j => if IsEdge U q j then .single (fx U (src j)) else .none
  | .pX q j => .single (fx U (.pE q j))
  | .pG q j => .join (wC U) (fx U (.pE q j)) (fx U (.pG2 q j))
  | .pG1 q j => .single (fx U (.pG q j))
  | .pG2 q j => .single (fx U (.pG1 q j))
  | .pV q c =>
    .join (hC U) (fx U (.pG q c)) (if c + 1 < K U then fx U (.pV q (c + 1)) else fx U (.pZ' q))
  | .pZ q => .single (fx U (.pV q 0))
  | .pZ' q => .single (fx U (.pZ q))
  | .oX q => .single (fx U (.bk q))
  | .oQ q c =>
    if c = 0 then .join (wC U) (fx U (.bk q)) (fx U (.oQ2 q)) else .single (fx U (.oQ1 q (c - 1)))
  | .oQ1 q c => .single (fx U (.oQ q c))
  | .oQ2 q => .single (fx U (.oQ1 q (K U - 1)))
  | .oO q c => .join (hC U) (fx U (.oQ q c)) (fx U (.oO2 q c))
  | .oO1 q c => .single (fx U (.oO q c))
  | .oO2 q c => .single (fx U (.oO1 q c))
  | .oY q c => if IsEdge U q c then .none else .single (fx U (.oO q c))
  | .iT i => if i = 0 then .none else .single (fx U (.iT (i - 1)))
  | .iX i => .single (fx U (.iT i))
  | .iE => .single (ch U 1 0)
  | .iEX => .single (fx U .iE)
  | .rT i => if i = 2 then .single (fx U (.bk 0)) else .single (fx U (.rT (i - 1)))
  | .rX i => if i = 1 then .single (fx U (.bk 0)) else .single (fx U (.rT i))
  | .rE => .single (ch U 4 0)

variable (n : ℕ)

/-- The chain states in use. -/
def CValid (lane i : ℕ) : Prop :=
  (lane ≤ 2 ∧ i ≤ n) ∨ (0 < S U ∧ ((3 ≤ lane ∧ lane ≤ 4 ∧ i ≤ n) ∨ (lane = 5 ∧ i ≤ 1)))

instance (lane i : ℕ) : Decidable (CValid U n lane i) := by
  unfold CValid; infer_instance

/-- The forward instruction of a chain state in use. -/
def cfwd : ℕ → ℕ → Fwd
  | 0, i => .inc 0 (if i < n then ch U 0 (i + 1) else ch U 1 n)
  | 1, i => .test 0 (ch U 2 i) (if i = 0 then fx U .iE else ch U 1 (i - 1))
  | 3, i => .dec 0 (if i < n then ch U 3 (i + 1) else ch U 5 0)
  | 4, i => .inc 0 (if i = 0 then fx U .rE else ch U 4 (i - 1))
  | 5, 0 => .test 0 (ch U 4 n) (ch U 5 1)
  | _, _ => .stop

/-- The backward annotation of a chain state in use. -/
def cbwd : ℕ → ℕ → Bwd
  | 0, i => if i = 0 then .single (fx U (.iT (m U - 1))) else .single (ch U 0 (i - 1))
  | 1, i => if i = n then .single (ch U 0 n) else .single (ch U 1 (i + 1))
  | 2, i => .single (ch U 1 i)
  | 3, i => if i = 0 then .single (fx U (.rT (m U - 2))) else .single (ch U 3 (i - 1))
  | 4, i => if i = n then .single (ch U 5 0) else .single (ch U 4 (i + 1))
  | 5, 0 => .single (ch U 3 n)
  | 5, _ => .single (ch U 5 0)
  | _, _ => .none

/-- The forward instruction of a state. -/
def sfwd : St → Fwd
  | .fix l => if Valid U l then lfwd U l else .stop
  | .chn lane i => if CValid U n lane i then cfwd U n lane i else .stop

/-- The backward annotation of a state. -/
def sbwd : St → Bwd
  | .fix l => if Valid U l then lbwd U l else .none
  | .chn lane i => if CValid U n lane i then cbwd U n lane i else .none

end Bennett

open Bennett in
/-- Bennett's simulation of `U` with a budget, on input `n + 1`. -/
def bennett (U : RProg) (n : ℕ) : Flow where
  fwd q := ((decode U q).map (sfwd U n)).getD .stop
  bwd q := ((decode U q).map (sbwd U n)).getD .none


namespace Bennett

variable (U : RProg) (n : ℕ)

lemma five_le_m : 5 ≤ m U := by unfold m k; omega

lemma two_le_K : 2 ≤ K U := by unfold K; omega

lemma bnd_le {l : Lbl} (h : Valid U l) : l.bnd ≤ pb U := by
  have := five_le_m U
  cases l <;> simp only [Valid] at h <;> simp only [Lbl.bnd, Lbl.toTriple, pb] <;> omega

lemma ix_lt_nfix {l : Lbl} (h : Valid U l) : l.ix < nfix U :=
  Lbl.ix_lt l (bnd_le U h)

lemma decode_fx {l : Lbl} (h : Valid U l) : decode U (fx U l) = some (.fix l) := by
  simp [decode, ix, ix_lt_nfix U h]

lemma decode_ch {lane i : ℕ} (h : lane < 6) : decode U (ch U lane i) = some (.chn lane i) := by
  simp only [decode, ix, ch, show ¬ nfix U + 6 * i + lane < nfix U by omega, ↓reduceIte,
    Option.some.injEq, St.chn.injEq]
  omega

lemma fwd_fx {l : Lbl} (h : Valid U l) : (bennett U n).fwd (fx U l) = lfwd U l := by
  simp [bennett, decode_fx U h, sfwd, h]

lemma bwd_fx {l : Lbl} (h : Valid U l) : (bennett U n).bwd (fx U l) = lbwd U l := by
  simp [bennett, decode_fx U h, sbwd, h]

lemma fwd_ch {lane i : ℕ} (hl : lane < 6) (h : CValid U n lane i) :
    (bennett U n).fwd (ch U lane i) = cfwd U n lane i := by
  simp [bennett, decode_ch U hl, sfwd, h]

lemma bwd_ch {lane i : ℕ} (hl : lane < 6) (h : CValid U n lane i) :
    (bennett U n).bwd (ch U lane i) = cbwd U n lane i := by
  simp [bennett, decode_ch U hl, sbwd, h]

/-- Every state is a fixed state in use, a chain state in use, or idle. -/
lemma state_cases (q : ℕ) :
    (∃ l, Valid U l ∧ q = fx U l) ∨ (∃ lane i, lane < 6 ∧ CValid U n lane i ∧ q = ch U lane i) ∨
      ((bennett U n).fwd q = .stop ∧ (bennett U n).bwd q = .none) := by
  by_cases hq : q < nfix U
  · cases hd : Lbl.decode q with
    | none => right; right; simp [bennett, decode, hq, hd]
    | some l =>
      have hix := Lbl.ix_of_decode hd
      by_cases hv : Valid U l
      · exact Or.inl ⟨l, hv, by simp [ix, hix]⟩
      · right; right; simp [bennett, decode, hq, hd, sfwd, sbwd, hv]
  · by_cases hv : CValid U n ((q - nfix U) % 6) ((q - nfix U) / 6)
    · refine Or.inr (Or.inl ⟨_, _, Nat.mod_lt _ (by norm_num), hv, ?_⟩)
      simp only [ch, ix]
      omega
    · right; right; simp [bennett, decode, hq, sfwd, sbwd, hv]

end Bennett

end Collatz.CtCycleFiniteness
