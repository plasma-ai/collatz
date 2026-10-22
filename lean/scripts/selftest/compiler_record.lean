-- EXPECT: Collatz.L9995.claim (Collatz.AuditSelfTestProbe): 1 compiler axiom evaluated true
-- EXPECT: claims, 1 compiler axioms: AUDIT PASS
-- MODE: print
-- RECORD: L9995 Collatz.L9995.claim
-- RECORD: L9994 Collatz.L9995.claim
-- RECORD: top Collatz.L9995.claim
-- A native_decide claim and a claim that uses it: the manifest must
-- record the minted compiler axiom, with the declaration whose proof
-- term uses it, in the claim's row, in the user's row and in the
-- top-level array.
def Collatz.L9995.statement : Prop := 1 + 1 = 2
theorem Collatz.L9995.claim : Collatz.L9995.statement := by
  show 1 + 1 = 2
  native_decide
def Collatz.L9994.statement : Prop := Collatz.L9995.statement
theorem Collatz.L9994.claim : Collatz.L9994.statement := Collatz.L9995.claim
