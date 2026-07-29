-- EXPECT: Collatz.probeNativeDecide (Collatz.AuditSelfTestProbe): forbidden axioms
-- native_decide mints compiler-reliance axioms; the audit must reject
-- them (as forbidden axioms on the theorem, and the minted per-decl
-- axiom itself as an axiom declaration in our module).
theorem Collatz.probeNativeDecide : 1 + 1 = 2 := by native_decide
