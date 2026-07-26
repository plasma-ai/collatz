-- EXPECT: Collatz.probeSorry (Collatz.AuditSelfTestProbe): forbidden axioms [sorryAx]
-- A sorried proof builds (with a warning) but must fail the audit.
theorem Collatz.probeSorry : True := sorry
